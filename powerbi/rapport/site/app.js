// Version web du rapport Power BI. Les valeurs et les phrases viennent des mesures du modèle,
// calculées une fois pour chaque combinaison de filtres (donnees.json). Le script ne fait que les mettre en page.
const D = JSON.parse(document.getElementById('donnees').textContent);
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const RANG = Object.fromEntries(Object.entries(D.noms).map(([k, l]) => [k, Object.fromEntries(l.map((n, i) => [n, i]))]));
const ech = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const n1 = v => Math.round(v * 10) / 10, suite = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);

/* ---------- Nombres et dates ---------- */
const NB = '\u00a0', FINE = '\u202f', MOINS = '\u2212', formats = {};
function nombre(v, d = 0, signe = false) {
  if (v == null) return '–';
  const s = (formats[d] ??= new Intl.NumberFormat('fr-CA', { minimumFractionDigits: d, maximumFractionDigits: d })).format(Math.abs(v)).replace(/[\s\u00a0\u202f]/g, FINE);
  return (/[1-9]/.test(s) ? (v < 0 ? MOINS : signe ? '+' : '') : '') + s;
}
const argent = (v, d = 0, signe = false) => v == null ? '–' : nombre(v, d, signe) + NB + '$';
const part = (v, d = 1, signe = false) => v == null ? '–' : nombre(v * 100, d, signe) + NB + '%';
const fleche = v => v == null ? '–' : (/[1-9]/.test(nombre(v * 100, 1)) ? (v > 0 ? '▲ ' : '▼ ') : '') + part(v, 1, true);
const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
const ABR = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
const JOURS = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche'];
const date = iso => new Date(iso.slice(0, 10) + 'T00:00:00Z'), quantieme = d => d.getUTCDate() === 1 ? '1er' : d.getUTCDate();
const jourCourt = iso => `${quantieme(date(iso))}${NB}${ABR[date(iso).getUTCMonth()]}`;
const entreDates = (a, b, an) => `${quantieme(a)}${a.getUTCMonth() !== b.getUTCMonth() ? ' ' + MOIS[a.getUTCMonth()] : ''} au ${quantieme(b)} ${MOIS[b.getUTCMonth()]}${an ? ' ' + b.getUTCFullYear() : ''}`;
const semaine = iso => 'Semaine du ' + entreDates(date(iso), new Date(+date(iso) + 6 * 864e5));
const moisLong = m => `${MOIS[+m.slice(5) - 1]} ${m.slice(0, 4)}`, moisCourt = m => `${ABR[+m.slice(5) - 1]}${NB}${m.slice(2, 4)}`;
const PERIODE = entreDates(date(D.meta.periode[0]), date(D.meta.periode[1]), true);
// La période est fixe ici : les rappels du filtre Période et les modes d'emploi propres à Power BI n'ont plus d'objet
const phrase = t => String(t ?? '').replace(', hors filtre Période.', '.').replace(' Hors filtre Période.', '').replace(/ Cliquez sur un produit.*$/, '');

/* ---------- État : tout tient dans l'adresse, donc un lien rouvre la même vue ---------- */
const slug = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const LISTES = { p: D.prov, c: D.canaux, g: D.cats }, CLES = { p: 'province', c: 'canal', g: 'categorie' };
const TOUS = { p: 'Toutes les provinces', c: 'Tous les canaux', g: 'Toutes les catégories' };
const SLUGS = Object.fromEntries(Object.entries(LISTES).map(([k, l]) => [k, l.map(slug)])), SLUGM = D.mag.map(m => slug(m[0]));
const PAGES = {
  accueil: ['Accueil'], ventes: ['Ventes', 'Performance du réseau', 'Comment évolue le CA net ?'], ecarts: ['Écarts', 'Origine de la variation du CA', 'Quel rôle jouent les commandes et le panier ?'],
  magasins: ['Magasins', 'Magasins', 'Quels magasins se distinguent ?'], produits: ['Produits', 'Produits et marques', 'Quels articles génèrent le plus de CA ?'],
  clients: ['Clients et horaires', 'Clients et horaires', 'Quand et à quelle fréquence achète-t-on ?'], alertes: ['Alertes', 'Alertes magasins', 'Quel magasin examiner en premier ?'],
};
let E = { page: 'accueil', vue: '', m: -1, p: 0, c: 0, g: 0 };
let tri = { col: 2, sens: -1 }, branche = { c: 2, g: 0 };
const enTableau = new Set();

function lireAdresse() {
  const [chemin, requete = ''] = decodeURIComponent(location.hash.slice(1)).split('?'), [page, vue = ''] = chemin.split('/'), q = new URLSearchParams(requete);
  const e = { page: PAGES[page] ? page : 'accueil', vue: '', m: -1 };
  for (const k in CLES) e[k] = SLUGS[k].indexOf(q.get(CLES[k])) + 1;
  if (page === 'magasins' && vue) { e.vue = 'fiche'; e.m = SLUGM.indexOf(vue); }
  if ((page === 'produits' && vue === 'quantites') || (page === 'alertes' && AL_VUES.includes(vue))) e.vue = vue;
  return e;
}
function adresse(x = {}) {
  const e = { ...E, ...x }, q = Object.keys(CLES).filter(k => e[k]).map(k => CLES[k] + '=' + SLUGS[k][e[k] - 1]).join('&');
  const vue = e.page === 'magasins' && e.vue === 'fiche' ? '/' + (SLUGM[e.m] ?? 'fiche') : ['produits', 'alertes'].includes(e.page) && e.vue ? '/' + e.vue : '';
  return '#' + e.page + vue + (q ? '?' + q : '');
}
const aller = x => { location.hash = adresse(x); };
const vers = page => adresse({ page, vue: '', m: -1 });
const lienFiche = m => adresse({ page: 'magasins', vue: 'fiche', m });

/* ---------- Lecture des valeurs ---------- */
const bloc = (x = {}) => D.R['' + (x.p ?? E.p) + (x.c ?? E.c) + (x.g ?? E.g)];
const val = (nom, b = bloc()) => b.t[RANG.reseau[nom]], mens = nom => phrase(bloc().m[RANG.mensuel[nom]]);
const fiche = () => D.F[E.m + '-' + E.c], vf = nom => fiche().t[RANG.fiche[nom]];

/* ---------- Briques de page ---------- */
const icone = (nom, c = '') => `<svg class="icone ${c}" viewBox="0 0 24 24" aria-hidden="true"><path d="${ICONES[nom]}"/></svg>`;
const FLECHE = '<svg class="aller" viewBox="0 0 26 18" aria-hidden="true"><path d="M2 9H23M15 1l8 8-8 8"/></svg>';
const CADDIE = '<svg class="caddie" viewBox="0 0 38 35" aria-hidden="true"><path d="M2 5H7L11 24H32L36 10M14 12V17M20 8V17M26 4V17"/><circle cx="15" cy="31" r="2"/><circle cx="29" cy="31" r="2"/></svg>';

