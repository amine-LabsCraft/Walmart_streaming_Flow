// Depuis la racine : node Docs/actualiser-visite.mjs [--check]
// Le sommaire de Docs/README.md détermine les dossiers de la visite.
import { readFileSync, writeFileSync, existsSync, statSync } from 'node:fs';
import { basename, dirname, relative, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { scenes, banner } from './illustrer-guides.mjs';
import { chapters } from './histoire.mjs';
import { makeFilm, clock } from './projection.mjs';
import { sequences } from './sequences.mjs';

const docs = dirname(fileURLToPath(import.meta.url));
const root = dirname(docs);
const site = 'https://amine-labscraft.github.io/Walmart_streaming_Flow/';
const read = file => readFileSync(file, 'utf8').replaceAll('\r', '');
const index = read(resolve(docs, 'README.md'));
const html = resolve(docs, 'visite.html');
const guides = [], changes = new Map();
const hrefFrom = (base, file) => relative(base,file).split(sep).map(encodeURIComponent).join('/');
function local(base, target) {
  if (target.startsWith(site)) {
    const url = new URL(target);
    const media = url.searchParams.get('media');
    base = media ? docs : root;
    target = media || url.pathname.slice(new URL(site).pathname.length);
  }
  const file = resolve(base, decodeURIComponent(target.replace(/\?raw=true$/,'')));
  if (!file.startsWith(root + sep) || !existsSync(file)) throw new Error(target);
  return file;
}
// GitHub n'affiche ni les films, ni les archives, ni les gros PDF ou CSV.
// Dans les README, un film s'ouvre dans le lecteur, un PDF dans le navigateur, et le reste se télécharge.
// Les données des lecteurs restent relatives.
function publicLinks(file, content) {
  return content.replace(/(\]\(|href=")([^)"\n]+?\.(?:mp[34]|html|pdf|zip|csv)(?:[?#][^)"\n]*)?)(?=[)"])/g, (match, prefix, link) => {
    if (/^(?:[a-z]+:|\/)/i.test(link)) return match;
    const [path] = link.split(/[?#]/);
    const suffix = link.slice(path.length);
    const source = local(dirname(file),path);
    const target = hrefFrom(root, source);
    if (/^Docs\/.+\.mp[34]$/.test(target)) return prefix+site+'Docs/?media='+target.slice(5)+suffix;
    if (/^Docs\/[^/]+\.html$/.test(target) || target==='powerbi/rapport/Walmart_Streaming_Flow.html'
        || target.endsWith('.pdf') && !target.includes('/sources/')) return prefix+site+target+suffix;
    if (!suffix && (target.endsWith('.zip') || target.endsWith('.csv') && statSync(source).size>2e6)) return match+'?raw=true';
    return match;
  });
}
function update(file, content) {
  if (file.endsWith('.md')) content=publicLinks(file,content);
  if (!existsSync(file) || read(file) !== content) changes.set(file,content);
}

const nav = /<!-- visite:([a-z0-9-]+) -->[\s\S]*?<!-- \/visite -->/;
for (const [, name, href, folder] of index.matchAll(/^\| \[([^\]]+)\]\(([^)]+)\) \| `([^`]+)` \|$/gm)) {
  const file = local(docs,href);
  const dir = dirname(file);
  const md = read(file);
  const intro = md.match(/^# (.+)\n\n(.+)\n\n\[!\[Allée (\d+) · (.+?) — (.+?)\]\(([^)]+)\)/m);
  const quiz = md.replace(nav,'').match(/<summary><b>([^\n]+?)<\/b><\/summary>\n\n(.+?)\n\n\[Consulter `[^`]+`\]\(([^)]+)\)/s);
  const id = md.match(nav)?.[1];
  if (!intro || !quiz || !Object.hasOwn(scenes,id)) throw new Error('Guide incomplet dans ' + file);
  const [, title, lead, aisle, label, steps, imagePath] = intro;
  const [, question, answer, sourcePath] = quiz;
  if (name !== title || resolve(root,folder) !== dir || basename(file) !== 'README.md') {
    throw new Error('Titre ou chemin à corriger dans le plan pour ' + file);
  }
  if (guides.some(g => g.id === id)) throw new Error('Identifiant non unique dans ' + file);
  const imageFile = resolve(dir, imagePath);
  const expected = resolve(docs, 'images/dossiers/visite-'+id+'.svg');
  if (imageFile !== expected && imageFile !== resolve(dir,'parcours.svg')) throw new Error(imagePath);
  const [, key, caption, related, action] = scenes[id];
  const g = { id, folder, title, lead, aisle, label, steps, question, answer, key, caption, related, action,
    image: hrefFrom(docs,imageFile), source: hrefFrom(docs, local(dir,sourcePath)), readme: hrefFrom(docs,file) };
  guides.push(g);
}

