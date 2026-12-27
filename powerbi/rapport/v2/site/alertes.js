/* ---------- Page Alertes : quel magasin examiner en premier ? ---------- */
// Les règles sont celles des mesures DAX du rapport, rejouées sur les agrégats exportés.
// Ce fichier contient tout le réseau : le périmètre par responsable n'existe que dans Power BI.
const AL_DEFAUT = { critique: 30, surveillance: 20, retours: 5 }, AL_BORNES = { critique: [1, 99, 1], surveillance: [1, 98, 1], retours: [0, 100, .5] };
const AL_STATUTS = [
  { vue: 'critiques', nom: 'Critique', titre: 'Critiques', c: 'al-critique', trace: 'M12 3.5L22 20.5H2Z M12 9.5V14.5 M12 17.4V17.5' },
  { vue: 'a-surveiller', nom: 'À surveiller', titre: 'À surveiller', c: 'al-surveiller', trace: 'M2 12Q6.5 5 12 5T22 12Q17.5 19 12 19T2 12Z M15 12A3 3 0 1 1 9 12A3 3 0 1 1 15 12' },
  { vue: 'sans-alerte', nom: 'Sans alerte', titre: 'Sans alerte', c: 'al-calme', trace: 'M21.5 12A9.5 9.5 0 1 1 2.5 12A9.5 9.5 0 1 1 21.5 12 M7.8 12.4L10.8 15.3L16.3 9.2' },
  { vue: 'non-comparables', nom: 'Non comparable', titre: 'Non comparables', c: 'al-neutre', trace: 'M21.5 12A9.5 9.5 0 1 1 2.5 12A9.5 9.5 0 1 1 21.5 12 M7.5 12H16.5' },
];
const AL_VUES = ['tous', ...AL_STATUTS.map(s => s.vue)];
let seuils = { ...AL_DEFAUT }, alChoisi = -1, alDetaille = -1, alOuvert = false;

const alHorsBornes = k => !(Number.isFinite(seuils[k]) && seuils[k] >= AL_BORNES[k][0] && seuils[k] <= AL_BORNES[k][1]);
const alValides = () => !Object.keys(AL_BORNES).some(alHorsBornes) && seuils.critique > seuils.surveillance;
const alSeuil = k => alHorsBornes(k) ? '–' : nombre(seuils[k], seuils[k] % 1 ? 1 : 0) + NB + '%';
const alResume = () => `${alSeuil('critique')}, ${alSeuil('surveillance')} et ${alSeuil('retours')}`;
const alRegles = () => Object.keys(AL_DEFAUT).some(k => seuils[k] !== AL_DEFAUT[k]), alModifie = () => E.page === 'alertes' && (alRegles() || alOuvert || alChoisi >= 0);
function alReinitialiser() { seuils = { ...AL_DEFAUT }; alChoisi = -1; alOuvert = false; }

/* ---------- Règles ---------- */
// Statut de chaque magasin visible, dans l'ordre d'examen : gravité, baisse en dollars, taux de retour, nom
function alMagasins(b = bloc({ g: 0 })) {
  const dix = v => Math.round(v * 1e10) / 1e10, valides = alValides(), [c, s, r] = ['critique', 'surveillance', 'retours'].map(k => seuils[k] / 100);
  return b.st.map(([m, ca, ecart, , commandes, panier, retours], i) => {
    const avant = ecart == null ? null : Math.round((ca ?? 0) * 100 - ecart * 100) / 100, evo = avant > 0 ? dix(((ca ?? 0) - avant) / avant) : null;
    const forte = evo != null && evo < -c, suivie = evo != null && !forte && evo <= -s, trop = retours != null && dix(retours) > r;
    return { m, ca, ecart: avant > 0 ? ecart : null, avant, evo, commandes, panier, retours, forte, suivie, trop, baisse: avant > 0 ? Math.max(0, -ecart) : 0, semaines: b.sw[i], niveau: !valides ? 0 : forte ? 1 : suivie || trop ? 2 : evo != null ? 3 : 4 };
  }).sort((x, y) => x.niveau - y.niveau || y.baisse - x.baisse || (y.retours ?? 0) - (x.retours ?? 0) || D.mag[x.m][0].localeCompare(D.mag[y.m][0], 'fr'));
}
const alVisible = x => x.niveau > 0 && (E.vue === 'tous' || (E.vue ? AL_STATUTS[x.niveau - 1].vue === E.vue : x.niveau <= 2));
const alEnAlerte = x => x.niveau === 1 || x.niveau === 2;

