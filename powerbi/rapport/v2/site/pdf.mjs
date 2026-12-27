// Imprime le rapport interactif à sept pages en un PDF navigable, avec un sommaire : une feuille par page du rapport et par magasin, reliées par des liens internes.
// Les alertes y figurent avec les seuils par défaut, d'abord les magasins en alerte, puis les 25 magasins.
// Usage : node construire.mjs, puis node pdf.mjs   (demande le module playwright-core et Microsoft Edge)
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const { chromium } = createRequire(import.meta.url)('playwright-core');
const DOSSIER = path.join(path.dirname(fileURLToPath(import.meta.url)), '../..'), SORTIE = path.join(DOSSIER, 'partage/Walmart_Streaming_Flow_V2.pdf'), LARGEUR = 1440;
const STYLE = `
  body { width: ${LARGEUR}px; background: none; }
  .feuille { width: ${LARGEUR}px; background: var(--fond); overflow: hidden; break-after: page; break-inside: avoid; }
  .feuille:last-child { break-after: auto; }
  .barre, .defile tr > :first-child, .haut thead th, .g-alertes > :last-child { position: static !important; }
  .haut { max-height: none; overflow: visible; }
  .remise, .bascule, .passer, .fraicheur, #bulle, #annonce, .champ:not(.fixe) { display: none !important; }
  .filtres a { display: grid; place-items: center; height: 36px; padding: 0 16px; border: 1px solid #C9DBF0; border-radius: 8px; background: var(--blanc); color: var(--bleu); font-weight: 600; text-decoration: none; }
  .feuille.p-accueil { position: relative; }
  .p-accueil .barre { position: absolute !important; }
  .choix h2 { margin-bottom: 4px; }
  .mode { margin: 0 0 18px 24px; color: var(--texte); font-size: 16px; }
  .sommaire { margin: 0 48px 40px; padding: 18px 24px 22px; border: 1px solid var(--bord); border-radius: 14px; background: var(--blanc); }
  .sommaire h2 { margin: 0 0 12px; font-size: 20px; }
  .sommaire ol { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px 34px; margin: 0; padding: 0; list-style: none; }
  .sommaire a { display: flex; justify-content: space-between; gap: 12px; padding: 7px 0; border-bottom: 1px solid var(--trait); color: var(--bleu); font-size: 16px; font-weight: 600; text-decoration: none; }
  .sommaire a b { color: var(--texte); font-weight: 400; }
  .tuile > div { padding: 13px 12px 14px 24px; }
  .alertes tbody th a { color: inherit; font-weight: 600; text-decoration: none; }
  .perimetre.note { margin-bottom: 20px; }`;