// Une seule chronologie pour les liens GitHub et la lecture hors ligne.
const byId = new Map(guides.map(g => [g.id, g]));
const story = [];
const home = resolve(root,'README.md');
const pathTo = (dir,g) => hrefFrom(dir,local(docs,g.readme));
const film = local(docs,'ticket-42-parcours.mp4');
const recit = local(docs,'ticket-42-parcours.mp3');
const transcript = local(docs,'films/README.md');
for (const [i,[chapterTitle,entries]] of chapters.entries()) {
  for (const [id,paragraph] of entries) {
    const guide = byId.get(id);
    if (!guide || guide.episode || !paragraph.trim()) throw new Error('Étape du récit à vérifier : '+id);
    Object.assign(guide,{chapter:i+1,chapterTitle,episode:story.length+1,paragraph});
    story.push(guide);
  }
}
const missing = guides.filter(g=>!g.episode);
if (missing.length) throw new Error('Guides absents du récit : '+missing.map(g=>g.id).join(', '));
const vtt = read(local(docs,'ticket-42.vtt')).trim().split(/\n\n+/);
const lines = vtt.slice(1).map((cue,i) => {
  const [timing,...words] = cue.split('\n');
  const stamp = n => new Date(n*4000).toISOString().slice(11,23);
  if (timing !== stamp(i)+' --> '+stamp(i+1) || !words.join('').trim()) {
    throw new Error('Sous-titre à vérifier, ligne '+(i+1));
  }
  return words.join(' ');
});
const longFilm = local(docs,'film.html');
// Le montage étendu suit les repères du fichier VTT, y compris les scènes de durée variable.
const [signature,...rows]=read(local(docs,'ticket-42-parcours.vtt')).trim().split(/\n\n+/);
const toSeconds = str=>{
  if (!/^\d\d:[0-5]\d:[0-5]\d\.\d{3}$/.test(str)) throw new Error('Horodatage invalide '+str);
  return str.split(':').reduce((total,n)=>total*60+Number(n),0);
};
let lastTime=0;
const recorded=rows.map(row=>{
  const [timing,...copy]=row.split('\n');
  const [start,end]=timing.split(' --> ').map(toSeconds);
  const text=copy.join(' ').trim();
  if (start!==lastTime || !(end>start) || !text) throw new Error('Vérifier le passage '+timing);
  lastTime=end;
  return {start,end,text};
});
if (signature!=='WEBVTT'||lastTime!==146) throw new Error('Vérifier la durée du montage de 2 min 26');
const programme = makeFilm(story,recorded,lines);
const chapterTimes = new Map(programme.filter(g=>g.cues.at(-1).kind==='clip').map(g=>[g.chapter,g.cues.at(-1).start]));
const filmMarker = /<script type="application\/json" id="filmData">[\s\S]*?<\/script>/;
if (!filmMarker.test(read(longFilm))) throw new Error('Emplacement du film introuvable');
for (const asset of ['lecteurs/film.css','lecteurs/film.js','ticket-42-instrumental.mp3','ticket-42.md','ticket-42.mp3','ticket-42.mp4']) local(docs,asset);
for (const scene of programme) {
  for (const cue of scene.cues) if (cue.image) local(docs,cue.image);
}
const filmData=programme.map(g=>JSON.stringify(g).replaceAll('<','\\u003c')).join(',\n');
update(longFilm,read(longFilm).replace(filmMarker,()=>'<script type="application/json" id="filmData">[\n'+filmData+'\n]</script>'));
const filmLink = (dir,g) => hrefFrom(dir,longFilm)+'#'+g.id;
const totalTime = scenes => clock(scenes.reduce((s,g)=>s+g.seconds,0));
const chapterQuestions = [
  'Comment reconnaître un ticket parmi ses lignes ?',
  'Quand la caisse transmet-elle un changement ?',
  'Pourquoi trois lignes valent-elles 42 $ et non 126 $ ?',
  'Comment savoir si la livraison a pris du retard ?',
  'Pourquoi le chiffre du lundi a-t-il changé ?',
  'Comment vérifier le calcul sans se fier à la carte ?',
  'Où trouver la preuve derrière un chiffre ?',
  'Comment expliquer les 42 $ au jury ?'
];
const batches = chapters.map((_,i)=>story.filter(g=>g.chapter===i+1));
if (chapterQuestions.length!==batches.length) throw new Error('Prévoir une question par chapitre');
const chapterLink = (dir,g) => hrefFrom(dir,resolve(docs,'README.md'))+'#chapitre-'+g.chapter;
const chapterList = batches.map((batch,i)=>{
  const first=batch[0];
  const rows=batch.map(g=>`| ${g.episode} | [${g.title}](${pathTo(docs,g)}) | [${clock(programme[g.episode].seconds)}](${filmLink(docs,g)}) |`);
  return `<a name="chapitre-${i+1}"></a>

<details>
<summary><b>${i+1} · ${first.chapterTitle}</b> · ${batch.length} dossiers · ${totalTime(batch.map(g=>programme[g.episode]))}</summary>

**${chapterQuestions[i]}**

[Commencer la lecture](${pathTo(docs,first)}) · [Lancer ce chapitre](${filmLink(docs,first)}) · [Explorer les dossiers](visite.html#${first.id})

| N° | Dossier | Film |
|---:|---|---:|
${rows.join('\n')}

</details>`;
}).join('\n\n');
const contents=[
  `**${guides.length} dossiers** · Le [prologue](${filmLink(root,programme[0])}) dure ${clock(programme[0].seconds)}. Comptez environ ${totalTime(programme).replace(/ \d+ s$/,'')} pour la lecture continue à vitesse normale.`,
  '', '| Chapitre | Question à résoudre | Durée |','|---|---|---|',
  ...batches.map((batch,i)=>{
    const first=batch[0];
    return `| [${i+1}. ${first.chapterTitle}](${pathTo(root,first)}) | ${chapterQuestions[i]} | [▶ ${totalTime(batch.map(g=>programme[g.episode]))}](${filmLink(root,first)}) |`;
  })
];
const toc = /<!-- sommaire-histoire -->[\s\S]*?<!-- \/sommaire-histoire -->/;
if (!toc.test(read(home))) throw new Error('Sommaire du récit introuvable');
update(home, read(home).replace(toc,()=>`<!-- sommaire-histoire -->\n\n${contents.join('\n')}\n\n<!-- /sommaire-histoire -->`));