/* ---------- Textes ---------- */
function alTitre(l) {
  const n = l.filter(alVisible).length, s = n > 1 ? 's' : '';
  if (!alValides()) return 'Statuts non calculés';
  if (!n) return { critiques: 'Aucun magasin critique', 'a-surveiller': 'Aucun magasin à surveiller', 'sans-alerte': 'Aucun magasin sans alerte', 'non-comparables': 'Aucun magasin non comparable' }[E.vue] ?? 'Aucun magasin en alerte';
  return `${n} magasin${s} ` + ({ tous: 'suivi' + s, critiques: 'critique' + s, 'a-surveiller': 'à surveiller', 'sans-alerte': 'sans alerte', 'non-comparables': 'non comparable' + s }[E.vue] ?? 'à examiner');
}
function alMotif(x) {
  const recul = part(-(x.evo ?? 0)), taux = part(x.retours);
  if ((x.forte || x.suivie) && x.trop) return `Deux motifs${NB}: CA ${MOINS}${recul} et retours à ${taux} (seuil ${alSeuil('retours')})`;
  if (x.forte) return `CA en baisse de ${recul}, au-delà du seuil critique de ${alSeuil('critique')}`;
  if (x.suivie) return `CA en baisse de ${recul}, seuil de surveillance de ${alSeuil('surveillance')} atteint`;
  if (x.trop) return `Retours à ${taux} des ventes, au-delà du seuil de ${alSeuil('retours')}`;
  return x.evo == null ? 'Pas de référence exploitable, évolution non calculée' : 'Aucun seuil dépassé';
}
// L'export garde l'écart de commandes dans une phrase : on y relit le nombre pour retrouver la période précédente
function alEffets(x) {
  const t = D.F[`${x.m}-${E.c}`].t[RANG.fiche['Fiche détail commandes']], lu = t.match(/([+\u2212])([\d\u202f\u00a0 ]+?) commande/), delta = lu ? +lu[2].replace(/\D/g, '') * (lu[1] === '+' ? 1 : -1) : t.startsWith('Autant') ? 0 : null;
  const n0 = delta == null ? null : x.commandes - delta; if (!(n0 > 0 && x.commandes > 0 && x.avant > 0)) return null;
  const panier0 = x.avant / n0, volume = (x.commandes - n0) * panier0; return { n0, panier0, volume, panier: x.ecart - volume };
}
function alConstat(x, e) {
  if (!(x.avant > 0)) return x.ca == null ? 'aucune vente, ni sur la période choisie ni sur la période comparée.' : 'aucune vente de référence sur la période comparée.';
  if (x.ca == null) return 'aucune vente sur la période choisie.';
  if (!e) return 'décomposition impossible, une des deux périodes n’a aucune commande payée.';
  const p = argent(Math.abs(e.panier)), q = argent(Math.abs(e.volume));
  if (e.panier < 0 && e.volume < 0) return `le panier moyen explique ${p} de baisse et le nombre de commandes ${q}.`;
  if (e.panier >= 0 && e.volume >= 0) return `le panier moyen apporte ${p} et le nombre de commandes ${q}.`;
  return e.panier < 0 ? `le panier moyen retire ${p}, le nombre de commandes en apporte ${q}.` : `le nombre de commandes retire ${q}, le panier moyen en apporte ${p}.`;
}
function alPiste(x, e) {
  if (x.niveau === 4) return 'la date d’ouverture du magasin et les filtres choisis.';
  if (x.niveau === 3) return '';
  if (x.trop) return x.baisse > 0 ? 'les produits retournés, puis les articles par commande et les prix vendus.' : 'les produits retournés et le motif des retours.';
  if (x.ca == null) return 'l’ouverture du magasin et la remontée de ses ventes.';
  return e && e.panier < e.volume ? 'les articles par commande, les prix vendus et les gros achats de la période précédente.' : 'la fréquentation et la fréquence d’achat des clients.';
}
function alEtat() {
  const k = Object.keys(AL_BORNES).find(alHorsBornes); if (k) return `Saisissez un nombre entre ${AL_BORNES[k][0]} et ${AL_BORNES[k][1]}. Aucun statut n’est calculé.`;
  return alValides() ? 'Simulation sur cette page seulement. Les données ne changent pas.' : `Réglage impossible : la baisse critique (${alSeuil('critique')}) doit dépasser la baisse à surveiller (${alSeuil('surveillance')}). Aucun statut n’est calculé.`;
}

