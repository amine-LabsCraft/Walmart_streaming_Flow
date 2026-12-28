import {sequences} from './sequences.mjs';

export function clock(total) {
  const minutes = Math.floor(total / 60);
  return (minutes >= 60 ? Math.floor(minutes / 60)+ ' h ' : '') +
    String(minutes % 60).padStart(minutes>=60 ? 2 : 1,'0')+' min '+String(total % 60).padStart(2,'0')+' s';
}

// La durée affichée est celle d'une lecture silencieuse à vitesse normale.
// Le lecteur vocal attend aussi la fin de la phrase.
function cue(title, text, kind = 'detail') {
  const words = (title+' '+text).trim().split(/\s+/).length;
  const think = kind === 'question' ? 5 : 2;
  return {title, text, kind, seconds:Math.max(6,Math.ceil(words*60/155)+think)};
}
const prologue = {
  id:'prologue', chapter:0, episode:0, title:'Où sont passés les 42 $ ?',
  chapterTitle:'Le ticket de 42 $', folder:'Walmart Streaming Flow',
  readme:'../README.md', source:'../README.md#le-trajet-dune-vente',
  image:'images/accueil/magasin.svg', key:'Lundi à 14 h 05', caption:'La première commande de notre histoire',
  steps:'Une commande → Trois lignes → Une énigme'
};

// Les illustrations restent celles du dépôt, avec une version animée par dossier.
const images = {
  prologue:['images/accueil/magasin.svg','images/pipeline_anime.svg','images/accueil/plan_depot.svg'],
  source:['images/accueil/magasin.svg','images/pipeline_anime.svg'],
  page:['images/order_pulse.png'], pulse:['images/accueil/journee.svg','images/order_pulse.png'],
  schema:['images/accueil/numeros.svg'], airflow:['images/accueil/carte_dag.svg'],
  dag:['images/airflow_dag.svg','images/accueil/carte_dag.svg',null,'images/essai-airflow.png'],
  dbt:['images/dbt_lineage.svg'], modeles:['images/dbt_lineage.svg'], metier:['images/essai-databricks.png'],
  tests:['images/accueil/code_barres.svg'], snap:['images/accueil/etiquettes.svg'],
  dim:['images/star_schema.svg'],gold:['images/accueil/ticket_etoile.svg','images/star_schema.svg'],
  fact:['images/accueil/vie_commande.svg','images/dossiers/gold-fact.svg'],
  power:['01-accueil','02-ventes','03-ecarts'], pages:['02-ventes','04-magasins-fiche-trois-rivieres'],
  rapport:['02-ventes','03-ecarts','04-magasins'], mesures:['02-ventes','06-clients-horaires'],
  rendus:['04-magasins-fiche-trois-rivieres'], accueil:['images/accueil/magasin.svg'],
  atelier:['../powerbi/rapport/ressources/fond-accueil.svg','../powerbi/rapport/ressources/fond-ventes.png'],
  alertes:['../powerbi/rapport/captures/07-alertes.png'],
  session:['../airflow/monitoring/alertmanager/exemples/incident.png'],
  dash:['images/essai-grafana-1-plateforme.png','images/essai-grafana-2-pipeline.png'],
  loki:['images/essai-journal-dbt.png'],exporteur:[null,'images/essai-grafana-3-generateur.png','images/essai-grafana-4-fraicheur.png'],
  site:['../powerbi/rapport/ressources/fond-magasins.svg'],
  images:['images/architecture.svg','images/order_pulse.png'],dessins:['images/dossiers/gold-fact.svg'],
  figures:['images/star_schema.svg'],oral:['images/accueil/vie_commande.svg']
};
// Ces cinq scènes ouvrent leur dossier. Le résumé de chaque chapitre reste à la fin.
const inserts = new Map([
  ['session','La caisse ferme pour la nuit'],
  ['alertes','Les retours de Montréal'],
  ['scripts','Deux scripts, deux missions'],
  ['locaux','Deux erreurs, un total juste'],
  ['fixtures','Le ticket témoin']
]);
export function makeFilm(story,captions,original) {
  const guides = [prologue,...story];
  if (Object.keys(sequences).length!==guides.length) throw new Error('Vérifier le nombre de séquences du film');
  let cursor=0;
  const excerpt=(title,count,chapter)=>{
    const rows=captions.slice(cursor,cursor+count);
    cursor+=count;
    if (rows.length!==count) throw new Error('Répliques manquantes pour '+title);
    const start=rows[0].start, seconds=rows.at(-1).end-start;
    if (!Number.isInteger(start)||!Number.isInteger(seconds)) throw new Error('Durée de scène incorrecte pour '+title);
    if (chapter && rows.some((r,i)=>r.text!==original[(chapter-1)*2+i])) {
      throw new Error('Le résumé ne correspond pas au chapitre '+chapter);
    }
    return {title,kind:'clip',text:rows.map(r=>r.text).join(' '),start,seconds};
  };
  const programme=guides.map((g,i)=>{
    const {id,chapter,episode,chapterTitle,title,folder,readme,source,image,key,caption,steps}=g;
    const lessons=sequences[id];
    if (!lessons?.length) throw new Error('Séquence du film absente pour '+id);
    const cues=[];
    if (inserts.has(id)) cues.push(excerpt(inserts.get(id),4));
    if (i) cues.push(cue('Dans ce dossier',g.lead,'intro'));
    lessons.forEach(([name,body],n)=>{
      const slide=cue(name,body);
      const ref=images[id]?.[i ? n : n-1];
      if (ref) slide.image=/^\d\d-/.test(ref) ? '../powerbi/rapport/captures/'+ref+'.png' : ref;
      cues.push(slide);
    });
    if (i) {
      cues.push(cue('À vous de jouer',g.question,'question'),cue('La réponse',g.answer,'answer'));
      cues.push(cue(i===story.length ? 'Le dernier ticket' : 'Sur la piste de Camille',g.paragraph,'story'));
      if (guides[i+1]?.chapter!==chapter) {
        cues.push(excerpt('Le chapitre en images',2,chapter));
      }
    }
    return {id,chapter,episode,chapterTitle,title,folder,readme,source,image,key,caption,steps,cues,
      seconds:cues.reduce((s,c)=>s+c.seconds,0)};
  });
  if (cursor!==captions.length) throw new Error('Des répliques restent sans scène dans le film');
  return programme;
}
