// Fabrique les fonds et les tuiles de la V2 : SVG lisible + PNG en double résolution.
// Usage : OUTILS=<dossier node_modules contenant playwright-core> node generer.mjs [filtre]
import { supercentre, ville } from './illustration.mjs';
import { icone, fleche, marque } from './icones.mjs';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import fs from 'node:fs';
import path from 'node:path';

const ICI = path.dirname(fileURLToPath(import.meta.url)), SORTIE = path.join(ICI, '..');
const C = { bleu: '#0054C8', marine: '#002B68', jaune: '#FFC220', encre: '#101820', fond: '#F0F5FB', blanc: '#FFFFFF', texte: '#425D7B', bord: '#DFE9F5', pale: '#DCEBFF', ciel: '#6FAEE8' };
const doc = (l, h, titre, corps) => `<svg xmlns="http://www.w3.org/2000/svg" width="${l}" height="${h}" viewBox="0 0 ${l} ${h}" role="img" font-family="Segoe UI, sans-serif" aria-label="${titre}">\n<title>${titre}</title>\n${corps}\n</svg>\n`;
const panneau = (x, y, l, h, r = 14) => `<rect x="${x + 0.5}" y="${y + 0.5}" width="${l - 1}" height="${h - 1}" rx="${r}" fill="${C.blanc}" stroke="${C.bord}"/>`;
const texte = (x, y, t, taille, couleur, graisse = 400, o = '') => `<text x="${x}" y="${y}" font-size="${taille}" fill="${couleur}" font-weight="${graisse}" ${o}>${t}</text>`;
const trait = (x, y1, y2, c = '#DCE6F3') => `<path d="M${x} ${y1}V${y2}" stroke="${c}"/>`;

// Cadre commun aux cinq analyses : navigation, repère de page, bandeau d'indicateurs
const analyse = (nom, ic, separateurs, corps) => doc(1440, 810, `Fond de page, ${nom}`, [
  `<rect width="1440" height="810" fill="${C.fond}"/>`, `<rect width="1440" height="60" fill="${C.marine}"/>`, marque(26, 12),
  `<rect x="24" y="74" width="44" height="44" rx="12" fill="${C.pale}"/>`, icone(ic, 34, 84, 24, C.bleu),
  panneau(24, 136, 1392, 108), `<rect x="24" y="136" width="400" height="108" rx="14" fill="${C.bleu}"/>`,
  `<path d="M250 156V224" stroke="#FFFFFF" stroke-opacity=".34"/>`,
  ...separateurs.map(x => trait(x, 158, 222)), corps].join('\n'));

const signe = (x, t) => `<circle cx="${x}" cy="190" r="17" fill="${C.pale}"/><path d="${t === '=' ? `M${x - 7} 186h14M${x - 7} 194h14` : `M${x - 7} 190h14M${x} 183v14`}" stroke="${C.marine}" stroke-width="2.600" stroke-linecap="round"/>`;

// Bandes de la journée au-dessus des 24 heures, d'après dim_time[day_part]
export const HEURES = { x0: 140, pas: 50 };
const bandes = [['Nuit', 0, 7], ['Matin', 7, 4], ['Midi', 11, 3], ['Après-midi', 14, 3], ['Heure de pointe', 17, 3], ['Soirée', 20, 3], ['Nuit', 23, 1]];
const journee = y => bandes.map(([n, d, k]) => {
  const x = HEURES.x0 + d * HEURES.pas, l = k * HEURES.pas, fort = n === 'Heure de pointe';
  return `<rect x="${x + 1.5}" y="${y}" width="${l - 3}" height="18" rx="5" fill="${fort ? C.marine : C.pale}"/>` + texte(x + l / 2, y + 13.2, n, 11.5, fort ? C.blanc : C.marine, 600, 'text-anchor="middle"');
}).join('');