// La copie web est figée : le bouton de l'accueil dit de quand datent les chiffres, il n'actualise rien
const instant = (iso, zone) => iso ? [`${iso.slice(8, 10)}/${iso.slice(5, 7)}/${iso.slice(0, 4)}`, 'à', iso.slice(11, 16), ...zone].join(NB) : 'Non disponible';
const fraicheur = () => `<details class="fraicheur"><summary><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3V7M17 3V7M4 10H20M5 5H19A1 1 0 0 1 20 6V20H4V6A1 1 0 0 1 5 5Z"/></svg>Données de l’export</summary><section aria-label="Données de l’export"><h2>Données de l’export</h2><p>Cette page est une copie figée du rapport Power BI. Elle ne se connecte à aucune source.</p><dl><div><dt>Modèle actualisé</dt><dd>${instant(D.meta.modele, ['UTC'])}</dd></div><div><dt>Dernier lot Gold</dt><dd>${instant(D.meta.lot, ['UTC'])}</dd></div><div><dt>Dernière commande</dt><dd>${instant(D.meta.derniere, [])}</dd></div></dl><p>De nouvelles ventes demandent un nouvel export depuis Power BI Desktop, puis la reconstruction de ce fichier.</p><button type="button" data-ferme>Fermer</button></section></details>`;
function barre() {
  const marque = `<a class="marque" href="#accueil" aria-label="Walmart, accueil">${CADDIE}<b>Walmart</b></a>`;
  if (E.page === 'accueil') return `<div class="cadre">${marque}${fraicheur()}</div>`;
  const actif = E.p || E.c || E.g || E.m >= 0 || E.vue || alModifie();
  return `<div class="cadre">${marque}<nav aria-label="Pages du rapport"><ul>${Object.entries(PAGES).map(([k, t]) => `<li><a href="${k === 'accueil' ? '#accueil' : vers(k)}"${k === E.page ? ' aria-current="page"' : ''}>${k === 'alertes' ? icone(k) : ''}${t[0]}</a></li>`).join('')}</ul></nav>
    <button class="remise" data-k="remise" data-remise${actif ? '' : ' disabled'}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9H15A5 5 0 0 1 15 19H9M8 4L3 9L8 14"/></svg><span>Réinitialiser</span></button></div>`;
}
const periode = () => `<div class="champ fixe"><span>Période</span><p>${PERIODE}</p></div>`;
const liste = (k, nom) => `<label class="champ${E[k] ? ' actif' : ''}"><span>${nom}</span><select data-k="s-${k}" data-s="${k}"><option value="0">${TOUS[k]}</option>${LISTES[k].map((o, i) => `<option value="${i + 1}"${E[k] === i + 1 ? ' selected' : ''}>${ech(o)}</option>`).join('')}</select></label>`;
const filtres = () => periode() + liste('p', 'Province') + liste('c', 'Canal') + liste('g', 'Catégorie');
const onglets = (nom, l) => `<nav class="onglets" aria-label="${nom}">${l.map(([t, href, actif]) => `<a href="${href}" data-k="o-${slug(t)}"${actif ? ' aria-current="true"' : ''}>${t}</a>`).join('')}</nav>`;
const entete = (titre, sous, outils = filtres(), vues = '') => `<div class="entete"><div class="intitule"><span class="pastille">${icone(E.page)}</span><div><h1 tabindex="-1">${ech(titre)}</h1><div class="portee"><p>${ech(sous)}</p>${vues}</div></div></div><div class="filtres">${outils}</div></div>`;
// Un indicateur : titre, valeur, précision. La vedette porte en plus deux faits d'appui.
const kpi = (t, v, d, c = '') => `<li class="kpi ${c}"><span>${ech(t)}</span><strong>${ech(v)}</strong><em>${ech(d)}</em></li>`;
const vedette = (t, v, d, faits) => `<li class="kpi vedette"><div><span>${ech(t)}</span><strong>${ech(v)}</strong><em>${ech(d)}</em></div><dl>${faits.map(([a, b]) => `<div><dt>${ech(a)}</dt><dd>${ech(b)}</dd></div>`).join('')}</dl></li>`;
const bandeau = (l, c = '') => `<ul class="bandeau ${c}" aria-label="Indicateurs clés">${l.join('')}</ul>`;
const legende = l => `<ul class="legende">${l.map(([c, t]) => `<li><i class="${c}"></i>${t}</li>`).join('')}</ul>`;
function panneau({ id, titre, sous, outils = '', cles, corps, table, c = '' }) {
  const t = table && enTableau.has(id);
  return `<section class="panneau ${c}" aria-labelledby="t-${id}"><header><div><h2 id="t-${id}">${ech(titre)}</h2>${sous ? `<p>${ech(sous)}</p>` : ''}</div>${outils}${table ? `<button class="bascule" data-k="b-${id}" data-table="${id}" aria-pressed="${!!t}">${t ? 'Graphique' : 'Tableau'}</button>` : ''}</header>${t ? table() : (cles ? legende(cles) : '') + (corps ?? `<div class="graphique" data-g="${id}"></div>`)}</section>`;
}
// Colonnes : { t: titre, n: numérique, h: contenu HTML, s: valeur de tri }
function tableau(nom, cols, lignes, { pied, tri: t, c = '' } = {}) {
  const tete = (k, i) => t ? `<th scope="col" class="${k.n ? 'n' : ''}"${t.col === i ? ` aria-sort="${t.sens > 0 ? 'ascending' : 'descending'}"` : ''}>${k.s ? `<button data-k="tri-${i}" data-tri="${i}">${k.t}<i aria-hidden="true">${t.col === i ? (t.sens > 0 ? '▲' : '▼') : ''}</i></button>` : k.t}</th>` : `<th scope="col" class="${k.n ? 'n' : ''}">${k.t}</th>`;
  const ligne = (l, i) => `<tr>${cols.map((k, j) => j ? `<td class="${k.n ? 'n' : ''}">${k.h(l, i)}</td>` : `<th scope="row">${k.h(l, i)}</th>`).join('')}</tr>`;
  return `<div class="defile ${c}"${c.includes('haut') ? ` tabindex="0" role="region" aria-label="${ech(nom)}"` : ''}><table><caption class="cache">${ech(nom)}</caption><thead><tr>${cols.map(tete).join('')}</tr></thead><tbody>${lignes.map(ligne).join('')}</tbody>${pied ? `<tfoot>${ligne(pied)}</tfoot>` : ''}</table></div>`;
}
const jauge = (v, max, texte) => `<span class="jauge"><i style="width:${n1(100 * Math.max(0, v ?? 0) / (max || 1))}%"></i><b>${texte}</b></span>`;
function jaugeSignee(v, l, texte) {
  const mn = Math.max(0, ...l.map(x => -x)), t = (mn + Math.max(0, ...l)) || 1, larg = 100 * Math.abs(v ?? 0) / t, z = 100 * mn / t;
  return `<span class="jauge"><i class="${v < 0 ? 'moins' : ''}" style="left:${n1(v < 0 ? z - larg : z)}%;width:${n1(larg)}%"></i><b>${texte}</b></span>`;
}
function mini(l, w = 128, h = 26) {
  const v = l.map(x => x ?? 0), mn = Math.min(...v), e = (Math.max(...v) - mn) || 1, pt = v.map((x, i) => [n1(3 + i * (w - 8) / (v.length - 1)), n1(h - 4 - (x - mn) / e * (h - 8))]);
  return `<svg class="mini" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" aria-hidden="true"><polyline points="${pt.join(' ')}"/><circle cx="${pt.at(-1)[0]}" cy="${pt.at(-1)[1]}" r="2.2"/></svg>`;
}

/* ---------- Briques de graphique ---------- */
const regle = document.createElement('canvas').getContext('2d');
const larg = (s, gras = 400, t = 13) => { regle.font = `${gras} ${t}px "Segoe UI", system-ui, sans-serif`; return regle.measureText(s).width; };
const svg = (w, h, nom, corps, groupe) => `<svg width="${w}" height="${n1(h)}" viewBox="0 0 ${w} ${n1(h)}" role="${groupe ? 'group' : 'img'}" aria-label="${ech(nom)}">${corps}</svg>`;
const texte = (x, y, s, c = '', a = 'start') => `<text x="${n1(x)}" y="${n1(y)}" class="${c}" text-anchor="${a}">${ech(s)}</text>`;
function graduations(mn, mx, n = 3) {
  const e = (mx - mn) || 1, p = 10 ** Math.floor(Math.log10(e / n)), k = ([1, 2, 2.5, 5, 10].find(m => e / (p * m) <= n) ?? 10) * p, r = [];
  for (let i = Math.ceil(mn / k - 1e-9); i * k <= mx + k * 1e-9; i++) r.push(i * k);
  return r;
}
function echelle(mn, mx, a, b, n) { if (mx <= mn) mx = mn + 1; const f = v => a + (v - mn) / (mx - mn) * (b - a); f.t = graduations(mn, mx, n); return f; }
// Barres ancrées sur leur origine, arrondies du côté de la donnée
function barreH(x0, x1, y, h, c) {
  if (Math.abs(x1 - x0) < 1.5) return `<rect class="${c}" x="${n1(Math.min(x0, x1) - .5)}" y="${n1(y)}" width="1.5" height="${h}"/>`;
  const s = Math.sign(x1 - x0), r = Math.min(3, Math.abs(x1 - x0) / 2); return `<path class="${c}" d="M${n1(x0)} ${n1(y)}H${n1(x1 - s * r)}q${s * r} 0 ${s * r} ${r}v${h - 2 * r}q0 ${r} ${-s * r} ${r}H${n1(x0)}Z"/>`;
}
function barreV(x, l, y0, y1, c) {
  if (Math.abs(y1 - y0) < 1.5) return `<rect class="${c}" x="${n1(x)}" y="${n1(Math.min(y0, y1) - .5)}" width="${n1(l)}" height="1.5"/>`;
  const s = Math.sign(y1 - y0), r = Math.min(3, Math.abs(y1 - y0) / 2, l / 2); return `<path class="${c}" d="M${n1(x)} ${n1(y0)}V${n1(y1 - s * r)}q0 ${s * r} ${r} ${s * r}h${n1(l - 2 * r)}q${r} 0 ${r} ${-s * r}V${n1(y0)}Z"/>`;
}
const courbe = (pts, c) => { let d = '', leve = true; for (const p of pts) { if (!p) { leve = true; continue; } d += `${leve ? 'M' : 'L'}${n1(p[0])} ${n1(p[1])}`; leve = false; } return `<path class="${c}" d="${d}"/>`; };
const bouton = (k, f, nom, choisi) => `role="button" tabindex="0" data-k="${k}" data-f="${f}" aria-label="${ech(nom)}"${choisi == null ? '' : ` aria-pressed="${!!choisi}"`}`;