function storyFooter(dir,g) {
  const prev = story[g.episode-2], next = story[g.episode];
  const start = hrefFrom(dir,home)+'#le-ticket-de-42-dollars';
  const back = prev ? `[← ${prev.title}](${pathTo(dir,prev)})` : `[← Prologue](${start})`;
  const hint = next && (next.chapter===g.chapter ? next.question : chapterQuestions[next.chapter-1]);
  const forward = next ? `**[Suite · ${next.title} →](${pathTo(dir,next)})**` :
    `**[Revoir la chronologie du ticket](${hrefFrom(dir,home)}#le-pipeline-dynamique)**`;
  const closing = next ? '' : `\n\n![Du paiement au retour de la commande de 42 $](${hrefFrom(dir, resolve(docs,'images/accueil/vie_commande.svg'))})\n\n**Fin de l’histoire.**`;
  return `<!-- histoire -->

## ${next ? (next.chapter===g.chapter ? 'La suite du ticket' : 'Chapitre '+next.chapter+' · '+next.chapterTitle) : 'Épilogue'}

${next ? hint : 'Une commande conservée, trois lignes de vente, 42 $ retournés et 0 $ net. Le jour d’achat reste le lundi.'}${closing}

${forward}

${back} · [Sommaire du chapitre](${chapterLink(dir,g)}) · [Racine](${start})

<details>
<summary>Revoir les treize scènes en 2 min 26</summary>

[Film sous-titré](${hrefFrom(dir,film)}) · [Audio](${hrefFrom(dir,recit)}) · [Transcription](${hrefFrom(dir,transcript)})

</details>

<!-- /histoire -->`;
}

