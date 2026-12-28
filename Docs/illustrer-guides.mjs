// Chaque entrée porte un repère, une explication et un renvoi vers un autre guide.
// Les chemins, le titre et la question restent dans les README.
export const scenes = {
  source: ['caisse', '25 supercentres', 'Les ventes du réseau canadien', 'csv', 'Découvrir les données initiales'],
  pulse: ['caisse', '10 secondes', 'Intervalle par défaut entre deux ventes', 'page', 'Explorer l’écran de caisse'],
  csv: ['colis', '30 021 lignes', 'Pour 10 000 commandes de départ', 'fact', 'Compter les tickets dans Gold'],
  init: ['colis', '6 fichiers CSV', 'Chargés si le volume est neuf', 'schema', 'Voir comment les écritures sont suivies'],
  web: ['ecran', 'Chaque seconde', 'Le navigateur relit l’état de la caisse', 'pulse', 'Comprendre le rythme des ventes'],
  page: ['ecran', 'Order Pulse', 'Les commandes visibles à la caisse', 'web', 'Suivre le clic jusqu’à Flask'],

  schema: ['ticket', 'change_version', 'Un numéro à chaque modification', 'snap', 'Retrouver les états observés'],
  dag: ['camion', '1 000 versions', 'Marge de relecture des commandes', 'macros', 'Comparer la reprise côté Silver'],
  restore: ['colis', '6 tables Bronze', 'Les volumes à vérifier avant la reprise', 'dag', 'Comprendre le blocage de la copie'],

  dbt: ['rayon', '20 modèles SQL', 'Dont cinq intégrés aux requêtes', 'snap', 'Explorer les historiques'],
  analyses: ['livre', 'Analyses SQL', 'Espace réservé aux études ponctuelles', 'fact', 'Trouver le bon montant à analyser'],
  seeds: ['colis', 'Référentiels', 'Emplacement disponible pour dbt seed', 'init', 'Voir le chargement réel des CSV'],
  macros: ['ticket', '10 minutes', 'Marge de relecture des référentiels', 'dag', 'Comparer le filtre en amont'],
  modeles: ['rayon', '6 sources', 'Sept tables Silver, puis huit dans Gold', 'gold', 'Passer au modèle en étoile'],
  sources: ['horloge', '2 heures', 'Seuil de fraîcheur des commandes', 'rules', 'Comparer avec les alertes du DAG'],
  tech: ['rayon', '6 tables', 'Un modèle Silver par table source', 'macros', 'Examiner la fenêtre de reprise'],
  metier: ['colis', 'Une ligne', 'Chaque article commandé garde sa clé', 'tech', 'Retrouver les clés en amont'],
  gold: ['etoile', '7 dimensions', 'Autour des lignes de fact_orders', 'rapport', 'Voir les analyses Power BI'],
  dim: ['etoile', '7 clés', 'Date, produit, magasin et autres axes', 'snap', 'Retrouver les anciens prix'],
  eph: ['rayon', '5 requêtes', 'Le SQL des historiques, sans table dédiée', 'tech', 'Remonter à Silver technique'],
  fact: ['ticket', '42 $ retournés', 'Sur ce ticket, la vente nette passe à 0 $', 'power', 'Voir le calcul dans Power BI'],
  snap: ['etiquette', '5 historiques', 'Les versions observées au fil des lots', 'eph', 'Voir les colonnes suivies'],

  locaux: ["scanner", "Cas locaux", "Détecter un défaut reproductible", "tests", "Voir les tests dbt"],
  fixtures: ["ticket", "Un ticket témoin", "Une variation à la fois", "locaux", "Revenir aux scénarios"],
  tests: ['scanner', '153 tests', '147 bloquants et 6 avertissements', 'dag', 'Identifier les contrôles avant Gold'],
  generic: ['scanner', '2 × 6,47 $', 'Montant attendu sur la ligne de vente', 'tech', 'Voir les règles appliquées à Silver'],
  audit: ["scanner", "Vérification", "Le résultat et la preuve qui le justifie", "chapitres", "Relire les résultats du mémoire"],
  controle: ["scanner", "Deux lectures", "Le chiffre de la page et son témoin", "rendus", "Vérifier les captures"],
  temoin: ['ticket', 'Périmètre égal', 'Recalculer les agrégats à filtres fixes', 'calculs', 'Consulter les formules de référence'],

  airflow: ['camion', '10 ou 11 tâches', 'Selon le mode de publication de Gold', 'monitor', 'Surveiller les exécutions'],
  config: ['horloge', 'airflow.cfg', 'La configuration du poste de travail', 'plugins', 'Explorer les autres montages'],
  plugins: ['colis', 'Extensions', 'Un espace de montage pour Airflow', 'config', 'Distinguer la configuration locale'],
  veille: ['horloge', 'Poste éveillé', 'Le temps de l’exécution du script', 'dash', 'Retrouver le dernier passage du DAG'],

  monitor: ['moniteur', '4 tableaux', '18 règles techniques déclarées', 'rules', 'Comprendre les seuils d’alerte'],
  alloy: ['moniteur', '2 circuits', 'Les métriques et les journaux', 'prom', 'Suivre les métriques'],
  sonde: ['horloge', '5 secondes', 'Délai maximal de la sonde HTTP', 'dash', 'Comparer disponibilité et activité'],
  exporteurs: ['moniteur', '3 lectures', 'La source, Airflow et Gold en option', 'prom', 'Suivre la collecte'],
  exporteur: ['horloge', '15 minutes', 'Durée du cache de Gold si le suivi est actif', 'rules', 'Voir quelles alertes dépendent de Gold'],
  grafana: ['moniteur', '2 sources', 'Prometheus pour les séries, Loki pour les logs', 'provision', 'Voir le chargement de Grafana'],
  dash: ['moniteur', '4 diagnostics', 'Du générateur à la fraîcheur des données', 'rules', 'Rechercher une alerte liée au retard'],
  provision: ['rayon', 'Au démarrage', 'Les sources et tableaux déclarés en YAML', 'datasources', 'Identifier la source d’un panneau'],
  provider: ['horloge', '30 secondes', 'Intervalle de lecture des tableaux JSON', 'grafana', 'Revenir aux écrans de supervision'],
  datasources: ['moniteur', 'Deux accès', 'Une adresse interne par service Docker', 'prom', 'Retrouver les séries numériques'],
  loki: ['livre', '7 jours', 'Conservation locale des journaux', 'alloy', 'Repérer les étiquettes du conteneur'],
  prom: ['moniteur', '15 secondes', 'Intervalle de collecte des métriques', 'runtime', 'Retrouver la cible du générateur'],
  session: ["moniteur", "Session locale", "Envoi facultatif pendant la session", "rules", "Examiner les règles techniques"],
  rules: ['horloge', '90 min + 10 min', 'Seuil de retard du DAG, puis attente', 'prom', 'Remonter à la mesure'],
  runtime: ['ecran', 'Port variable', 'La cible locale publiée par Order Pulse', 'pulse', 'Revenir au générateur'],

  power: ["ecran", "7 pages", "Un accueil et six analyses du réseau", "rendus", "Parcourir les sept pages"],
  rapport: ["ecran", "132 119 $", "Le CA net des treize semaines de référence", "rendus", "Lire les indicateurs affichés"],
  mesures: ["ticket", "235 mesures", "Du chiffre des ventes aux alertes", "pbip", "Découvrir le modèle Power BI"],
  pbip: ['rayon', 'Projet Power BI', 'Le rapport et son modèle sémantique', 'mesures', 'Lire les formules du modèle'],
  rendus: ["ecran", "7 pages", "Du réseau à la fiche magasin", "alertes", "Vérifier les seuils"],
  decors: ["etiquette", "23 décors", "Sept fonds de page, les tuiles et les pictogrammes", "rendus", "Voir le résultat à l’écran"],
  atelier: ['etiquette', 'Du SVG au PNG', 'Les formes qui composent le décor', 'decors', 'Voir les fonds du rapport'],
  alertes: ["ecran", "9 sur 25", "4 critiques et 5 à surveiller", "site", "Revenir au rapport web"],
  site: ['ecran', '285 sélections', 'Un rapport autonome dans le navigateur', 'pbip', 'Retrouver le projet Power BI'],
  claude: ['livre', '4 compétences', 'Du cahier des charges aux contrôles', 'rapport', 'Examiner le résultat'],
  skills: ['rayon', 'Power BI', 'Concevoir, mesurer et vérifier le rapport', 'controle', 'Retrouver les contrôles'],
  design: ["etiquette", "Bleu et jaune", "Une identité commune aux sept pages", "decors", "Voir les fonds utilisés"],
  originaux: ['etiquette', '6 fonds SVG', 'Un original et son rendu PNG par page', 'decors', 'Voir les fichiers du rapport'],
  pages: ["ecran", "6 analyses", "Une réponse pour chaque question métier", "rendus", "Observer chaque page"],
  kpi: ['ticket', 'Panier moyen', 'CA net divisé par les commandes payées', 'fact', 'Vérifier la définition du net'],
  calculs: ['ticket', 'Mesures DAX', 'Les formules candidates du projet', 'rapport', 'Comparer aux mesures retenues'],
  mission: ['livre', 'Du plan au PBIX', 'Les étapes de préparation du rapport', 'power', 'Découvrir les pages livrées'],

  scripts: ["horloge", "À la demande", "Un bilan à la fin de chaque contrôle", "locaux", "Comprendre les tests locaux"],
  docs: ['livre', '8 allées', 'De la première vente à la documentation', 'remise', 'Consulter le mémoire et la soutenance'],
  images: ['etiquette', 'SVG et PNG', 'Les sources illustrées de la visite', 'accueil', 'Explorer les animations'],
  accueil: ['caisse', '8 panneaux', 'Les accès illustrés de la page d’accueil', 'dessins', 'Comparer les schémas techniques'],
  dessins: ['rayon', '3 repères', 'Les étapes de chaque bandeau animé', 'fact', 'Lire un exemple avec fact_orders'],
  pfe: ['livre', 'Deux formats', 'Le mémoire et la présentation orale', 'audit', 'Voir les preuves techniques'],
  remise: ['livre', '2 PDF', 'Le rapport de PFE et la soutenance', 'oral', 'Préparer les notes orales'],
  oral: ['projection', 'Soutenance', 'Le projet raconté devant le jury', 'memoire', 'Approfondir dans le mémoire'],
  projection: ['projection', 'Durées et heures', 'Les données illustrées à l’écran', 'figures', 'Retrouver les figures du mémoire'],
  slides: ['projection', '7 sections', 'Six parties et des réponses en réserve', 'audit', 'Préparer une réponse vérifiable'],
  beamer: ['projection', 'Beamer', 'Les règles de composition des diapositives', 'projection', 'Voir le rendu des graphiques'],
  memoire: ['livre', '10 chapitres', 'De l’introduction à la conclusion', 'oral', 'Passer à la soutenance'],
  annexes: ['livre', '3 annexes', 'Dictionnaire, contrôles et exploitation', 'tests', 'Examiner les tests du projet'],
  chapitres: ['livre', 'Du besoin au bilan', 'La conception expliquée et mesurée', 'audit', 'Vérifier une affirmation'],
  figures: ['etiquette', 'Figures du PFE', 'Architecture, modèle et résultats', 'projection', 'Comparer avec les visuels projetés'],
  ouverture: ['livre', 'Avant le chapitre 1', 'Couverture, résumé et acronymes', 'chapitres', 'Commencer la lecture'],
  styles: ['etiquette', 'Deux styles', 'La charte commune et celle du mémoire', 'memoire', 'Consulter le document composé'],
};