// Deux courbes de CA par semaine et, si demandé, les écarts dessous : chaque série garde son échelle et rien ne se superpose
function semaines(w, serie, avecEcarts, h = 0, mini = 206) {
  const n = serie.length, G = 64, pas = (w - G - 8) / n, X = i => G + pas * (i + .5), compare = serie.some(x => x[1] != null), ec = serie.map(x => x[1] == null ? null : x[0] - x[1]), bas = avecEcarts && compare;
  const HA = Math.max(bas ? 150 : mini, h - 44 - (bas ? 146 : 0)), H = 14 + HA + (bas ? 146 : 0) + 30, tous = serie.flat().filter(v => v != null), y = echelle(Math.min(0, ...tous), Math.max(...tous), 14 + HA, 14, bas ? 3 : 4);
  let s = y.t.map(t => `<path class="grille" d="M${G} ${n1(y(t))}H${w}"/>` + texte(G - 10, y(t) + 4, argent(t), 'axe', 'end')).join('');
  const saut = Math.ceil(56 / pas), v = echelle(Math.min(0, ...ec), Math.max(0, ...ec), 14 + HA + 128, 14 + HA + 42), z = v(0);
  const forts = [...ec.keys()].sort((a, b) => Math.abs(ec[b] ?? 0) - Math.abs(ec[a] ?? 0)).slice(0, 2);
  if (bas) s += `<path class="zero" d="M${G} ${n1(z)}H${w}"/>` + texte(G - 10, z + 4, 'Écart', 'axe', 'end');
  s += serie.map((x, i) => {
    const e = ec[i], b = [semaine(D.sem[i]), 'Période choisie : ' + argent(x[0])]; if (x[1] != null) b.push('Période précédente : ' + argent(x[1]), `Écart : ${argent(e, 0, true)}${x[1] > 0 ? ` (${part(e / x[1], 1, true)})` : ''}`);
    const lb = Math.min(34, pas * .62), et = bas && Math.abs(e) >= .5 && (pas >= 45 || forts.includes(i));
    return `<g class="col" data-b="${ech(b.join('\n'))}"><rect class="voile" x="${n1(G + pas * i)}" y="6" width="${n1(pas)}" height="${H - 32}" rx="6"/>${bas && e != null ? barreV(X(i) - lb / 2, lb, z, v(e), e < 0 ? 'encre' : 'ciel') : ''}${et ? texte(X(i), e < 0 ? v(e) + 16 : v(e) - 7, nombre(e, 0, true), 'val', 'middle') : ''}<circle class="point bleu" cx="${n1(X(i))}" cy="${n1(y(x[0]))}" r="4.5"/>${(n - 1 - i) % saut ? '' : texte(X(i), H - 6, jourCourt(D.sem[i]), 'axe', 'middle')}</g>`;
  }).join('');
  if (compare) s += courbe(serie.map((x, i) => x[1] == null ? null : [X(i), y(x[1])]), 'trait avant');
  s += courbe(serie.map((x, i) => [X(i), y(x[0])]), 'trait');
  return svg(w, H, 'CA net par semaine, période choisie et période précédente', s);
}
// Barres horizontales : écarts signés autour de zéro, ou valeurs simples avec un repère
const pasLigne = (h, n) => Math.min(44, Math.max(28, Math.floor(h / n)));
function barresSignees(w, h, nom, l) {
  const H = pasLigne(h - 6, l.length), ep = Math.min(22, H - 12), etroit = w < 470, noms = Math.min(w * .48, Math.max(...l.map(x => larg(x.nom))) + 14), et = x => [argent(x.v, 0, true), etroit || x.pc == null ? '' : part(x.pc, 1, true)], lt = x => larg(et(x).join(' '), 600) + 16;
  const N = l.filter(x => x.v < 0), P = l.filter(x => x.v >= 0), mn = Math.max(0, ...N.map(x => -x.v)), mx = Math.max(0, ...P.map(x => x.v)), gn = Math.max(6, ...N.map(lt)), gp = Math.max(6, ...P.map(lt)), k = Math.max(20, w - noms - gn - gp) / ((mn + mx) || 1), z = noms + gn + mn * k;
  return svg(w, H * l.length + 6, nom, `<path class="zero" d="M${n1(z)} 0V${H * l.length + 4}"/>` + l.map((x, i) => {
    const y = i * H + 3, m = y + H / 2 + 3.5, fin = z + x.v * k, [a, b] = et(x);
    return `<g class="ligne${x.pale ? ' pale' : ''}" ${bouton(x.k, x.f, `${x.nom} : ${et(x).filter(Boolean).join(', ')}. ${x.choisi ? 'Retirer ce filtre' : 'Filtrer le rapport'}`, x.choisi)} data-b="${ech(x.b)}"><rect class="voile" x="0" y="${y}" width="${w}" height="${H - 2}" rx="6"/>${texte(noms - 10, m, x.nom, 'axe', 'end')}${barreH(z, fin, y + (H - 2 - ep) / 2, ep, x.v < 0 ? 'encre' : 'bleu')}<text class="val" x="${n1(x.v < 0 ? fin - 8 : fin + 8)}" y="${n1(m)}" text-anchor="${x.v < 0 ? 'end' : 'start'}">${a}${b ? `<tspan class="sec" dx="5">${b}</tspan>` : ''}</text></g>`;
  }).join(''), true);
}
function barresSimples(w, h, nom, l, repere) {
  const T = repere ? 20 : 2, H = pasLigne(h - T - 4, l.length), ep = Math.min(22, H - 12), noms = Math.min(w * .48, Math.max(...l.map(x => larg(x.nom))) + 14), mx = Math.max(...l.map(x => x.v), repere?.v ?? 0) || 1, k = (w - noms - Math.max(...l.map(x => larg(`${x.a} ${x.d ?? ''}`, 600))) - 18) / mx, xr = repere && noms + repere.v * k;
  const y = i => T + i * H, fin = x => noms + Math.max(0, x.v) * k, ml = repere && larg(repere.t, 400, 12) / 2 + 2;
  // Le repère traverse les barres et s'interrompt derrière une valeur
  const milieu = i => y(i) + (H - 2) / 2, coupe = x => Math.abs(xr - fin(x) - 8 - larg(`${x.a} ${x.d ?? ''}`, 600) / 2) < larg(`${x.a} ${x.d ?? ''}`, 600) / 2 + 6;
  return svg(w, T + H * l.length + 4, nom, l.map((x, i) => `<g class="ligne${x.pale ? ' pale' : ''}" ${x.f ? bouton(x.k, x.f, `${x.nom} : ${x.a} ${x.d ?? ''}. ${x.action}`, x.choisi) : ''} data-b="${ech(x.b)}"><rect class="voile" x="0" y="${y(i)}" width="${w}" height="${H - 2}" rx="6"/>${texte(noms - 10, y(i) + H / 2 + 3.5, x.nom, 'axe', 'end')}${barreH(noms, fin(x), y(i) + (H - 2 - ep) / 2, ep, x.c)}</g>`).join('')
    + (repere ? `<path class="repere" d="M${n1(xr)} ${T - 2}${l.map((x, i) => coupe(x) ? `V${n1(milieu(i) - 9)}M${n1(xr)} ${n1(milieu(i) + 9)}` : '').join('')}V${T + H * l.length}"/>` + texte(Math.min(Math.max(xr, ml), w - ml), 12, repere.t, 'petit', 'middle') : '')
    + l.map((x, i) => `<text class="val fond${x.pale ? ' pale' : ''}" x="${n1(fin(x) + 8)}" y="${n1(y(i) + H / 2 + 3.5)}">${x.a}${x.d ? `<tspan class="sec" dx="5">${x.d}</tspan>` : ''}</text>`).join(''), l.some(x => x.f));
}