for (const g of guides) {
  const file = local(docs,g.readme);
  const dir = dirname(file);
  // Un nouveau guide peut encore être dépourvu de son SVG au premier passage.
  update(resolve(docs,decodeURIComponent(g.image)),banner(g, scenes[g.id],story.length));
  const related = guides.find(other => other.id === g.related);
  if (!related) throw new Error('Destination inconnue depuis '+g.folder);
  const target = hrefFrom(dir,local(docs,related.readme));
  const source = hrefFrom(dir,local(docs,g.source));
  const batch = batches[g.chapter-1];
  const children=story.filter(child=>child.folder.split('/').slice(0,-1).join('/')===g.folder);
  const next=story[g.episode];
  const duration=clock(programme[g.episode].seconds);
  const lessons=sequences[g.id];
  const opening=programme[g.episode].cues[0];
  const excerpt=opening.kind==='clip';
  const sceneLinks=excerpt ? '\n\n**'+opening.title+'** · '+opening.seconds+' s · [Voir la scène]('+
    hrefFrom(dir,local(docs,'films/'+g.id+'.mp4'))+') · [Écouter]('+
    hrefFrom(dir,local(docs,'films/'+g.id+'.mp3'))+') · [Lire la transcription]('+
    hrefFrom(dir,transcript)+'#'+g.id+')' : '';
  Object.assign(g,{excerpt,mediaStart:excerpt?opening.start:chapterTimes.get(g.chapter)});
  Object.assign(g,{lessons,duration,children:children.map(child=>child.id)});
  const lesson=lessons.map(([title,body],i)=>i===0 ? `### ${title}\n\n${body}` :
    `<details>\n<summary><b>${title}</b></summary>\n\n${body}\n\n</details>`).join('\n\n');
  const subfolders=children.length ? `\n\n<details>\n<summary>Explorer ${children.length===1?'le sous-dossier':`les ${children.length} sous-dossiers`}</summary>

| Dossier | Ce que vous y trouverez |
|---|---|
${children.map(child=>`| [${child.folder.split('/').pop()}](${pathTo(dir,child)}) | ${child.title} |`).join('\n')}

</details>` : '';
  const block = `<!-- visite:${g.id} -->

**[▶ Film · ${duration}](${filmLink(dir,g)})** · [Guide interactif](${hrefFrom(dir,html)}#${g.id}) · ${next ? `[Dossier suivant →](${pathTo(dir,next)})` : '[Épilogue](#épilogue)'}${sceneLinks}

> **[Chapitre ${g.chapter} · ${g.chapterTitle}](${chapterLink(dir,g)})** · Étape ${batch.indexOf(g)+1} sur ${batch.length}
>
> ${g.paragraph}

${lesson}${subfolders}

[Ouvrir \`${decodeURIComponent(source.split('/').pop())}\`](${source}) · [${g.action}](${target})

### Testez votre lecture

<!-- /visite -->`;
  const episode = /<!-- histoire -->[\s\S]*?<!-- \/histoire -->/;
  let md = read(file).replace(nav,()=>block);
  if (g.id==='docs') {
    const list=/<!-- chapitres-guides -->[\s\S]*?<!-- \/chapitres-guides -->/;
    if (!list.test(md)) throw new Error('Sommaire des chapitres introuvable');
    md=md.replace(list,()=>'<!-- chapitres-guides -->\n\n'+chapterList+'\n\n<!-- /chapitres-guides -->');
    // Le sommaire par allée suit le même inventaire que le film.
    md=md.replace(/(<summary><b>(\d+) · [^<\n]+ — )\d+( dossiers<\/b><\/summary>)/g,
      (_,start,aisle,end) => start + guides.filter(item=>item.aisle===aisle).length + end);
  }
  if (!episode.test(md)) throw new Error('Emplacement du récit absent dans '+file);
  update(file,md.replace(episode,()=>storyFooter(dir,g)));
}

const page = read(html);
const marker = /<script type="application\/json" id="guides">[\s\S]*?<\/script>/;
if (!guides.length || !marker.test(page)) throw new Error('Index ou zone de données introuvable');
const data = guides.map(g => JSON.stringify(g).replaceAll('<', '\\u003c')).join(',\n');
// Le texte reste lisible depuis file://, sans requête vers le fichier WebVTT.
const captionMarker = /<script type="application\/json" id="captions">[\s\S]*?<\/script>/;
if (vtt[0] !== 'WEBVTT' || lines.length !== chapters.length*2 || !captionMarker.test(page)) {
  throw new Error('Deux répliques de quatre secondes sont attendues par chapitre.');
}
const captions = JSON.stringify(recorded,null,2).replaceAll('<','\\u003c');
update(html,page
  .replace(captionMarker, () => '<script type="application/json" id="captions">'+captions+'</script>')
  .replace(marker, () => '<script type="application/json" id="guides">[\n' + data + '\n]</script>'));
if (process.argv.includes('--check')) {
  if (changes.size) throw new Error('Relancer node Docs/actualiser-visite.mjs pour '+[...changes.keys()].join(', '));
} else {
  for (const [file,content] of changes) writeFileSync(file,content);
}
console.log(guides.length + ' guides, ' + changes.size + ' fichiers à actualiser.');