const nav = await chromium.launch({ channel: 'msedge' }), page = await nav.newPage({ viewport: { width: LARGEUR, height: 900 }, locale: 'fr-CA' });
await page.goto(pathToFileURL(path.join(DOSSIER, 'Walmart_Streaming_Flow_V2.html')).href);
await page.emulateMedia({ media: 'screen' }); await page.addStyleTag({ content: STYLE });
const feuilles = await page.evaluate(() => {
  const routes = ['accueil', 'ventes', 'ecarts', 'magasins', 'produits', 'produits/quantites', 'clients', 'alertes', 'alertes/tous', 'magasins/fiche', ...D.mag.map((m, i) => [m, i]).sort((a, b) => a[0][1] - b[0][1] || a[1] - b[1]).map(x => 'magasins/' + SLUGM[x[1]])];
  const NS = 'http://www.w3.org/2000/svg', feuilles = [];
  // Un PDF n'a ni filtre ni tri : les phrases qui proposent ces gestes sont retirées ou raccourcies
  const PHRASES = { 'Cliquez sur une province pour voir ses magasins.': '', 'Ouvrez un canal, puis une catégorie, pour suivre la branche.': '', 'Cliquez sur un magasin pour ouvrir sa fiche, sur un en-tête pour changer le tri.': 'Cliquez sur un magasin pour ouvrir sa fiche.', 'Dans la liste ou ci-dessous': 'Cliquez sur un nom pour ouvrir sa fiche' };
  routes.forEach((r, n) => {
    history.replaceState(null, '', '#' + r); surAdresse();
    const f = document.createElement('section'); f.className = `feuille ${document.body.className}`; f.id = r;
    f.append(...['#barre', '#contenu'].map(s => { const x = $(s).cloneNode(true); x.removeAttribute('id'); x.removeAttribute('tabindex'); return x; }));
    $$('.panneau header p, .portee p', f).forEach(p => { const t = PHRASES[p.textContent]; if (t === '') p.remove(); else if (t) p.textContent = t; });
    // Les points et les barres qui ouvrent une fiche deviennent des liens
    $$('svg [data-f^="m:"]', f).forEach(g => { const a = document.createElementNS(NS, 'a'); a.setAttribute('href', lienFiche(+g.dataset.f.slice(2)).split('?')[0]); g.replaceWith(a); a.append(g); });
    $$('[role="button"], [tabindex]', f).forEach(x => { x.removeAttribute('role'); x.removeAttribute('tabindex'); });
    // Alertes : les seuils par défaut restent écrits, les noms ouvrent la fiche, les tuiles sans feuille deviennent du texte
    $$('.reglage', f).forEach(b => { const c = b.closest('.champ'), p = document.createElement('p'); p.textContent = $('b', b).textContent; b.replaceWith(p); c.classList.add('fixe'); $('span', c).removeAttribute('id'); });
    $$('tr[data-al]', f).forEach(l => { const b = $('button', l), a = document.createElement('a'); a.href = lienFiche(+l.dataset.al).split('?')[0]; a.textContent = b.textContent; b.replaceWith(a); l.removeAttribute('data-al'); });
    $$('.tuile a', f).forEach(a => { const d = document.createElement('div'); d.append(...a.childNodes); a.replaceWith(d); });
    $$('.perimetre.note', f).forEach(p => p.append(' Les seuils sont ceux par défaut, ils se règlent dans la version web et dans Power BI.'));
    const effacer = $('.effacer', f); if (effacer) { if (E.m < 0) effacer.remove(); else { const a = document.createElement('a'); a.href = '#magasins/fiche'; a.textContent = 'Tous les magasins'; effacer.replaceWith(a); } }
    // Un titre sur deux lignes perd son espace dans le plan du PDF : l'espace insécable le garde, la balise wbr autorise la coupure
    $$('h1, h2', f).forEach(h => h.replaceChildren(...h.textContent.split(' ').flatMap((m, i, l) => i < l.length - 1 ? [m + NB, document.createElement('wbr')] : [m])));
    if (r === 'accueil') $('.choix h2', f).insertAdjacentHTML('afterend', '<p class="mode">Cliquez sur une carte, un onglet ou un nom de magasin pour changer de page.</p>');
    if (r === 'accueil') {
      $('.date-export', f).textContent = `Photographie des données. Modèle actualisé le ${instant(D.meta.modele, ['UTC'])}, dernière commande le ${instant(D.meta.derniere, [])}.`;
      const NOMS = { 'produits/quantites': 'Produits, par quantités', 'alertes/tous': 'Alertes, les 25 magasins', 'magasins/fiche': 'Fiches des 25 magasins' };
      $('.choix', f).insertAdjacentHTML('afterend', `<nav class="sommaire" aria-label="Sommaire"><h2>Sommaire</h2><ol>${routes.slice(0, routes.indexOf('magasins/fiche') + 1).map((x, i) => `<li><a href="#${x}">${NOMS[x] ?? PAGES[x][0]}<b>page ${i + 1}</b></a></li>`).join('')}</ol></nav>`);
    }
    f.innerHTML = f.innerHTML.replace(/(id|aria-labelledby)="(t-[^"]+)"/g, (_, a, v) => `${a}="${v}-${n}"`);
    feuilles.push(f);
  });
  document.body.className = ''; document.body.replaceChildren(...feuilles); document.title = 'Walmart · Performance commerciale · 7 pages avec Alertes';
  // Chaque feuille a la hauteur de son contenu
  const tailles = feuilles.map(f => Math.ceil(f.getBoundingClientRect().height)), s = document.createElement('style');
  s.textContent = '@page { margin: 0; }' + tailles.map((h, n) => `@page f${n} { size: ${innerWidth}px ${h + 1}px; margin: 0; } .feuille:nth-of-type(${n + 1}) { page: f${n}; }`).join(''); document.head.append(s);
  const ids = new Set(routes.map(r => '#' + r));
  return { nombre: routes.length, perdus: [...new Set($$('a[href^="#"], svg a').map(a => a.getAttribute('href')).filter(h => !ids.has(h)))], coupes: $$('.defile').filter(x => x.scrollWidth > x.clientWidth + 1).map(x => x.closest('.feuille').id + ', ' + $('caption', x).textContent) };
});
if (feuilles.coupes.length) throw new Error('Tableaux coupés : ' + feuilles.coupes.join(' ; ')); // un PDF ne défile pas de côté
if (feuilles.perdus.length) throw new Error('Liens sans feuille : ' + feuilles.perdus.join(', '));
fs.mkdirSync(path.dirname(SORTIE), { recursive: true });
// La largeur donnée ici sert aussi aux règles @media : sans elle, l'impression reprend la mise en page d'une tablette
await page.pdf({ path: SORTIE, width: LARGEUR + 'px', height: '900px', printBackground: true, preferCSSPageSize: true, tagged: true, outline: true }); await nav.close();
console.log(path.basename(SORTIE), feuilles.nombre + ' feuilles', Math.round(fs.statSync(SORTIE).size / 1024) + ' Ko');