/* ---------- Graphiques ---------- */
const bulleEcart = (nom, x) => `${nom}\nÉcart : ${argent(x[1], 0, true)}\nVariation : ${part(x[2], 1, true)}\nCA moyen par magasin : ${argent(x[3])}`;
const lignesEffets = () => {
  const ligne = (b, nom, f, k, choisi, filtre) => ({ nom, q: val('Effet volume', b), a: val('Effet panier', b), e: val('Écart CA', b), dq: val('Détail effet commandes', b), da: val('Détail effet panier', b), f, k, choisi, pale: filtre && !choisi });
  const tri = l => l.filter(x => x.q != null).sort((a, b) => a.e - b.e);
  return [['Par canal', tri([1, 2].map(c => ligne(bloc({ c }), D.canaux[c - 1], 'c:' + c, 'ef-c' + c, E.c === c, E.c)))], ['Par catégorie', tri(suite(1, 6).map(g => ligne(bloc({ g }), D.cats[g - 1], 'g:' + g, 'ef-g' + g, E.g === g, E.g)))]];
};
const GRAPHES = {
  hebdo: (w, h) => semaines(w, bloc().w, true, h),
  semfiche: (w, h) => semaines(w, fiche().w, false, h),
  semalerte: (w, h) => semaines(w, D.F[alDetaille + '-' + E.c].w, false, h, 96),
  provinces: (w, h) => barresSignees(w, h, 'Écart de CA par province', bloc({ p: 0 }).pr.filter(x => x[1] != null).sort((a, b) => a[1] - b[1]).map(x => ({ nom: D.prov[x[0]], v: x[1], pc: x[2], f: 'p:' + (x[0] + 1), k: 'pr-' + x[0], choisi: E.p === x[0] + 1, pale: E.p && E.p !== x[0] + 1, b: bulleEcart(D.prov[x[0]], x) }))),
  effets(w) {
    const groupes = lignesEffets(), l = groupes.flatMap(g => g[1]); if (!l.length) return '<p class="rien">Comparaison indisponible : aucune vente pendant la période précédente.</p>';
    const H = 38, noms = Math.min(w * .44, Math.max(...l.map(x => larg(x.nom))) + 14), tot = w < 520 ? 0 : 84, vs = l.flatMap(x => [x.q, x.a]), mn = Math.max(0, ...vs.map(v => -v)), mx = Math.max(0, ...vs), R = 60, k = (w - noms - tot - 2 * R) / ((mn + mx) || 1), z = noms + R + mn * k;
    let y = 0, s = '';
    for (const [t, ls] of groupes) {
      s += texte(0, y + 16, t, 'groupe') + (tot ? texte(w - 4, y + 16, 'Écart', 'petit', 'end') : ''); y += 24;
      for (const x of ls) {
        const b = (v, yy, c) => barreH(z, z + v * k, yy, 13, c) + texte(z + v * k + (v < 0 ? -7 : 7), yy + 11, argent(v, 0, true), 'val court', v < 0 ? 'end' : 'start');
        s += `<g class="ligne${x.pale ? ' pale' : ''}" ${bouton(x.k, x.f, `${x.nom} : effet du nombre de commandes ${argent(x.q, 0, true)}, effet du panier moyen ${argent(x.a, 0, true)}. ${x.choisi ? 'Retirer ce filtre' : 'Filtrer le rapport'}`, x.choisi)} data-b="${ech(`${x.nom} : ${argent(x.e, 0, true)}\nCommandes : ${argent(x.q, 0, true)}\n${x.dq}\nPanier moyen : ${argent(x.a, 0, true)}\n${x.da}`)}"><rect class="voile" x="0" y="${y}" width="${w}" height="${H - 2}" rx="6"/>${texte(noms - 10, y + 22, x.nom, 'axe', 'end')}${b(x.q, y + 4, 'marine')}${b(x.a, y + 19, 'ciel')}${tot ? texte(w - 4, y + 22, argent(x.e, 0, true), 'val', 'end') : ''}</g>`; y += H;
      }
      s += `<path class="zero" d="M${n1(z)} ${y - H * ls.length}V${y}"/>`; y += 14;
    }
    return svg(w, y, 'Effet du nombre de commandes et effet du panier moyen, par canal et par catégorie', s, true);
  },
  arbre(w0, h) {
    const ecart = x => val('Écart CA', bloc(x)), trier = l => l.filter(x => x.v != null).sort((a, b) => a.v - b.v), legende = 'Décomposition de la variation du CA net par canal, catégorie, puis province ou magasin';
    const cs = trier((E.c ? [E.c] : [1, 2]).map(c => ({ nom: D.canaux[c - 1], v: ecart({ c }), a: 'c:' + c, id: c }))), co = cs.some(x => x.id === branche.c) ? branche.c : branche.c && E.c ? E.c : 0;
    const gs = co ? trier((E.g ? [E.g] : suite(1, 6)).map(g => ({ nom: D.cats[g - 1], v: ecart({ c: co, g }), a: 'g:' + g, id: g }))) : [], go = gs.some(x => x.id === branche.g) ? branche.g : 0;
    // Dernier niveau : les provinces, ou les magasins quand une province est déjà choisie
    const ds = !go ? [] : E.p ? bloc({ c: co, g: go }).st.filter(x => x[2] != null).map(x => ({ nom: D.mag[x[0]][0], v: x[2] })).sort((a, b) => a.v - b.v) : trier(suite(1, 9).map(p => ({ nom: D.prov[p - 1], v: ecart({ p, c: co, g: go }) })));
    const niv = [['', [{ nom: 'Variation du CA net', v: ecart({}), ouvert: true }]], ['Canal', cs.map(x => ({ ...x, ouvert: x.id === co }))], ['Catégorie', gs.map(x => ({ ...x, ouvert: x.id === go }))], [E.p ? 'Magasin' : 'Province', ds]].filter(x => x[1].length);
    const noeud = (n, x, y, T, haut, mx, mots) => {
      const m = x + T / 2, lg = Math.abs(n.v) / mx * T / 2;
      return `<g class="noeud${n.ouvert ? ' ouvert' : ''}" ${n.a ? `role="button" tabindex="0" data-k="ar-${n.a}" data-a="${n.a}" aria-expanded="${n.ouvert}" aria-label="${ech(`${n.nom} : ${argent(n.v, 0, true)}`)}"` : ''} data-b="${ech(`${n.nom}\nÉcart : ${argent(n.v, 0, true)}`)}"><rect class="voile" x="${n1(x - 5)}" y="${n1(y - 5)}" width="${n1(T + 10)}" height="${haut}" rx="6"/><rect class="piste" x="${n1(x)}" y="${n1(y)}" width="${n1(T)}" height="10" rx="2"/><rect class="${n.v < 0 ? 'encre' : 'bleu'}" x="${n1(n.v < 0 ? m - lg : m)}" y="${n1(y)}" width="${n1(Math.max(1.5, lg))}" height="10"/><path class="milieu" d="M${n1(m)} ${n1(y - 2)}v14"/>${mots}</g>`;
    }, plusGrand = l => Math.max(...l.map(n => Math.abs(n.v))) || 1;
    if (w0 < 500) {
      // Écran étroit : les enfants s'ouvrent sous leur parent, décalés
      const suivre = (i, parent) => (niv[i]?.[1] ?? []).flatMap(n => [{ ...n, i }, ...(n.ouvert ? suivre(i + 1, n) : [])]), l = suivre(0);
      return svg(w0, l.length * 42 + 2, legende, l.map((n, j) => { const x = 6 + n.i * 14, T = w0 - x - 6, y = j * 42 + 7; return noeud(n, x, y, T, 39, plusGrand(niv[n.i][1]), texte(x, y + 26, (n.a ? (n.ouvert ? '▾ ' : '▸ ') : '') + n.nom, 'nom') + texte(x + T, y + 26, argent(n.v, 0, true), 'val', 'end')); }).join(''), true);
    }
    const col = w0 / Math.max(3, niv.length), T = col - 26, nb = Math.max(...niv.map(x => x[1].length)), S = Math.min(64, Math.max(50, Math.floor((h - 34) / nb))), HM = nb * S; let s = '', parent = null;
    niv.forEach(([titre, l], i) => {
      const x = i * col, y0 = 30 + (HM - l.length * S) / 2; let suivant = null;
      if (titre) s += texte(x, 14, titre, 'groupe') + `<path class="souligne" d="M${n1(x)} 22h${n1(T)}"/>`;
      l.forEach((n, j) => {
        const y = y0 + j * S, lt = larg(n.nom, n.ouvert ? 600 : 400), nom = lt > T + 20 ? n.nom.slice(0, Math.floor(n.nom.length * (T + 20) / lt) - 1) + '…' : n.nom;
        if (parent) s += `<path class="lien${n.ouvert ? ' ouvert' : ''}" d="M${n1(parent[0])} ${n1(parent[1])}C${n1((parent[0] + x) / 2)} ${n1(parent[1])} ${n1((parent[0] + x) / 2)} ${n1(y + 5)} ${n1(x)} ${n1(y + 5)}"/>`;
        if (n.ouvert) suivant = [x + T, y + 5];
        s += noeud(n, x, y, T, 47, plusGrand(l), texte(x, y + 25, nom, 'nom') + texte(x, y + 40, argent(n.v, 0, true), 'val'));
      });
      parent = suivant;
    });
    return svg(w0, HM + 34, legende, s, true);
  },
  nuage(w, h) {
    const s = bloc().st.filter(x => x[1] != null && x[5] != null), G = 52, H = Math.min(420, Math.max(330, h)), B = 46, ns = s.map(x => x[4]), ps = s.map(x => x[5]), marge = (a, m) => { const mn = Math.min(...a), mx = Math.max(...a), e = (mx - mn) || Math.max(1, mx * .4); return [Math.max(0, mn - e * m), mx + e * m]; };
    const X = echelle(...marge(ns, .07), G + 6, w - 16, w < 500 ? 4 : 6), Y = echelle(...marge(ps, .12), H - B, 16, 4), mca = Math.max(...s.map(x => x[1])), r = x => 5 + 8 * Math.sqrt(Math.max(0, x[1]) / mca), mx = val('Commandes payées') / s.length, my = val('Panier moyen');
    let t = Y.t.map(v => `<path class="grille" d="M${G} ${n1(Y(v))}H${w}"/>` + texte(G - 8, Y(v) + 4, argent(v), 'axe', 'end')).join('') + X.t.map(v => texte(X(v), H - B + 20, nombre(v), 'axe', 'middle')).join('') + texte((G + w) / 2, H - 6, 'Commandes payées', 'axe', 'middle') + texte(G, 11, 'Panier moyen', 'axe');
    if (s.length > 1) t += `<path class="repere" d="M${n1(X(mx))} 18V${H - B}M${G} ${n1(Y(my))}H${w}"/>`;
    const cercles = s.map(x => ({ x: X(x[4]), y: Y(x[5]), r: r(x) })), choix = [...new Set([s.indexOf(s.reduce((a, b) => b[1] > a[1] ? b : a)), s.indexOf(s.reduce((a, b) => b[5] > a[5] ? b : a))])], poses = [];
    t += s.map((x, i) => [x, i]).sort((a, b) => b[0][1] - a[0][1]).map(([x, i]) => `<circle class="bulleca ${x[2] == null ? 'gris' : x[2] < 0 ? 'encre' : 'bleu'}" cx="${n1(cercles[i].x)}" cy="${n1(cercles[i].y)}" r="${n1(cercles[i].r)}" data-f="m:${x[0]}" data-b="${ech(`${D.mag[x[0]][0]}\nCA net : ${argent(x[1])}\nÉvolution : ${part(x[3], 1, true)}\nCommandes : ${nombre(x[4])}\nPanier moyen : ${argent(x[5], 2)}\nCliquez pour ouvrir sa fiche`)}"/>`).join('');
    // Noms et moyennes : posés là où ils ne recouvrent aucun point
    const poser = (mot, places, c, l) => {
      const [x, y, gene] = places.map(([x, y]) => [x, y, (x < G || x + l > w ? 99 : 0) + (y < 24 || y > H - B - 4 ? 99 : 0) + cercles.filter(k => k.x + k.r > x && k.x - k.r < x + l && k.y + k.r > y - 12 && k.y - k.r < y + 3).length * 3 + poses.filter(k => k[0] < x + l && k[0] + k[2] > x && Math.abs(k[1] - y) < 14).length * 9]).sort((a, b) => a[2] - b[2])[0];
      if (gene < 3) { poses.push([x, y, l]); t += texte(x, y, mot, c); } // sans place libre, l'infobulle suffit
    };
    for (const i of choix) { const c = cercles[i], nom = D.mag[s[i][0]][0], l = larg(nom, 600, 12.5); poser(nom, [[c.x + c.r + 6, c.y + 4], [c.x - c.r - 6 - l, c.y + 4], [c.x - l / 2, c.y - c.r - 7], [c.x - l / 2, c.y + c.r + 16]], 'nomme', l); }
    if (s.length > 1) {
      const a = `moyenne ${argent(my, 2)}`, b = `moyenne ${nombre(mx)}`, la = larg(a, 400, 12), lb = larg(b, 400, 12), y = Y(my), x = X(mx);
      const pas = (debut, fin) => suite(0, 24).map(i => debut + (fin - debut) * i / 24);
      poser(a, pas(w - la - 2, G + 4).flatMap(v => [[v, y - 6], [v, y + 15]]), 'petit fond', la); poser(b, pas(H - B - 6, 26).flatMap(v => [[x + 6, v], [x - 6 - lb, v]]), 'petit fond', lb);
    }
    return svg(w, H, 'Commandes payées et panier moyen de chaque magasin. Le tableau « Tous les magasins » donne les mêmes valeurs.', t);
  },
  moyennes(w, h) {
    const m = val('CA moyen par magasin avec ventes'), repere = { v: m, t: `moyenne ${argent(m)}` }, bu = (nom, ca, e, t) => `${nom}\n${t} : ${argent(ca)}\nÉvolution : ${part(e, 1, true)}`;
    const l = E.p ? bloc().st.filter(x => x[1] != null).map(x => ({ nom: D.mag[x[0]][0], v: x[1], e: x[2], pc: x[3], f: 'm:' + x[0], k: 'mo-m' + x[0], action: 'Ouvrir sa fiche', b: bu(D.mag[x[0]][0], x[1], x[3], 'CA net') }))
      : bloc().pr.filter(x => x[3] != null).map(x => ({ nom: D.prov[x[0]], v: x[3], e: x[1], pc: x[2], f: 'p:' + (x[0] + 1), k: 'mo-p' + x[0], action: 'Voir ses magasins', b: bu(D.prov[x[0]], x[3], x[2], 'CA moyen par magasin') }));
    return barresSimples(w, h, 'CA net moyen par magasin', l.sort((a, b) => b.v - a.v).map(x => ({ ...x, a: argent(x.v), d: x.pc == null ? '' : part(x.pc, 1, true), c: x.e == null ? 'gris' : x.e < 0 ? 'encre' : 'bleu' })), l.length > 1 ? repere : null);
  },
  poids(w, h) {
    const l = fiche().ca.filter(x => x[1] != null || x[2] != null), H = Math.min(52, Math.max(40, Math.floor((h - 2) / l.length))), noms = Math.min(w * .4, Math.max(...l.map(x => larg(D.cats[x[0]]))) + 14), mx = Math.max(...l.flatMap(x => [x[1] ?? 0, x[2] ?? 0])) || 1, k = (w - noms - 122) / mx;
    return svg(w, H * l.length + 2, 'Poids des catégories dans le CA du magasin et du réseau', l.map((x, i) => {
      const y = i * H, a = part(x[1] ?? 0), d = x[3] == null ? '' : nombre(x[3], 1, true) + NB + 'pt';
      return `<g class="ligne" data-b="${ech(`${D.cats[x[0]]}\nCe magasin : ${a}\nRéseau : ${part(x[2])}\nÉcart : ${d}`)}"><rect class="voile" x="0" y="${y}" width="${w}" height="${H - 2}" rx="6"/>${texte(noms - 10, y + 21, D.cats[x[0]], 'axe', 'end')}${barreH(noms, noms + (x[1] ?? 0) * k, y + 5, 13, 'bleu')}${barreH(noms, noms + (x[2] ?? 0) * k, y + 20, 10, 'gris')}<text class="val" x="${n1(noms + Math.max(x[1] ?? 0, 0) * k + 8)}" y="${y + 16}">${a}<tspan class="sec" dx="5">${d}</tspan></text></g>`;
    }).join(''));
  },
  heures(w, h) {
    const l = fiche().h, pas = w / 24, H = Math.min(480, Math.max(196, h)), mx = Math.max(...l) || 1, saut = pas < 20 ? 3 : 1, lb = Math.min(24, pas * .72);
    return svg(w, H, 'Commandes payées du magasin par heure locale', l.map((v, i) => { const x = pas * (i + .5), y = H - 24 - v / mx * (H - 48); return `<g class="col" data-b="${ech(`${i}${NB}h à ${(i + 1) % 24}${NB}h\nCommandes : ${v}`)}"><rect class="voile" x="${n1(pas * i)}" y="2" width="${n1(pas)}" height="${H - 24}" rx="5"/>${v ? barreV(x - lb / 2, lb, H - 24, y, 'bleu') + (saut === 1 ? texte(x, y - 6, v, 'val', 'middle') : '') : ''}${i % saut ? '' : texte(x, H - 7, i, 'axe', 'middle')}</g>`; }).join('') + `<path class="zero" d="M0 ${H - 24}H${w}"/>`);
  },
  marques: (w, h) => barresSimples(w, h, 'Premières marques par CA net', bloc().br.map(x => ({ nom: D.marques[x[0]][0], v: x[1], a: argent(x[1]), d: D.marques[x[0]][1] ? 'maison' : '', c: D.marques[x[0]][1] ? 'marine' : 'bleu', b: `${D.marques[x[0]][0]}\nCA net : ${argent(x[1])}\nPart du CA net : ${part(x[1] / val('CA net'))}` }))),
  frequence(w, h) {
    const l = FREQ().map(x => x[1]), t = l.reduce((a, b) => a + b, 0) || 1, pas = w / 6, H = Math.min(320, Math.max(232, h)), mx = Math.max(...l) || 1, lb = Math.min(66, pas - 12);
    return svg(w, H, 'Nombre d’acheteurs selon leur nombre de commandes', FREQ().map(([nom, v], i) => { const x = pas * (i + .5), y = H - 6 - v / mx * (H - 62); return `<g class="col" data-b="${ech(`${nom}\nAcheteurs : ${nombre(v)}\nPart des acheteurs : ${part(v / t)}`)}"><rect class="voile" x="${n1(pas * i + 2)}" y="2" width="${n1(pas - 4)}" height="${H - 6}" rx="6"/>${barreV(x - lb / 2, lb, H - 6, y, i ? 'bleu' : 'ciel')}${texte(x, y - 25, pas < 57 ? ['1', '2', '3', '4', '5', '6 +'][i] : nom, 'axe', 'middle')}${texte(x, y - 8, nombre(v), 'val', 'middle')}</g>`; }).join(''));
  },
  enligne(w, h) {
    const o = bloc().ol, n = o.length, G = 44, sous = o[n - 2] > o[n - 1], pas = (w - G - 14) / n, X = i => G + pas * (i + .5), H = Math.min(320, Math.max(232, h)), y = echelle(0, Math.max(.01, ...o.map(v => v ?? 0)), H - 42, 26, 3), saut = Math.ceil(44 / pas), f = n - 1;
    return svg(w, H, 'Part du CA net réalisée en ligne, par mois', y.t.map(t => `<path class="grille" d="M${G} ${n1(y(t))}H${w}"/>` + texte(G - 8, y(t) + 4, nombre(t * 100, y.t.some(v => (v * 100) % 1) ? 1 : 0) + NB + '%', 'axe', 'end')).join('') + o.map((v, i) => `<g class="col" data-b="${ech(`${moisLong(D.mois[i])}\nPart en ligne : ${part(v)}`)}"><rect class="voile" x="${n1(G + pas * i)}" y="8" width="${n1(pas)}" height="${H - 46}" rx="6"/>${v == null ? '' : `<circle class="point bleu" cx="${n1(X(i))}" cy="${n1(y(v))}" r="4.5"/>`}${(f - i) % saut ? '' : texte(X(i), H - 22, ABR[+D.mois[i].slice(5) - 1], 'axe', 'middle') + texte(X(i), H - 6, D.mois[i].slice(2, 4), 'axe', 'middle')}</g>`).join('') + courbe(o.map((v, i) => v == null ? null : [X(i), y(v)]), 'trait') + (o[f] == null ? '' : `<circle class="bleu bord" cx="${n1(X(f))}" cy="${n1(y(o[f]))}" r="6"/>` + texte(Math.min(X(f), w - 24), y(o[f]) + (sous && y(o[f]) + 26 < H - 42 ? 23 : -13), part(o[f]), 'val', 'middle')));
  },
};
const FREQ = () => ['1 commande', '2 commandes', '3 commandes', '4 commandes', '5 commandes', '6 commandes ou plus'].map((n, i) => [['1 achat', '2 achats', '3 achats', '4 achats', '5 achats', '6 ou plus'][i], val('Acheteurs ' + n) ?? 0]);

