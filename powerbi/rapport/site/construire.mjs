// Assemble le rapport interactif à sept pages en un seul fichier HTML, sans dépendance ni appel réseau.
// Usage : node construire.mjs [dossier des exports .jsonl] [--avis]
//   sans dossier : reprend donnees.json ; --avis : ajoute une copie qui recueille les remarques de l'équipe, à ne pas remettre au jury
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { supercentre, ville } from '../ressources/sources/illustration.mjs';
import { ICONES } from '../ressources/sources/icones.mjs';

const ICI = path.dirname(fileURLToPath(import.meta.url));
const lire = f => fs.readFileSync(path.join(ICI, f), 'utf8');

const equipe = process.argv.includes('--avis'), brut = process.argv.slice(2).find(a => !a.startsWith('--'));
if (brut) {
  const noms = JSON.parse(lire('mesures.json'));
  const lignes = fs.readdirSync(brut).filter(f => /^export-.*\.jsonl$/.test(f)).flatMap(f => fs.readFileSync(path.join(brut, f), 'utf8').trim().split('\n'))
    .sort().map(x => JSON.parse(x)); // un même export donne un même fichier, quel que soit le nombre de lots
  const tri = a => [...new Set(a)].sort((x, y) => x.localeCompare(y, 'fr'));
  const R = lignes.filter(l => l.t[0] === 'R'), F = lignes.filter(l => l.t[0] === 'F'), court = s => s.replace('Walmart Supercentre ', '');
  const total = R.find(l => !l.t[1] && !l.t[2] && !l.t[3]);
  const prov = tri(total.r[3].map(x => x[0])), cats = tri(total.r[10].map(x => x[0])), canaux = ['En magasin', 'En ligne'];
  const mag = total.r[4].map(x => [court(x[0]), prov.indexOf(x[1])]).sort((a, b) => a[0].localeCompare(b[0], 'fr'));
  const sem = tri(total.r[2].map(x => x[0])), mois = tri(total.r[11].map(x => x[1]));
  const prod = [], marques = [], ip = {}, im = {};
  const produit = n => ip[n] ??= prod.push(n) - 1, marque = (n, m) => im[n] ??= marques.push([n, m ? 1 : 0]) - 1, magasin = n => mag.findIndex(x => x[0] === court(n));
  const a2 = v => v == null ? null : Math.round(v * 100) / 100, cle = (l, i) => l ? i.indexOf(l) + 1 : 0;
  const parDate = (t, dates, k = 1) => dates.map(d => t.find(x => x[0] === d)?.[k] ?? null);
  const donnees = { meta: JSON.parse(fs.readFileSync(path.join(brut, 'meta.json'), 'utf8')), noms, prov, cats, canaux, mag, sem, mois, prod, marques, R: {}, F: {} };
  for (const { t, r } of R) {
    const st = r[4].filter(x => x[2] != null || x[3] != null).map(x => [magasin(x[0]), a2(x[2]), a2(x[3]), x[4], x[5], a2(x[6]), x[7]]).sort((a, b) => a[0] - b[0]);
    const sw = st.map(s => sem.map(() => 0)); for (const [n, d, v] of r[5]) { const i = st.findIndex(s => s[0] === magasin(n)); if (i >= 0) sw[i][sem.indexOf(d)] = Math.round(v ?? 0); }
    const heures = Array(168).fill(0); for (const [j, h, n] of r[12]) heures[(j - 1) * 24 + h] = n ?? 0;
    const articles = x => [produit(x[1]), a2(x[2]), x[3], x[4], a2(x[5])];
    donnees.R[[cle(t[1], prov), cle(t[2], canaux), cle(t[3], cats)].join('')] = {
      t: r[0][0], m: r[1][0], w: sem.map(d => { const x = r[2].find(y => y[0] === d); return [a2(x?.[1] ?? 0), a2(x?.[2] ?? null)]; }),
      pr: r[3].map(x => [prov.indexOf(x[0]), a2(x[1]), x[2], a2(x[3])]), st, sw,
      // Une égalité au dixième rang peut donner une ligne de plus : on garde les dix premières, comme le classement
      tc: r[6].slice(0, 10).map(articles), tq: r[7].slice(0, 10).map(articles), br: r[8].slice(0, 8).map(x => [marque(x[0], x[2]), a2(x[1])]),
      rg: cats.map(c => mois.map(m => r[9].find(x => x[0] === c && x[1].startsWith(m))?.[2] ?? null)).map(x => x.some(v => v != null) ? x : null),
      dm: r[10].filter(x => x[1] != null).map(x => [cats.indexOf(x[0]), a2(x[1]), x[2]]),
      cm: cats.map(c => { const l = mois.map(m => r[11].find(x => x[0] === c && x[1] === m)?.[2] ?? null); return l.some(v => v != null) ? l.map(v => Math.round(v ?? 0)) : null; }),
      h: heures, ol: parDate(r[13].map(x => [x[0].slice(0, 7), x[1]]), mois) };
  }
  for (const { t, r } of F) {
    const heures = Array(24).fill(0); for (const [h, n] of r[3]) heures[h] = n ?? 0;
    donnees.F[magasin(t[1]) + '-' + cle(t[2], canaux)] = { t: r[0][0], w: sem.map(d => { const x = r[1].find(y => y[0] === d); return [a2(x?.[1] ?? 0), a2(x?.[2] ?? null)]; }),
      ca: r[2].map(x => [cats.indexOf(x[0]), x[1], x[2], x[3]]).sort((a, b) => (b[1] ?? 0) - (a[1] ?? 0)), h: heures, pr: r[4].slice(0, 10).map(x => [produit(x[1]), a2(x[2]), x[3], a2(x[4])]) };
  }
  if (Object.keys(donnees.R).length !== 210 || Object.keys(donnees.F).length !== 75) throw new Error('Export incomplet');
  fs.writeFileSync(path.join(ICI, 'donnees.json'), JSON.stringify(donnees));
}