const fonds = {
  'fond-accueil': doc(1440, 810, 'Accueil Walmart Streaming Flow, supercentre en coupe', [
    `<rect width="1440" height="810" fill="${C.fond}"/>`, `<rect width="1440" height="440" fill="${C.bleu}"/>`,
    `<circle cx="1176" cy="62" r="27" fill="${C.jaune}"/>`, ville(1196, 300), supercentre({ ox: 990, oy: 102, u: 18.2 }),
    marque(26, 12), `<rect x="48" y="118" width="72" height="6" rx="3" fill="${C.jaune}"/>`].join('\n')),
  'fond-ventes': analyse('Ventes', 'ventes', [756, 1088], panneau(24, 260, 816, 292) + panneau(856, 260, 560, 292) + panneau(24, 568, 1392, 208)),
  'fond-ecarts': analyse('Écarts', 'ecarts', [], signe(452, '=') + signe(934, '+') +
    `<rect x="488" y="156" width="10" height="10" rx="3" fill="${C.marine}"/><rect x="970" y="156" width="10" height="10" rx="3" fill="#4C93E0"/>` +
    panneau(24, 260, 776, 226) + `<path d="M348 278v190" stroke="${C.bord}" stroke-width="1.5"/>` + panneau(24, 502, 776, 274) + panneau(816, 260, 600, 516)),
  'fond-magasins': analyse('Magasins', 'magasins', [756, 1088], panneau(24, 260, 776, 286) + panneau(816, 260, 600, 286) + panneau(24, 562, 1392, 214)),
  'fond-produits': analyse('Produits', 'produits', [756, 1088], panneau(24, 260, 892, 296) + panneau(932, 260, 484, 296) + panneau(24, 572, 1392, 204)),
  'fond-clients': analyse('Clients et horaires', 'clients', [756, 1088], panneau(24, 260, 1392, 292) + journee(316) + panneau(24, 568, 456, 208) + panneau(496, 568, 480, 208) + panneau(992, 568, 424, 208))
};

// Tuiles d'accueil : une image au repos, une au survol, même gabarit 256 × 212
const tuiles = [
  ['ventes', 'Ventes', ['Comment évolue', 'le CA net ?']],
  ['ecarts', 'Écarts', ['Quel rôle jouent les', 'commandes et le panier ?']],
  ['magasins', 'Magasins', ['Quels magasins', 'se distinguent ?']],
  ['produits', 'Produits', ['Quels articles génèrent', 'le plus de CA ?']],
  ['clients', 'Clients et horaires', ['Quand et à quelle', 'fréquence achète-t-on ?']]
];
for (const [cle, titre, question] of tuiles) for (const survol of [false, true]) {
  const f = survol ? { fond: C.bleu, bord: C.bleu, ic: '#FFFFFF', pastille: '#2C78DE', t: '#FFFFFF', q: '#EAF3FF', fl: C.jaune } : { fond: C.blanc, bord: C.bord, ic: C.bleu, pastille: C.pale, t: C.encre, q: C.texte, fl: C.bleu };
  fonds[`tuile-${cle}${survol ? '-survol' : ''}`] = doc(256, 212, `${titre} : ${question.join(' ')}`, [
    `<rect x="0.5" y="0.5" width="255" height="211" rx="16" fill="${f.fond}" stroke="${f.bord}"/>`,
    `<rect x="20" y="20" width="52" height="52" rx="14" fill="${f.pastille}"/>`, icone(cle, 32, 32, 28, f.ic, 1.8),
    fleche(survol ? 212 : 206, 46, f.fl), texte(20, 116, titre, 23, f.t, 600), texte(20, 152, question[0], 16.5, f.q), texte(20, 176, question[1], 16.5, f.q)].join('\n'));
}

const filtre = process.argv[2] ?? '';
const { chromium } = createRequire(path.join(process.env.OUTILS, 'x.js'))('playwright-core');
const nav = await chromium.launch({ channel: 'msedge' });
await Promise.all(Object.entries(fonds).filter(([n]) => n.includes(filtre)).map(async ([nom, svg]) => {
  fs.writeFileSync(path.join(SORTIE, `${nom}.svg`), svg);
  const [, l, h] = svg.match(/width="(\d+)" height="(\d+)"/).map(Number), k = nom.startsWith('tuile') ? 3 : 2;
  const p = await nav.newPage({ viewport: { width: l, height: h }, deviceScaleFactor: k });
  await p.setContent(`<style>body{margin:0;background:transparent}svg{display:block}</style>${svg}`);
  await p.screenshot({ path: path.join(SORTIE, `${nom}.png`), omitBackground: true }); await p.close();
}));
await nav.close();
console.log(Object.keys(fonds).filter(n => n.includes(filtre)).join('\n'));