/* ---------- Matrices ---------- */
const canaux3 = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), mix = (a, b, t) => { const x = canaux3(a), y = canaux3(b); return x.map((v, i) => Math.round(v + (y[i] - v) * t)); };
const lum = c => c.map(v => v / 255).map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4).reduce((s, v, i) => s + v * [.2126, .7152, .0722][i], 0), clair = c => 1.05 / (lum(c) + .05) > (lum(c) + .05) / .0593;
function matriceEcarts() {
  const v = (p, g) => val('Écart CA', bloc({ p, g })), prov = suite(1, 9).filter(p => v(p, 0) != null).sort((a, b) => v(a, 0) - v(b, 0)), mx = Math.max(1, ...prov.flatMap(p => suite(1, 6).map(g => Math.abs(v(p, g) ?? 0))));
  const cel = (p, g) => { const x = v(p, g), hors = (E.p && E.p !== p) || (E.g && E.g !== g); return `<td class="n${hors ? ' pale' : ''}" style="background:rgb(${x == null ? '255,255,255' : mix('#FFFFFF', x < 0 ? '#A9B7CA' : '#8FC0F5', Math.abs(x) / mx)})" data-b="${ech(`${D.prov[p - 1]}, ${D.cats[g - 1]}\nÉcart : ${argent(x, 0, true)}\nVariation : ${part(val('Écart CA %', bloc({ p, g })), 1, true)}`)}">${argent(x, 0, true)}</td>`; };
  const tete = (k, i, t) => `<button data-k="mx-${k}${i}" data-f="${k}:${i}" aria-pressed="${E[k] === i}">${ech(t)}</button>`;
  return `<div class="defile"><table class="ecarts"><caption class="cache">Écart de CA net par province et par catégorie, en dollars</caption><thead><tr><th scope="col">Province</th>${suite(1, 6).map(g => `<th scope="col" class="n">${tete('g', g, D.cats[g - 1])}</th>`).join('')}<th scope="col" class="n">Total</th></tr></thead><tbody>${prov.map(p => `<tr><th scope="row">${tete('p', p, D.prov[p - 1])}</th>${suite(1, 6).map(g => cel(p, g)).join('')}<td class="n total">${argent(v(p, 0), 0, true)}</td></tr>`).join('')}</tbody><tfoot><tr><th scope="row">Total</th>${suite(1, 6).map(g => `<td class="n">${argent(v(0, g), 0, true)}</td>`).join('')}<td class="n total">${argent(v(0, 0), 0, true)}</td></tr></tfoot></table></div>`;
}
const BANDES = [['Nuit', 7], ['Matin', 4], ['Midi', 3], ['Après-midi', 3], ['Heure de pointe', 3], ['Soirée', 3], ['Nuit', 1]];
function matriceHoraire() {
  const h = bloc().h, mx = Math.max(1, ...h), t = h.reduce((a, b) => a + b, 0), som = f => h.reduce((s, v, i) => s + (f(i) ? v : 0), 0);
  const cel = (j, i) => { const v = h[j * 24 + i], x = v / mx, c = v ? x < .5 ? mix('#E7F2FF', '#72ACEA', x * 2) : mix('#72ACEA', '#003A87', x * 2 - 1) : canaux3('#F1F7FE'); return `<td class="${v ? clair(c) ? 'blanc' : '' : 'nul'}" style="background:rgb(${c})" data-b="${ech(`${JOURS[j]} de ${i}${NB}h à ${(i + 1) % 24}${NB}h\nCommandes payées : ${v}\nPart du total : ${part(v / (t || 1))}`)}">${v}</td>`; };
  return `<div class="defile"><table class="horaire"><caption class="cache">Commandes payées par jour de la semaine et heure locale</caption><thead><tr class="bandes"><td></td>${BANDES.map(([n, l]) => `<th scope="colgroup" colspan="${l}"><span class="${n === 'Heure de pointe' ? 'pointe' : ''}">${n}</span></th>`).join('')}<td></td></tr><tr><th scope="col">Jour</th>${suite(0, 23).map(i => `<th scope="col">${String(i).padStart(2, '0')}${NB}h</th>`).join('')}<th scope="col">Total</th></tr></thead><tbody>${JOURS.map((n, j) => `<tr><th scope="row">${n}</th>${suite(0, 23).map(i => cel(j, i)).join('')}<td class="total">${nombre(som(i => Math.floor(i / 24) === j))}</td></tr>`).join('')}</tbody><tfoot><tr><th scope="row">Total</th>${suite(0, 23).map(k => `<td>${nombre(som(i => i % 24 === k))}</td>`).join('')}<td class="total">${nombre(t)}</td></tr></tfoot></table></div>`;
}
function grilleRangs() {
  const l = bloc().rg.map((x, i) => [i, x]).filter(x => x[1]).sort((a, b) => a[1].at(-1) - b[1].at(-1) || a[0] - b[0]), rang = l.length > 1;
  return `<div class="defile"><table class="rangs"><caption class="cache">${ech(mens('Titre historique catégories'))}</caption><thead><tr><th scope="col">Catégorie</th>${D.mois.map(m => `<th scope="col">${moisCourt(m)}</th>`).join('')}</tr></thead><tbody>${l.map(([c, x]) => `<tr><th scope="row">${ech(D.cats[c])}</th>${x.map((v, i) => `<td class="${rang && v === '1' ? 'un' : rang && v === '2' ? 'deux' : ''}" data-b="${ech(`${D.cats[c]}, ${moisLong(D.mois[i])}\nCA net : ${argent(bloc().cm[c]?.[i])}${rang && v ? `\nRang : ${v}` : ''}`)}">${v ?? '–'}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
}

/* ---------- Tableaux de repli : les mêmes valeurs, en lignes ---------- */
const col = (t, h, n = true, s) => ({ t, h, n, s });
const tableSemaines = serie => tableau('CA net par semaine', [col('Semaine', (_, i) => semaine(D.sem[i]).replace('Semaine du ', ''), false), col('Période choisie', x => argent(x[0])), col('Période précédente', x => argent(x[1])), col('Écart', x => x[1] == null ? '–' : argent(x[0] - x[1], 0, true))], serie);
const nomMagasin = i => `<a href="${lienFiche(i)}" data-k="lm-${i}">${ech(D.mag[i][0])}</a>`;

/* ---------- Pages ---------- */
const VUES = {
  accueil: () => `<section class="hero"><div class="cadre"><div class="accroche"><p>Bienvenue</p><h1 tabindex="-1">Performance commerciale</h1><p class="perimetre">Réseau canadien de ${D.mag.length} supercentres. Données simulées.</p><p class="date-export">Données de l’export : ${instant(D.meta.modele, ['UTC'])}. Dernière commande : ${instant(D.meta.derniere, [])}.</p></div>${SCENE}</div></section>
    <section class="cadre choix"><h2>Choisissez une analyse</h2><ul>${Object.entries(PAGES).slice(1, 6).map(([k, t]) => `<li><a href="#${k}"><span class="pastille">${icone(k)}</span>${FLECHE}<strong>${t[0]}</strong><span>${t[2].replace(' ?', NB + '?')}</span></a></li>`).join('')}</ul><a class="acces" href="#alertes">${icone('alertes')}<strong>${PAGES.alertes[1]}</strong><span>${PAGES.alertes[2].replace(' ?', NB + '?')}</span>${FLECHE}</a></section>`,

  alertes: () => vueAlertes(),

  ventes() {
    const b = bloc(), pires = b.st.map((x, i) => [...x, i]).filter(x => x[2] != null).sort((a, c) => a[2] - c[2]).slice(0, 5), ec = pires.map(x => x[2]);
    return entete(PAGES.ventes[1], val('Portée comparaison')) + bandeau([
      vedette('CA net', argent(val('CA net')), val('Évolution CA'), [['En magasin', val('Appui en magasin')], ['En ligne', val('Appui en ligne')]]),
      kpi('Commandes payées', nombre(val('Commandes payées')), val('Évolution commandes')), kpi(val('Libellé panier'), argent(val('Panier moyen'), 2), val('Évolution panier')), kpi('Taux de retour en valeur', part(val('Taux de retour en valeur')), val('Détail retours'))])
      + `<div class="grille g-ventes">${panneau({ id: 'hebdo', titre: 'CA net par semaine et écart avec la période précédente', sous: val('Message semaine clé'), cles: [['trait', 'Période choisie'], ['trait avant', 'Période précédente'], ['ciel', 'Semaine en hausse'], ['encre', 'Semaine en baisse']], table: () => tableSemaines(b.w) })}
      ${panneau({ id: 'provinces', titre: 'Écart de CA par province', sous: val('Message provinces', bloc({ p: 0 })), table: () => tableau('Écart de CA par province', [col('Province', x => ech(D.prov[x[0]]), false), col('Écart', x => argent(x[1], 0, true)), col('Variation', x => fleche(x[2]))], bloc({ p: 0 }).pr.filter(x => x[1] != null).sort((a, c) => a[1] - c[1])) })}
      ${pires.length ? panneau({ id: 'baisses', c: 'large', titre: val('Titre variations magasins'), sous: val('Message magasins'), corps: tableau(val('Titre variations magasins'), [col('Magasin', x => nomMagasin(x[0]), false), col('Province', x => ech(D.prov[D.mag[x[0]][1]]), false), col('CA net', x => argent(x[1])), col('Écart $', x => jaugeSignee(x[2], ec, argent(x[2], 0, true))), col('Écart %', x => part(x[3], 1, true)), col('Commandes', x => nombre(x[4])), col('CA par semaine', x => mini(b.sw[x.at(-1)]))], pires, { c: 'reseau' }) }) : ''}</div>`;
  },

  ecarts() {
    const ind = val('Écart CA') == null;
    return entete(PAGES.ecarts[1], val('Portée comparaison')) + bandeau([
      vedette('Variation du CA net', argent(val('Écart CA'), 0, true), val('Évolution relative CA'), [['Période choisie', argent(val('CA net'))], ['Période précédente', argent(val('CA net période précédente'))]]),
      kpi('Effet du nombre de commandes', argent(val('Effet volume'), 0, true), val('Détail effet commandes'), 'egal marine'), kpi('Effet du panier moyen', argent(val('Effet panier'), 0, true), val('Détail effet panier'), 'plus ciel')], 'equation')
      + `<div class="grille g-ecarts">${panneau({ id: 'effets', titre: 'Commandes ou panier ?', sous: val('Message effets canal'), cles: [['marine', 'Nombre de commandes'], ['ciel', 'Panier moyen']], table: () => tableau('Effets par canal et par catégorie', [col('Canal ou catégorie', x => ech(x.nom), false), col('Effet commandes', x => argent(x.q, 0, true)), col('Effet panier', x => argent(x.a, 0, true)), col('Écart', x => argent(x.e, 0, true))], lignesEffets().flatMap(x => x[1])) })}
      ${panneau({ id: 'arbre', titre: 'Où se concentre la variation ?', sous: 'Ouvrez un canal, puis une catégorie, pour suivre la branche.', corps: ind ? '<p class="rien">Comparaison indisponible pour cette sélection.</p>' : '<div class="graphique" data-g="arbre"></div>' })}
      ${panneau({ id: 'matrice', c: 'large', titre: 'Variation par province et par catégorie', sous: val('Message catégorie contrastée'), corps: matriceEcarts() })}</div>`;
  },

  magasins() {
    const fic = E.vue === 'fiche', vues = onglets('Vues de la page Magasins', [['Réseau', adresse({ vue: '', m: -1 }), !fic], ['Fiche magasin', adresse({ vue: 'fiche' }), fic]]);
    if (fic) return ficheMagasin(vues);
    const b = bloc(), mca = Math.max(...b.st.map(x => x[1] ?? 0));
    const cols = [col('Magasin', x => nomMagasin(x[0]), false, x => D.mag[x[0]][0]), col('Province', x => ech(D.prov[D.mag[x[0]][1]]), false, x => D.prov[D.mag[x[0]][1]]), col('CA net', x => jauge(x[1], mca, argent(x[1])), true, x => x[1]), col('Évolution', x => fleche(x[3]), true, x => x[3]), col('Commandes', x => nombre(x[4]), true, x => x[4]), col('Panier moyen', x => argent(x[5], 2), true, x => x[5]), col('Taux de retour', x => part(x[6]), true, x => x[6]), col('CA par semaine', x => mini(b.sw[x.at(-1)]))];
    const cle = cols[tri.col].s, l = b.st.map((x, i) => [...x, i]).sort((x, y) => { const a = cle(x), c = cle(y); return a == null ? 1 : c == null ? -1 : (typeof a === 'string' ? a.localeCompare(c, 'fr') : a - c) * tri.sens; });
    return entete(PAGES.magasins[1], val('Portée courte'), filtres(), vues) + bandeau([
      vedette('Magasins en croissance', val('Magasins en croissance sur total'), val('Détail magasins en recul'), [['Gains cumulés', argent(val('Gains des magasins'), 0, true)], ['Pertes cumulées', argent(val('Pertes des magasins'), 0, true)]]),
      kpi('CA net moyen par magasin', argent(val('CA moyen par magasin avec ventes')), val('Étendue CA magasins')), kpi('Part des 5 premiers magasins', part(val('Part des 5 premiers magasins')), val('Détail 5 premiers magasins')), kpi('Taux de retour en valeur', part(val('Taux de retour en valeur')), val('Magasin le plus de retours'))])
      + `<div class="grille g-magasins">${panneau({ id: 'nuage', titre: 'Commandes et panier moyen par magasin', sous: val('Message nuage'), cles: [['rond bleu', 'CA en hausse'], ['rond encre', 'CA en baisse'], ['tirets', 'moyennes'], ['tailles', 'taille : CA net']] })}
      ${panneau({ id: 'moyennes', titre: E.p ? `CA net par magasin : ${D.prov[E.p - 1]}` : 'CA net moyen par magasin et évolution, par province', sous: E.p ? 'Cliquez sur un magasin pour ouvrir sa fiche.' : 'Cliquez sur une province pour voir ses magasins.', outils: E.p ? `<button class="bascule" data-k="retour-p" data-f="p:0">Toutes les provinces</button>` : '' })}
      ${panneau({ id: 'tous', c: 'large', titre: l.length > 1 ? 'Tous les magasins' : 'Magasin', sous: 'Cliquez sur un magasin pour ouvrir sa fiche, sur un en-tête pour changer le tri.', corps: tableau('Tous les magasins', cols, l, { tri, c: 'haut reseau' }) })}</div>`;
  },

  produits() {
    const b = bloc(), q = E.vue === 'quantites', l = q ? b.tq : b.tc, mca = Math.max(...l.map(x => q ? x[3] : x[1])), nom = col('Produit', x => ech(D.prod[x[0]]), false), evo = col('Évolution du CA', x => fleche(x[2])), prix = col('Prix moyen', x => argent(x[4], 2));
    const titre = l.length < 10 ? `Produits vendus, par ${q ? 'quantité' : 'CA net'}` : `Les 10 premiers produits par ${q ? 'quantité' : 'CA net'}`, dm = [...b.dm].sort((x, y) => y[1] - x[1]), mdm = Math.max(...dm.map(x => x[1]));
    return entete(PAGES.produits[1], val('Portée comparaison')) + bandeau([
      vedette('Part des 10 premiers', part(val('Part des 10 premiers produits')), val('Évolution concentration'), [['CA de ces 10 produits', argent(val('CA des 10 premiers produits'))], ['Références vendues', nombre(val('Références vendues'))]]),
      kpi('Articles vendus', nombre(val('Articles vendus')), val('Évolution articles')), kpi('Prix moyen vendu', argent(val('Prix moyen vendu'), 2), val('Évolution prix moyen')), kpi('Part des marques maison', part(val('Part marques maison')), val('Évolution marques maison'))])
      + `<div class="grille g-produits">${panneau({ id: 'produits', titre, outils: onglets('Classement des produits', [['CA net', adresse({ vue: '' }), !q], ['Quantités', adresse({ vue: 'quantites' }), q]]), corps: tableau(titre, q ? [nom, col('Articles', x => jauge(x[3], mca, nombre(x[3]))), col('CA net', x => argent(x[1])), evo, prix] : [nom, col('CA net', x => jauge(x[1], mca, argent(x[1]))), evo, col('Articles', x => nombre(x[3])), prix], l) })}
      ${b.br.length ? panneau({ id: 'marques', titre: b.br.length < 8 ? 'Marques vendues, par CA net' : 'Les 8 premières marques par CA net', table: () => tableau('Marques par CA net', [col('Marque', x => ech(D.marques[x[0]][0]), false), col('Type', x => D.marques[x[0]][1] ? 'Marque maison' : 'Marque nationale', false), col('CA net', x => argent(x[1]))], b.br) }) : panneau({ id: 'marques', titre: 'Marques vendues, par CA net', corps: '<p class="rien">Ces ventes concernent seulement des produits frais, vendus sans marque.</p>' })}
      ${panneau({ id: 'rangs', titre: mens('Titre historique catégories'), corps: grilleRangs() })}
      ${panneau({ id: 'mois', titre: mens('Titre dernier mois'), corps: tableau(mens('Titre dernier mois'), [col('Catégorie', x => ech(D.cats[x[0]]), false), col('CA net', x => jauge(x[1], mdm, argent(x[1]))), col('Évolution', x => fleche(x[2])), col('CA par mois', x => mini(b.cm[x[0]] ?? [], 84))], dm, { c: 'serre' }) })}</div>`;
  },

  clients() {
    const hors = E.c === 1, web = (n, f) => hors ? 'Hors périmètre' : f(val(n)), lc = [1, 2].filter(c => !E.c || E.c === c).map(c => [D.canaux[c - 1], bloc({ c })]).filter(x => val('CA net', x[1]) != null), t = f => x => f(x[1]);
    const fr = FREQ(), nb = fr.reduce((s, x) => s + x[1], 0) || 1;
    return entete(PAGES.clients[1], val('Portée comparaison')) + bandeau([
      vedette('Clients acheteurs', nombre(val('Clients acheteurs')), val('Évolution acheteurs'), [['CA net par acheteur', argent(val('CA par acheteur'), 2)], ['Commandes par acheteur', nombre(val('Commandes par acheteur'), 1)]]),
      kpi('Clients inscrits', nombre(val('Clients inscrits')), val('Détail inscrits')), kpi('Clients récurrents', part(val('Clients récurrents %')), val('Détail récurrents')), kpi('Part du CA net en ligne', web('Part en ligne', part), val('Évolution part en ligne'), hors ? 'sans' : ''), kpi('Commandes en ligne annulées', web("Taux d'annulation en ligne", part), val('Détail annulations en ligne'), hors ? 'sans' : '')], 'cinq')
      + `<div class="grille g-clients">${panneau({ id: 'horaire', c: 'large', titre: 'Commandes payées par jour de la semaine et heure locale', sous: val('Sous-titre créneaux'), corps: matriceHoraire() })}
      ${panneau({ id: 'frequence', titre: 'Acheteurs selon leur nombre de commandes', sous: val('Message fréquence'), table: () => tableau('Acheteurs selon leur nombre de commandes', [col('Commandes', x => x[0], false), col('Acheteurs', x => nombre(x[1])), col('Part', x => part(x[1] / nb))], fr) })}
      ${panneau({ id: 'enligne', titre: 'Part du CA net en ligne, par mois', sous: mens('Sous-titre part en ligne'), corps: hors ? '<p class="rien">Le canal en ligne n’est pas retenu dans la sélection.</p>' : null, table: hors ? null : () => tableau('Part du CA net en ligne, par mois', [col('Mois', (_, i) => moisLong(D.mois[i]), false), col('Part en ligne', x => part(x))], bloc().ol) })}
      ${panneau({ id: 'canaux', titre: 'En magasin et en ligne', sous: val('Message canaux'), corps: tableau('Résultats par canal', [col('Canal', x => x[0], false), col('CA net', t(b => argent(val('CA net', b)))), col('Évolution', t(b => fleche(val('Écart CA %', b)))), col('Commandes', t(b => nombre(val('Commandes payées', b)))), col('Panier', t(b => argent(val('Panier moyen', b), 2)))], lc, { pied: ['Total', bloc()], c: 'serre aere' }) })}</div>`;
  },
};

function ficheMagasin(vues) {
  const choix = `<label class="champ magasin${E.m >= 0 ? ' actif' : ''}"><span>Magasin</span><select data-k="s-m" data-s="m"><option value="-1">Choisir un magasin</option>${D.prov.map((p, i) => `<optgroup label="${ech(p)}">${D.mag.map((m, j) => m[1] === i ? `<option value="${j}"${E.m === j ? ' selected' : ''}>${ech(m[0])}</option>` : '').join('')}</optgroup>`).join('')}</select></label>`;
  const outils = periode() + choix + `<button class="effacer" data-k="effacer" data-f="m:-1"${E.m < 0 ? ' disabled' : ''}>Effacer</button>` + liste('c', 'Canal');
  if (E.m < 0) {
    // Fiche vide : pas de chiffre du réseau qu'on pourrait attribuer à un magasin, mais un choix direct
    return entete('Choisissez un magasin', 'Dans la liste ou ci-dessous', outils, vues) + `<div class="index">${D.prov.map((p, i) => `<section><h2>${ech(p)}</h2><ul>${D.mag.map((m, j) => m[1] === i ? `<li>${nomMagasin(j)}</li>` : '').join('')}</ul></section>`).join('')}</div>`;
  }
  const f = fiche(), mca = Math.max(...f.pr.map(x => x[1])), note = E.g || E.p ? `<p class="note">La fiche montre toutes les catégories du magasin : les filtres Province et Catégorie s’appliquent aux autres pages.</p>` : '';
  return entete(vf('Magasin choisi'), vf('Fiche repère'), outils, vues) + note + bandeau([
    vedette('CA net', argent(vf('Fiche CA net')), vf('Fiche détail CA'), [['En magasin', vf('Fiche en magasin')], ['En ligne', vf('Fiche en ligne')]]),
    kpi('Commandes payées', nombre(vf('Fiche commandes')), vf('Fiche détail commandes')), kpi('Panier moyen', argent(vf('Fiche panier moyen'), 2), vf('Fiche détail panier')), kpi('Taux de retour en valeur', part(vf('Fiche taux de retour')), vf('Fiche détail retours'))])
    + `<div class="grille g-fiche">${panneau({ id: 'semfiche', titre: 'CA net par semaine', sous: vf('Fiche message semaines'), cles: [['trait', 'Période choisie'], ['trait avant', 'Période précédente']], table: () => tableSemaines(f.w) })}
    ${panneau({ id: 'poids', titre: 'Poids des catégories dans les ventes', sous: vf('Fiche rayon distinctif'), cles: [['bleu', 'Ce magasin'], ['gris', 'Réseau']], table: () => tableau('Poids des catégories', [col('Catégorie', x => ech(D.cats[x[0]]), false), col('Ce magasin', x => part(x[1] ?? 0)), col('Réseau', x => part(x[2])), col('Écart', x => x[3] == null ? '–' : nombre(x[3], 1, true) + NB + 'pt')], f.ca) })}
    ${panneau({ id: 'heures', titre: 'Commandes payées par heure locale', sous: phrase(vf('Fiche message heures')), table: () => tableau('Commandes par heure locale', [col('Heure', (_, i) => `${i}${NB}h`, false), col('Commandes', x => x)], f.h, { c: 'haut' }) })}
    ${panneau({ id: 'prodfiche', titre: f.pr.length < 10 ? 'Produits du magasin' : 'Les 10 premiers produits du magasin', sous: vf('Fiche produit phare'), corps: tableau('Premiers produits du magasin', [col('Produit', x => ech(D.prod[x[0]]), false), col('CA net', x => jauge(x[1], mca, argent(x[1]))), col('Articles', x => nombre(x[2])), col('Retourné', x => argent(x[3]))], f.pr, { c: 'serre' }) })}</div>`;
}
function pageVide() {
  const l = Object.keys(CLES).filter(k => E[k]), av = val('CA net période précédente');
  return entete(PAGES[E.page][1], `Du ${PERIODE}`) + `<section class="vide"><h2>Aucune vente pour cette sélection</h2><p>${l.map(k => ech(LISTES[k][E[k] - 1])).join(', ')} : aucune commande payée du ${PERIODE}.${av ? ` La période précédente comptait ${argent(av)} de CA net.` : ''}</p><p>Retirez un filtre pour continuer :</p><div>${l.map(k => `<button data-k="v-${k}" data-f="${k}:0">${ech(LISTES[k][E[k] - 1])}</button>`).join('')}</div></section>`;
}

/* ---------- Affichage ---------- */
function dessiner() {
  const els = $$('[data-g]'), k = document.activeElement?.closest?.('[data-g] [data-k]')?.dataset.k, trace = (el, h) => { el.innerHTML = GRAPHES[el.dataset.g](Math.max(240, Math.floor(el.clientWidth)), h); };
  els.forEach(el => trace(el, 0));
  const libre = els.map(el => el.clientHeight); // dans une ligne de panneaux, chacun prend la hauteur du plus grand
  els.forEach((el, i) => { if (libre[i] > el.firstElementChild.getBoundingClientRect().height + 4) trace(el, libre[i]); });
  if (k) $(`[data-g] [data-k="${CSS.escape(k)}"]`)?.focus({ preventScroll: true });
}
function rendre(nouvellePage) {
  const k = document.activeElement?.closest?.('[data-k]')?.dataset.k, vide = !['accueil', 'alertes'].includes(E.page) && !(E.page === 'magasins' && E.vue === 'fiche') && val('CA net') == null;
  document.body.className = 'p-' + E.page;
  $('#barre').innerHTML = barre(); $('#contenu').innerHTML = `<div class="${E.page === 'accueil' ? '' : 'cadre'}">${vide ? pageVide() : VUES[E.page]()}</div>`;
  document.title = (E.page === 'accueil' ? '' : (E.vue === 'fiche' && E.m >= 0 ? D.mag[E.m][0] : PAGES[E.page][0]) + ', ') + 'Walmart · Rapport à 7 pages';
  cacher(); dessiner(); const mh = $('.horaire')?.parentElement; if (mh) mh.scrollLeft = 7 * $('.horaire td').nextElementSibling.offsetWidth / 7;
  $('.barre [aria-current]')?.scrollIntoView({ block: 'nearest', inline: 'center' });
  if (nouvellePage) { scrollTo(0, 0); $('h1')?.focus({ preventScroll: true }); }
  else if (k) ($(`[data-k="${CSS.escape(k)}"]:not([disabled])`) ?? $('h1'))?.focus({ preventScroll: true });
}
function surAdresse() {
  const avant = E; E = lireAdresse(); if (E.page !== 'alertes') alOuvert = false;
  const change = avant.page !== E.page || (E.page === 'magasins' && (avant.vue !== E.vue || avant.m !== E.m));
  rendre(change);
  if (!change) $('#annonce').textContent = E.page === 'accueil' ? '' : `${Object.keys(CLES).filter(k => E[k]).map(k => LISTES[k][E[k] - 1]).join(', ') || 'Tous les filtres sont retirés'}. ${E.page === 'alertes' ? alTitre(alMagasins()) : 'CA net : ' + argent(E.m >= 0 ? vf('Fiche CA net') : val('CA net'))}.`;
}

/* ---------- Gestes ---------- */
const bulle = $('#bulle');
function cacher() { bulle.hidden = true; }
function montrer(el, x, y) {
  const [t, ...l] = el.dataset.b.split('\n');
  bulle.innerHTML = `<strong>${ech(t)}</strong>` + l.map(s => { const i = s.indexOf(' : '); return i < 0 ? `<em>${ech(s)}</em>` : `<span>${ech(s.slice(0, i))}<b>${ech(s.slice(i + 3))}</b></span>`; }).join('');
  bulle.hidden = false; const { width: w, height: h } = bulle.getBoundingClientRect();
  bulle.style.left = Math.max(8, Math.min(x + 16 + w > innerWidth - 8 ? x - w - 14 : x + 16, innerWidth - w - 8)) + 'px'; bulle.style.top = Math.max(8, y + 18 + h > innerHeight - 8 ? y - h - 12 : y + 18) + 'px';
}
document.addEventListener('pointermove', e => { const el = e.target.closest?.('[data-b]'); el ? montrer(el, e.clientX, e.clientY) : cacher(); });
document.addEventListener('pointerdown', e => { const el = e.target.closest?.('[data-b]'); if (e.pointerType === 'touch') el ? montrer(el, e.clientX, e.clientY) : cacher(); });
document.addEventListener('focusin', e => { const el = e.target.closest?.('[data-b]'); if (el && el.matches(':focus-visible')) { const r = el.getBoundingClientRect(); montrer(el, r.left + r.width / 2, r.bottom - 14); } else if (!el) cacher(); });
document.addEventListener('pointerleave', cacher); addEventListener('scroll', cacher, { passive: true });
document.addEventListener('click', e => {
  const el = e.target.closest('[data-f],[data-table],[data-tri],[data-a],[data-remise]'); if (!el) return;
  const d = el.dataset;
  if (d.f) { const [k, v] = d.f.split(':'); if (k === 'm') +v < 0 ? aller({ vue: 'fiche', m: -1 }) : aller({ page: 'magasins', vue: 'fiche', m: +v }); else aller({ [k]: E[k] === +v ? 0 : +v }); }
  else if (d.table) { enTableau.has(d.table) ? enTableau.delete(d.table) : enTableau.add(d.table); rendre(); }
  else if (d.tri) { const i = +d.tri; tri = tri.col === i ? { col: i, sens: -tri.sens } : { col: i, sens: i < 2 ? 1 : -1 }; rendre(); }
  else if (d.a) { const [k, v] = d.a.split(':'); branche = k === 'c' ? { c: branche.c === +v ? 0 : +v, g: 0 } : { ...branche, g: branche.g === +v ? 0 : +v }; rendre(); }
  else { enTableau.clear(); alReinitialiser(); tri = { col: 2, sens: -1 }; branche = { c: 2, g: 0 }; const a = adresse({ vue: '', m: -1, p: 0, c: 0, g: 0 }); a === location.hash ? rendre() : location.hash = a; }
});
const fermer = retour => { const d = $('.fraicheur[open]'); if (d) { d.open = false; if (retour) $('summary', d).focus(); } };
document.addEventListener('click', e => { if (e.target.closest('[data-ferme]')) fermer(true); else if (!e.target.closest('.fraicheur')) fermer(false); });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') { cacher(); fermer(true); }
  if ((e.key === 'Enter' || e.key === ' ') && e.target.matches?.('g[role="button"]')) { e.preventDefault(); e.target.dispatchEvent(new MouseEvent('click', { bubbles: true })); }
});
document.addEventListener('change', e => { const k = e.target.dataset?.s; if (k) aller(k === 'm' ? { vue: 'fiche', m: +e.target.value } : { [k]: +e.target.value }); });
$('#passer').addEventListener('click', e => { e.preventDefault(); $('#contenu').focus(); });
addEventListener('hashchange', surAdresse);
let largeur = innerWidth, attente; addEventListener('resize', () => { if (innerWidth === largeur) return; largeur = innerWidth; cancelAnimationFrame(attente); attente = requestAnimationFrame(dessiner); });
E = lireAdresse(); rendre(false);