/* ---------- Affichage ---------- */
const alPicto = s => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${s.trace}"/></svg>`;
const alBadge = x => { const s = AL_STATUTS[x.niveau - 1]; return `<span class="badge ${s.c}">${alPicto(s)}${s.nom}</span>`; };

function alBandeau(l) {
  const ok = alValides(), nb = k => l.filter(x => x.niveau === k).length, alertes = l.filter(alEnAlerte), recul = alertes.filter(x => x.baisse > 0), s = recul.length > 1 ? 's' : '';
  const detail = !ok ? 'Seuils à corriger' : nb(4) === l.length ? 'Comparaison indisponible' : recul.length ? `${recul.length} magasin${s} en recul parmi les alertes` : 'Aucun recul parmi les alertes';
  const regles = [`Baisse du CA >${NB}${alSeuil('critique')}`, `Recul de ${nombre(seuils.surveillance)} à ${alSeuil('critique')} ou retours >${NB}${alSeuil('retours')}`, 'Sous les seuils définis', 'Référence absente ou nulle'];
  const tuiles = AL_STATUTS.map((t, i) => i < 3 || nb(4) ? `<li class="kpi tuile ${t.c}"><a href="${adresse({ vue: E.vue === t.vue ? '' : t.vue })}" data-k="al-t${i}"${E.vue === t.vue ? ' aria-current="true"' : ''}><span>${t.titre}</span><strong>${ok ? nb(i + 1) : '–'}</strong><em>${ok ? regles[i] : 'Seuils à corriger'}</em><i>${alPicto(t)}</i></a></li>` : '').join('');
  return `<ul class="bandeau synthese${nb(4) ? ' quatre' : ''}" aria-label="Synthèse des alertes"><li class="kpi baisses"><span>Baisses de CA cumulées</span><strong>${ok ? argent(recul.reduce((t, x) => t + x.baisse, 0)) : '–'}</strong><em>${detail}</em>${icone('baisse')}</li>
    <li class="kpi"><span>Magasins en alerte</span><strong>${ok ? `${alertes.length} / ${l.length}` : '–'}</strong><div class="segments" aria-hidden="true">${l.map(x => `<i class="${AL_STATUTS[x.niveau - 1]?.c ?? ''}"></i>`).join('')}</div></li>${tuiles}</ul>`;
}

function alListe(l) {
  const vus = l.filter(alVisible), titre = alTitre(l), max = Math.max(1, ...l.map(x => Math.abs(x.ecart ?? 0))), baisses = l.filter(alEnAlerte).filter(x => x.baisse > 0).sort((a, b) => b.baisse - a.baisse), total = baisses.reduce((t, x) => t + x.baisse, 0);
  const vide = !alValides() ? 'La baisse critique doit dépasser la baisse à surveiller. Ouvrez « Seuils d’alerte » pour corriger le réglage.' : E.vue ? 'Aucun magasin dans ce statut. Choisissez « En alerte » ou « Tous ».' : 'Aucun magasin ne dépasse les seuils. Choisissez « Tous » pour voir les autres.';
  const ton = x => x.forte ? ' al-critique' : x.suivie ? ' al-surveiller' : '';
  const lignes = vus.map(x => {
    const nom = ech(D.mag[x.m][0]), choisi = x.m === alDetaille;
    return `<tr data-al="${x.m}"${choisi ? ' class="choisi"' : ''}><td>${alBadge(x)}</td><th scope="row"><button data-k="al-${x.m}" aria-pressed="${choisi}">${nom}</button><small>${ech(D.prov[D.mag[x.m][1]])}</small></th><td class="tendance">${mini(x.semaines, 104, 30)}</td><td class="n appui">${argent(x.ca)}</td><td class="n appui"><span class="ecart${ton(x)}"><b>${argent(x.ecart, 0, true)}</b><i><u style="width:${n1(100 * Math.abs(x.ecart ?? 0) / max)}%"></u></i></span></td><td class="n evolution${ton(x)}">${part(x.evo, 1, true)}${x.trop ? `<small class="repli">retours ${part(x.retours)}</small>` : ''}</td><td class="n appui${x.trop ? ' evolution al-surveiller' : ''}">${part(x.retours)}</td><td class="acces-fiche"><a href="${lienFiche(x.m)}" data-k="alf-${x.m}" aria-label="Ouvrir la fiche de ${nom}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5L16 12L9 19"/></svg></a></td></tr>`;
  }).join('');
  const corps = vus.length ? `<div class="defile alertes"><table><caption class="cache">${titre}, du plus urgent au moins urgent</caption><thead><tr><th scope="col">Statut</th><th scope="col">Magasin</th><th scope="col" class="tendance">CA par semaine</th><th scope="col" class="n appui">CA net</th><th scope="col" class="n appui">Écart</th><th scope="col" class="n">Évolution</th><th scope="col" class="n appui">Retours</th><td class="acces-fiche"></td></tr></thead><tbody>${lignes}</tbody></table></div>` : `<p class="rien">${insecables(vide)}</p>`;
  // La phrase n'apporte rien sous trois baisses : deux magasins feraient presque tout le total
  const poids = baisses.length > 2 ? `<p class="poids">${baisses.slice(0, 2).map(x => ech(D.mag[x.m][0])).join(' et ')} représentent ${part((baisses[0].baisse + baisses[1].baisse) / total)} du recul cumulé des magasins en alerte.</p>` : '';
  return panneau({ id: 'alertes', titre, outils: onglets('Magasins affichés', [['En alerte', adresse({ vue: '' }), !E.vue], ['Tous', adresse({ vue: 'tous' }), E.vue === 'tous']]), corps: corps + poids });
}
const insecables = s => s.replace(/« /g, '«' + NB).replace(/ (?=[»?:])/g, NB);