const scene = `<svg class="scene" viewBox="664 6 790 486" aria-hidden="true" focusable="false">${`<circle cx="1176" cy="62" r="27" fill="#FFC220"/>`}${ville(1196, 300)}${supercentre({ ox: 990, oy: 102, u: 18.2 })}</svg>`;
const favicon = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="11" fill="#0054C8"/><g transform="translate(6 6)" stroke="#FFC220" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M1 5H6L10 24H31L35 10M13 12V17M19 8V17M25 4V17"/><circle cx="14" cy="31" r="2" fill="#FFC220"/><circle cx="28" cy="31" r="2" fill="#FFC220"/></g></svg>');
const donnees = lire('donnees.json').replaceAll('<', '\\u003c'), dessins = `const SCENE = ${JSON.stringify(scene)}, ICONES = ${JSON.stringify(ICONES)};\n`;
const dateExport = new Date(JSON.parse(lire('donnees.json')).meta.export + 'T12:00:00Z').toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const versions = [['Walmart_Streaming_Flow.html', ['style.css'], ['alertes.js', 'app.js'], 'Activez JavaScript pour afficher le rapport.']];
if (equipe) versions.push(['partage/Walmart_Streaming_Flow_avis.html', ['style.css', 'avis.css'], ['alertes.js', 'app.js', 'avis.js'], 'Cet aperçu ne peut pas afficher le rapport. Enregistrez le fichier, puis ouvrez-le dans Edge, Chrome, Firefox ou Safari.']);
for (const [sortie, styles, scripts, sansScript] of versions) {
  const morceaux = { STYLE: styles.map(lire).join(''), SCRIPT: dessins + scripts.map(lire).join(''), DONNEES: donnees, FAVICON: favicon, EXPORT: dateExport, SANS_SCRIPT: sansScript }, fichier = path.join(ICI, '..', sortie);
  const html = lire('gabarit.html').replace(/\{\{(\w+)\}\}/g, (_, k) => morceaux[k]);
  fs.mkdirSync(path.dirname(fichier), { recursive: true }); fs.writeFileSync(fichier, html);
  console.log(sortie, Math.round(html.length / 1024) + ' Ko');
}