// Illustrations autonomes pour GitHub et la visite locale. La scène reste lisible sans animation.
const navy = '#0b1f63', blue = '#1447d4', yellow = '#ffc220', sky = '#b6d4ff', white = '#fff';
const xml = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const rect = (x,y,w,h,c,r=0) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`;
const dot = (x,y,r,c) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const path = (d,c,w=0) => `<path d="${d}" ${w?`stroke="${c}" fill="none" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"`:`fill="${c}"`}/>`;
const label = (x,y,s,sz,c=white,weight=600,anchor='start') => `<text x="${x}" y="${y}" text-anchor="${anchor}" font-weight="${weight}" font-size="${sz}" fill="${c}">${xml(s)}</text>`;
const at = (x,y,body) => `<g transform="translate(${x} ${y})">${body}</g>`;
const motion = (name,body,delay=0) => `<g class="${name}" style="animation-delay:${delay}s">${body}</g>`;
const repeat = (n,fn) => Array.from({length:n},(_,i)=>fn(i)).join('');
const bars = (x,y,heights,w,gap) => heights.map((h,i)=>at(x+i*(w+gap),y,
  motion('rise',rect(0,-h,w,h,i===heights.length-1?yellow:blue,2),-.37*i))).join('');
const carton = (x,y,w=56,h=48,c=yellow) => at(x,y,rect(0,0,w,h,c,3)+rect(w*.41,0,w*.18,15,white)+
  rect(8,h-13,w*.4,5,navy,1)+rect(w-13,h-13,5,5,navy,1));
const barcode = (x,y) => at(x,y,repeat(24,i=>rect(i*5,0,[1,3,4,2,2,4,1][i%7],37,navy)));
const page = (x,y) => at(x,y,rect(0,0,122,133,white,5)+rect(14,16,63,9,blue,2)+
  repeat(4,i=>rect(14,36+i*11,90-i%2*22,4,sky,2))+bars(14,118,[16,27,20,34],16,8));
const base = rect(5,174,326,7,navy,3);
const screen = rect(47,12,244,138,navy,10)+rect(57,22,224,116,white,4)+
  rect(143,150,52,20,sky)+rect(110,168,118,6,white,3);
const check = (x,y) => at(x,y,dot(0,0,27,yellow)+path('M-13 0l9 9 18-20',navy,7));
const parcel = (x,y) => at(x,y,rect(0,0,72,43,white,4)+rect(8,9,25,6,blue)+rect(8,21,52,4,sky)+rect(8,30,38,4,sky));

function draw(kind) {
  switch (kind) {
    case 'caisse': return base+
      rect(17,123,188,51,navy,6)+rect(24,132,161,31,blue,4)+
      repeat(6,i=>dot(41+i*25,147,8,sky))+
      motion('ride',carton(18,72,56,51)+rect(85,86,31,37,sky,3)+rect(91,77,19,9,white))+
      rect(196,80,112,94,sky,5)+rect(186,77,132,14,white,5)+
      rect(241,54,19,26,navy)+rect(192,8,119,50,navy,6)+label(250,42,'42,00 $',25,white,700,'middle')+
      rect(212,102,80,39,navy,4)+repeat(6,i=>rect(220+i%3*23,109+Math.floor(i/3)*13,17,9,i===5?yellow:white,2))+
      rect(236,151,32,6,blue,3)+motion('glow',path('M154 48L140 115',yellow,5));
    case 'camion': return base+repeat(4,i=>rect(10+i*91,189,35,4,sky,2))+
      motion('drive',rect(18,36,172,101,white,6)+rect(18,110,172,16,yellow)+
      path('M200 63h58l36 43v37h-94z',yellow)+path('M213 75h40l23 30h-63z',navy)+
      rect(12,134,289,16,navy,4)+rect(281,118,13,8,white)+
      [69,244].map(x=>dot(x,151,23,navy)+dot(x,151,11,sky)+dot(x,151,5,blue)).join('')+
      path('M56 73h88m-19-17 20 17-20 17',blue,9)+path('M2 53h34M-11 78h31M2 98h44',sky,5));
    case 'ticket': return base+rect(37,92,254,82,navy,10)+rect(47,104,234,57,sky,5)+
      rect(68,117,193,12,navy,5)+motion('print',path('M87 122V12l13 7 13-7 13 7 13-7 13 7 13-7 13 7 13-7 13 7 13-7 13 7 13-7v110Z',white)+
      rect(104,34,56,7,blue)+rect(104,49,120,5,sky)+rect(104,59,96,5,sky)+barcode(104,74))+
      dot(262,146,6,blue)+motion('glow',dot(262,146,6,yellow));
    case 'colis': return base+rect(20,147,299,27,navy,5)+repeat(10,i=>dot(39+i*29,160,7,sky))+
      motion('ride',carton(24,93,68,54,white)+carton(100,64,82,83)+carton(190,101,71,46,sky))+
      path('M14 25h239l-15-13m15 13-15 13',sky,4);
    case 'rayon': return base+rect(35,10,13,164,navy)+rect(285,10,13,164,navy)+
      repeat(3,row=>at(0,15+row*53,rect(21,43,288,8,sky,2)+
        repeat(4,col=>carton(52+col*57,3,51,40,(row+col)%3===0?yellow:white))))+
      motion('lift',rect(12,160,87,8,yellow,2)+rect(12,123,8,45,yellow,3)+rect(23,124,64,35,blue,4)+rect(34,134,40,5,white)+rect(34,144,25,5,white));
    case 'etiquette': return base+
      path('M14 44h307',navy,9)+rect(27,18,279,25,sky,4)+repeat(6,i=>rect(39+44*i,24,30,14,i===3?yellow:white,2))+
      motion('swing',rect(73,63,194,99,white,7)+rect(73,63,194,28,yellow,5)+
      path('M104 46v26M236 46v26',navy,6)+barcode(91,104)+rect(222,105,28,35,blue,3));
    case 'etoile': {
      const satellites=[[6,12],[132,1],[258,12],[258,77],[224,140],[42,140],[6,77]];
      return satellites.map(([x,y])=>path(`M168 94L${x+34} ${y+20}`,sky,4)+
        parcel(x,y)+motion('glow',dot(x+59,y+11,5,yellow),-.8*x/50-y/80)).join('')+
        rect(115,62,106,64,navy,7)+rect(123,70,90,48,yellow,5)+
        path('M141 84h54m-54 11h54m-54 11h30',navy,5);
    }
    case 'scanner': return base+rect(26,26,280,143,navy,10)+rect(38,37,256,119,white,5)+
      at(55,63,`<g transform="scale(1.82 1.68)">${barcode(0,0)}</g>`)+
      motion('scan',rect(48,51,237,6,yellow,3))+motion('glow',check(292,144));
    case 'horloge': return base+rect(59,126,211,48,navy,6)+
      dot(165,88,86,navy)+dot(165,88,74,white)+
      repeat(12,i=>`<g transform="rotate(${30*i} 165 88)">${rect(162,22,6,12,blue,2)}</g>`)+
      path('M165 88l-30-16',navy,9)+motion('turn',path('M165 88V38',blue,7))+dot(165,88,9,yellow)+
      motion('glow',dot(69,146,6,yellow)+dot(261,146,6,yellow));
    case 'moniteur': return base+screen+rect(57,22,224,21,sky,3)+
      repeat(3,i=>dot(68+i*11,32,3,i===0?blue:white))+
      path('M72 64h192M72 86h192M72 108h192',sky,2)+
      motion('trace',path('M75 95h21l13-27 16 43 20-55 15 39h23l21-19 17 9 39-24',blue,6))+
      dot(260,61,8,yellow);
    case 'ecran': return base+screen+rect(57,22,224,21,blue,2)+rect(74,28,54,8,yellow,2)+
      repeat(3,i=>rect(158+i*36,29,25,6,white,2))+bars(74,124,[23,41,30,52,68],14,6)+
      dot(228,87,35,sky)+dot(228,87,21,white)+path('M228 59a28 28 0 0 1 28 28',blue,13)+
      motion('pointer',path('M228 94l10 44 8-12 14 17 10-9-15-16 15-6Z',navy));
    case 'projection': return base+path('M168 115v57m-36 0 36-48 36 48',navy,7)+
      rect(39,18,258,117,white,5)+rect(27,8,282,13,navy,5)+rect(29,130,278,9,navy,4)+
      rect(61,41,78,10,blue,2)+repeat(4,i=>rect(61,65+12*i,83-i%2*20,5,sky,2))+
      bars(165,111,[22,48,34,65],20,8)+motion('pointer',path('M235 87l69 64',yellow,6));
    case 'livre': return base+rect(24,41,288,120,navy,6)+rect(33,33,270,118,sky,4)+
      path('M168 36Q114 4 42 19v117q75-11 126 16Q228 122 294 136V19Q220 6 168 36',white)+
      path('M168 37v114',sky,5)+rect(59,40,69,9,blue,2)+repeat(6,i=>rect(59,61+11*i,88-i%2*22,4,sky,1))+
      bars(192,114,[27,57,40,67],16,6)+motion('print',path('M256 11v43l10-9 10 9V11',yellow));
    default: throw new Error('Scène inconnue '+kind);
  }
}

const anim = `
.ride{animation:ride 4s ease-in-out infinite alternate}
.drive{animation:drive 5s ease-in-out infinite alternate}
.print{animation:print 3s ease-in-out infinite alternate}
.glow{animation:glow 3s ease-in-out infinite}
.lift{animation:lift 6s ease-in-out infinite}
.swing{transform-origin:170px 45px;animation:swing 3s ease-in-out infinite alternate}
.rise{animation:rise 3s ease-in-out infinite alternate}
.scan{animation:scan 2s ease-in-out infinite alternate}
.turn{transform-origin:165px 88px;animation:turn 12s linear infinite}
.trace{stroke-dasharray:470;animation:trace 5s ease-out infinite}
.pointer{animation:pointer 4s ease-in-out infinite}
.track{animation:track 3s linear infinite}
.stop{animation:stop 9s infinite}
@keyframes ride{to{transform:translateX(42px)}}
@keyframes drive{to{transform:translateX(27px)}}
@keyframes print{to{transform:translateY(10px)}}
@keyframes glow{50%{opacity:.2}}
@keyframes lift{0%,15%,100%{transform:none}38%,50%{transform:translateY(-53px)}72%,85%{transform:translateY(-106px)}}
@keyframes swing{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}
@keyframes rise{from{transform:scaleY(.7)}to{transform:scaleY(1)}}
@keyframes scan{to{transform:translateY(87px)}}
@keyframes turn{to{transform:rotate(360deg)}}
@keyframes trace{0%{stroke-dashoffset:470}65%,100%{stroke-dashoffset:0}}
@keyframes pointer{50%{transform:translate(-32px,-10px)}}
@keyframes track{to{stroke-dashoffset:-36}}
@keyframes stop{0%,27%{fill:#ffc220}33%,100%{fill:#d8e7ff}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}`;

function wrap(line) {
  if (line.length <= 34) return [line];
  const words = line.split(' ');
  let cut = 1;
  while (cut < words.length-1 && words.slice(0,cut).join(' ').length < line.length/2-3) cut++;
  return [words.slice(0,cut).join(' '),words.slice(cut).join(' ')];
}

// La ligne du bas situe la scène dans le récit. Les trois gestes du haut
// restent ceux du dossier, même quand plusieurs dossiers partagent une allée.
function timeline(chapter,episode,total) {
  const tracks = ['Caisse','Livraison','Calcul','Enquête','Rapport','Contrôle','Preuves','Jury'];
  if (!(chapter>=1 && chapter<=tracks.length && episode>0 && episode<=total)) throw new Error('Position du guide inconnue');
  const route = tracks.map((name,i)=>{
    const active = i+1===chapter;
    const color = active ? yellow : i<chapter ? white : '#afc8ff';
    const line = rect(0,0,100,5,active?yellow:i<chapter?'#6ca3ff':'#395592',2);
    const point = active ? path('M44 6h12l-6 6Z',yellow) : '';
    return at(201+i*113,292,line+point+label(50,35,name,19,color,active?700:500,'middle'));
  }).join('');
  return rect(0,281,1120,64,navy)+
    label(26,321,'Dossier '+String(episode).padStart(2,'0')+' / '+total,21,white,600)+route;
}

export function banner({title,aisle,label:verb,steps,episode,chapter},[kind,key,caption],total) {
  const stops = steps.split(' → ');
  if (stops.length !== 3) throw new Error(steps);
  const lines = wrap(caption);
  const size = Math.min(52,Math.floor(775/key.length));
  const sign = path('M68 0v51M204 0v51',sky,5)+
    rect(33,50,214,120,navy,12)+rect(27,43,214,120,white,12)+
    path('M39 43h190q12 0 12 12v39H27V55q0-12 12-12Z',yellow)+
    label(134,79,'Allée 0'+aisle,29,navy,700,'middle')+
    label(134,138,verb,verb.length>10?28:32,navy,700,'middle');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 345" width="1120" height="345" role="img" aria-labelledby="t d" font-family="Bahnschrift,Segoe UI,Arial,sans-serif">
<title id="t">${xml(title)}</title>
<desc id="d">${xml([key,caption,steps].join('. '))}. Chapitre ${chapter}, dossier ${episode} sur ${total}.</desc>
<style>${anim}</style>
<defs>
  <pattern id="dots" width="15" height="15" patternUnits="userSpaceOnUse">${dot(5,5,1.5,'#4370ea')}</pattern>
  <clipPath id="round">${rect(0,0,1120,345,white,20)}</clipPath>
</defs>
<g clip-path="url(#round)">
${rect(0,0,1120,282,'#edf4ff')+rect(0,0,1120,209,blue)+path('M800 0h320v209H682Z','url(#dots)')}
${sign}
${label(278,lines.length===1?100:86,key,size,white,700)}
${lines.map((l,i)=>label(279,lines.length===1?141:125+31*i,l,24,'#e5eeff',500)).join('')}
${at(759,8,draw(kind))}
<path d="M0 209H1120" stroke="${navy}" stroke-width="7"/>
<path class="track" d="M0 209H1120" stroke="${sky}" stroke-width="3" stroke-dasharray="9 9"/>
${stops.map((s,i)=>at(22+i*371,246,
    `<circle class="stop" style="animation-delay:${i*3}s" cx="22" r="20" fill="${i===0?yellow:sky}"/>`+
    label(22,8,i+1,22,navy,700,'middle')+label(57,8,s,Math.min(24,Math.floor(465/s.length)),navy,600)+
    (i===2?'':path('M332 -9l10 9-10 9',blue,4)))).join('\n')}
${timeline(chapter,episode,total)}
</g>
</svg>\n`;
}