function alDetail(l) {
  const vus = l.filter(alVisible), i = vus.findIndex(x => x.m === alDetaille), x = vus[i];
  if (!x) return panneau({ id: 'detail', c: 'detail', titre: alValides() ? 'Aucun magasin à détailler' : 'Seuils à corriger', corps: '' });
  const e = alEffets(x), retournes = D.F[`${x.m}-${E.c}`].t[RANG.fiche['Fiche détail retours']].split(' (')[0], piste = alPiste(x, e), ton = x.forte ? ' al-critique' : x.suivie ? ' al-surveiller' : '';
  const fait = (t, v, d, c = '') => `<div><dt>${t}</dt><dd class="${c}">${v}</dd><dd>${d}</dd></div>`;
  return panneau({ id: 'detail', c: 'detail', titre: D.mag[x.m][0], sous: `${D.prov[D.mag[x.m][1]]}, ${x.niveau <= 2 ? 'priorité' : 'rang'} ${i + 1} sur ${vus.length}`, outils: alBadge(x),
    corps: `<p class="motif ${AL_STATUTS[x.niveau - 1].c}">${alMotif(x)}</p>
      <dl class="faits deux">${fait('CA net', argent(x.ca), x.avant > 0 ? `contre ${argent(x.avant)}` : 'Aucune référence')}${fait('Écart de CA', argent(x.ecart, 0, true), x.evo == null ? 'Référence absente ou nulle' : fleche(x.evo), 'evolution' + ton)}</dl>
      ${legende([['trait', 'CA net par semaine'], ['trait avant', 'Période précédente']])}<div class="graphique" data-g="semalerte"></div>
      <dl class="faits">${fait('Commandes', nombre(x.commandes), e ? fleche(x.commandes / e.n0 - 1) : 'Sans référence')}${fait('Panier moyen', argent(x.panier, 2), e ? fleche(x.ca / x.commandes / e.panier0 - 1) : 'Sans référence')}${fait('Taux de retour', part(x.retours), retournes, x.trop ? 'evolution al-surveiller' : '')}</dl>
      <p><b>Observé${NB}:</b> ${alConstat(x, e)}</p><p class="piste">${piste ? `<b>À vérifier${NB}:</b> ${piste}` : 'Rien à vérifier en priorité avec ces seuils.'}</p>
      <a class="principal" href="${lienFiche(x.m)}" data-k="al-fiche">Ouvrir la fiche magasin</a>` });
}

function alReglage() {
  const champ = (k, titre) => `<label>${titre}<input type="number" inputmode="decimal" data-k="seuil-${k}" data-seuil="${k}" min="${AL_BORNES[k][0]}" max="${AL_BORNES[k][1]}" step="${AL_BORNES[k][2]}" value="${Number.isFinite(seuils[k]) ? seuils[k] : ''}" aria-describedby="al-etat"></label>`;
  return panneau({ id: 'seuils', c: 'seuils', titre: 'Régler les seuils', outils: '<button class="bascule" data-k="al-fermer" data-reglage="fermer">Fermer</button>',
    corps: `${champ('critique', `Critique${NB}: baisse du CA net supérieure à (%)`)}${champ('surveillance', `À surveiller${NB}: baisse du CA net d’au moins (%)`)}${champ('retours', `À surveiller${NB}: taux de retour en valeur supérieur à (%)`)}
      <p id="al-etat" class="${alValides() ? '' : 'refus'}">${alEtat()}</p><button class="secondaire" data-k="al-retablir" data-reglage="retablir">Rétablir 30${NB}%, 20${NB}% et 5${NB}%</button>` });
}

function vueAlertes() {
  const l = alMagasins(), vus = l.filter(alVisible); alDetaille = (vus.find(x => x.m === alChoisi) ?? vus[0])?.m ?? -1;
  const reglage = `<div class="champ"><span id="al-nom">Seuils d’alerte</span><button class="reglage" data-k="al-reglage" data-reglage="basculer" aria-expanded="${alOuvert}" aria-labelledby="al-nom al-resume">${icone('reglages')}<b id="al-resume">${alResume()}</b></button></div>`;
  return entete(PAGES.alertes[1], val('Portée comparaison', bloc({ g: 0 })), periode() + liste('p', 'Province') + liste('c', 'Canal') + reglage)
    + (E.g ? '<p class="note">Les alertes portent sur toutes les catégories du magasin : le filtre Catégorie s’applique aux autres pages.</p>' : '')
    + `<div id="al-bandeau">${alBandeau(l)}</div><div class="grille g-alertes"><div id="al-liste" class="relais">${alListe(l)}</div>${alOuvert ? alReglage() : alDetail(l)}</div>
    <p class="note perimetre">Cette version montre tout le réseau, sans contrôle d’accès. Le périmètre par responsable s’applique seulement dans Power BI.</p>`;
}
// Pendant la saisie d'un seuil, seuls les résultats changent : le champ garde son curseur
function alRafraichir() {
  const l = alMagasins(); alDetaille = (l.filter(alVisible).find(x => x.m === alChoisi) ?? l.find(alVisible))?.m ?? -1;
  $('#barre').innerHTML = barre(); $('#al-bandeau').innerHTML = alBandeau(l); $('#al-liste').innerHTML = alListe(l); $('#al-resume').textContent = alResume();
  const etat = $('#al-etat'); etat.textContent = alEtat(); etat.className = alValides() ? '' : 'refus'; $$('[data-seuil]').forEach(x => x.setAttribute('aria-invalid', alHorsBornes(x.dataset.seuil)));
  $('#annonce').textContent = alValides() ? `${alTitre(l)} avec ces seuils.` : etat.textContent;
}

/* ---------- Gestes ---------- */
function alPanneau(ouvert) { alOuvert = ouvert; rendre(); $(ouvert ? '[data-seuil]' : '[data-k="al-reglage"]').focus(); }
document.addEventListener('click', e => {
  const b = e.target.closest('[data-reglage]'); if (b) {
    if (b.dataset.reglage !== 'retablir') return alPanneau(b.dataset.reglage === 'basculer' && !alOuvert);
    seuils = { ...AL_DEFAUT }; $$('[data-seuil]').forEach(x => { x.value = seuils[x.dataset.seuil]; }); return alRafraichir();
  }
  const r = e.target.closest('tr[data-al]'); if (!r || e.target.closest('a')) return;
  alChoisi = +r.dataset.al; if (alOuvert) alOuvert = false; rendre(); $(`[data-k="al-${alChoisi}"]`).focus({ preventScroll: true });
  // Sur un écran étroit, le détail est sous la liste : on y amène la lecture
  const d = $('.detail'), { top, bottom } = d.getBoundingClientRect(); if (top > innerHeight - 160 || bottom < 120) d.scrollIntoView({ block: 'start' });
  $('#annonce').textContent = `Détail : ${$('h2', d).textContent}. ${$('.motif', d).textContent}.`;
});
document.addEventListener('input', e => { const k = e.target.dataset?.seuil; if (!k) return; seuils[k] = e.target.value.trim() === '' ? NaN : +e.target.value; alRafraichir(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && alOuvert && E.page === 'alertes' && !e.target.closest?.('#avis')) alPanneau(false); });
