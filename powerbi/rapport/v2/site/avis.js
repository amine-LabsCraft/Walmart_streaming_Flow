
/* ---------- Recueil d'avis : ajouté seulement à la version équipe ---------- */
// Rien ne part tout seul. Les réponses restent dans ce navigateur jusqu'à ce que la personne copie ou envoie son message.
const QUESTIONS = {
  accueil: ['Accueil', 'Savez-vous où cliquer pour trouver une réponse ?'],
  ventes: ['Ventes', 'Voyez-vous ce qui fait bouger le CA net ?'],
  ecarts: ['Écarts', 'Comprenez-vous d’où vient la variation ?'],
  magasins: ['Magasins', 'Repérez-vous les magasins à suivre ?'],
  fiche: ['Fiche magasin', 'La fiche suffit-elle pour décrire un magasin ?'],
  produits: ['Produits', 'Voyez-vous quels produits et quelles marques comptent ?'],
  clients: ['Clients et horaires', 'Savez-vous quand et comment les clients achètent ?'],
  alertes: ['Alertes', 'Voyez-vous quel magasin examiner en premier ?'],
};
const REPONSES = ['Oui', 'En partie', 'Non'], STOCK = 'walmart-streaming-flow-sept-pages-avis', OBJET = 'Avis sur le rapport Walmart Streaming Flow, version à sept pages';
const VIERGE = () => ({ nom: '', ensemble: '', rep: {}, rem: [], note: null }); // note : la remarque en cours de saisie
let A = VIERGE(), garde = true, etape = 'repondre', origine = null, viser = null, defaire = null;
const garder = () => { try { localStorage.setItem(STOCK, JSON.stringify(A)); garde = true; } catch { garde = false; } };
try { A = { ...A, ...JSON.parse(localStorage.getItem(STOCK) ?? '{}') }; } catch { /* stockage refusé ou illisible : on repart de zéro */ }
garder();

const cleAvis = () => E.page === 'magasins' && E.vue === 'fiche' ? 'fiche' : E.page, lienAvis = k => k === 'fiche' ? '#magasins/fiche' : '#' + k;
const recouvre = () => matchMedia('(max-width: 1240px)').matches, telephone = () => matchMedia('(max-width: 760px)').matches;
const insecable = s => s.replace(/ (?=[?:»])/g, NB).replace(/« /g, '«' + NB), nombreAvis = () => Object.keys(A.rep).length + A.rem.length;
function contexte() { // ce que la personne avait sous les yeux en écrivant
  if (E.vue === 'fiche') return [D.mag[E.m]?.[0], D.canaux[E.c - 1]].filter(Boolean).join(', ');
  const l = Object.keys(CLES).map(k => LISTES[k][E[k] - 1]).filter(Boolean); return [l.length && 'filtres : ' + l.join(', '), E.vue === 'quantites' && 'classement par quantités', E.page === 'alertes' && `seuils : ${alResume()}`].filter(Boolean).join(', ');
}
const cibles = () => E.page === 'accueil' ? ['Toute la page', 'L’illustration', 'Les six destinations'] : ['Toute la page', ...($('#contenu .bandeau') ? ['Les indicateurs'] : []), ...$$('#contenu .panneau h2').map(h => h.textContent), 'Les filtres et la navigation'];

const BULLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5H20V16.5H11.5L7 20.5V16.5H4Z"/></svg>', CROIX = '<button type="button" class="avis-croix" data-avis="fermer" aria-label="Fermer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6L18 18M18 6L6 18"/></svg></button>';
const ouvrir = document.createElement('button'), tiroir = document.createElement('aside');
ouvrir.type = 'button'; ouvrir.className = 'avis-ouvrir'; ouvrir.dataset.avis = 'ouvrir'; ouvrir.setAttribute('aria-controls', 'avis');
tiroir.id = 'avis'; tiroir.className = 'avis'; tiroir.hidden = true; tiroir.setAttribute('aria-labelledby', 'avis-titre');
$('#contenu').after(ouvrir, tiroir);

/* ---------- Message : lisible tel quel dans une messagerie ---------- */
function messageAvis() {
  const j = new Date(), l = [OBJET, `De : ${A.nom.trim() || 'sans nom'}, le ${j.getDate() === 1 ? '1er' : j.getDate()} ${MOIS[j.getMonth()]} ${j.getFullYear()}`];
  for (const [k, [nom, question]] of Object.entries(QUESTIONS)) {
    const rem = A.rem.filter(r => r.k === k); if (A.rep[k] == null && !rem.length) continue;
    l.push('', nom.toUpperCase()); if (A.rep[k] != null) l.push(`${question} ${REPONSES[A.rep[k]]}.`);
    l.push(...rem.map(r => `- ${r.cible} : ${r.texte.replace(/\s*\n\s*/g, ' ')}${r.ctx ? ` (${r.ctx})` : ''}`));
  }
  if (A.ensemble.trim()) l.push('', 'EN GÉNÉRAL', A.ensemble.trim());
  return l.join('\n');
}

/* ---------- Tiroir ---------- */
const listeAvis = () => nombreAvis() ? `<section class="avis-liste"><h3>Vos réponses</h3><ul>${Object.entries(QUESTIONS).filter(([k]) => A.rep[k] != null || A.rem.some(r => r.k === k)).map(([k, [nom]]) => `<li><p><a href="${lienAvis(k)}">${nom}</a>${A.rep[k] == null ? '' : `<b>${REPONSES[A.rep[k]]}</b>`}</p>${A.rem.map((r, i) => r.k === k ? `<div><strong>${ech(r.cible)}</strong><span>${ech(r.texte)}</span>${r.ctx ? `<em>${ech(r.ctx)}</em>` : ''}<button type="button" data-avis="modifier" data-i="${i}" aria-label="Modifier la remarque sur ${ech(r.cible)}">Modifier</button><button type="button" data-avis="supprimer" data-i="${i}" aria-label="Supprimer la remarque sur ${ech(r.cible)}">Supprimer</button></div>` : '').join('')}</li>`).join('')}</ul></section>` : '';
function vueRepondre() {
  const k = cleAvis(), [nom, question] = QUESTIONS[k], reste = Object.keys(QUESTIONS).filter(x => A.rep[x] == null && x !== k), l = cibles(), note = A.note?.k === k ? A.note : null;
  return `<header><h2 id="avis-titre" tabindex="-1">Votre avis</h2>${CROIX}</header><div class="avis-corps">
    <fieldset><legend><b>${nom}</b>${insecable(question)}</legend><div class="avis-choix">${REPONSES.map((r, i) => `<label><input type="radio" name="avis-rep" id="avis-r${i}" value="${i}"${A.rep[k] === i ? ' checked' : ''}><span>${r}</span></label>`).join('')}</div></fieldset>
    <form><label for="avis-cible">Une remarque sur</label><select id="avis-cible">${(note && !l.includes(note.cible) ? [note.cible, ...l] : l).map(c => `<option${note?.cible === c ? ' selected' : ''}>${ech(c)}</option>`).join('')}</select>
    <textarea id="avis-texte" rows="4" maxlength="1500" aria-label="Votre remarque">${ech(note?.texte)}</textarea><button class="avis-second">Ajouter la remarque</button></form>${listeAvis()}</div>
    <footer><p class="avis-etat"></p>${reste.length ? `<p class="avis-reste">${reste.length < 7 ? 'Il reste' : 'À parcourir'}${NB}: ${reste.map(x => `<a href="${lienAvis(x)}">${QUESTIONS[x][0]}</a>`).join(', ')}</p>` : ''}<button type="button" class="avis-principal" data-avis="envoyer">Envoyer mes réponses</button></footer>`;
}
function vueEnvoyer() {
  const tactile = navigator.share && matchMedia('(pointer: coarse)').matches, bouton = (a, t, c) => `<button type="button" class="${c}" data-avis="${a}">${t}</button>`;
  return `<header><button type="button" class="avis-retour" data-avis="retour" aria-label="Revenir aux réponses"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5L8 12L15 19"/></svg></button><h2 id="avis-titre" tabindex="-1">Envoyer vos réponses</h2>${CROIX}</header><div class="avis-corps avis-envoi">
    <p>Rien ne part tout seul. Envoyez ce message à la personne qui vous a transmis le rapport.</p>
    <label>Votre prénom<input id="avis-nom" autocomplete="given-name" maxlength="60" value="${ech(A.nom)}"></label>
    <label>Un mot sur l’ensemble du rapport, si vous le souhaitez<textarea id="avis-ensemble" rows="3" maxlength="1500">${ech(A.ensemble)}</textarea></label>
    <label>Message à envoyer<textarea id="avis-message" rows="11" readonly>${ech(messageAvis())}</textarea></label></div>
    <footer><p class="avis-etat"></p>${tactile ? bouton('partager', 'Partager le message', 'avis-principal') : bouton('copier', 'Copier le message', 'avis-principal')}<div class="avis-autres">${tactile ? bouton('copier', 'Copier', 'avis-second') : ''}${bouton('courriel', 'E-mail', 'avis-second')}${bouton('fichier', 'Enregistrer', 'avis-second')}</div>${bouton('effacer', 'Effacer mes réponses', 'avis-lien')}</footer>`;
}
function peindre(cible) {
  const n = nombreAvis(), y = tiroir.dataset.etape === etape ? $('.avis-corps', tiroir)?.scrollTop : 0, actif = tiroir.contains(document.activeElement) && document.activeElement.id;
  ouvrir.innerHTML = `${BULLE}<span>${n ? `Mon avis (${n})` : 'Donner mon avis'}</span>`; ouvrir.setAttribute('aria-expanded', !tiroir.hidden);
  if (tiroir.hidden) return;
  tiroir.innerHTML = etape === 'envoyer' ? vueEnvoyer() : vueRepondre(); tiroir.dataset.etape = etape; $('.avis-corps', tiroir).scrollTop = y;
  const but = cible ?? (actif && '#' + actif); if (but) $(but, tiroir)?.focus({ preventScroll: but === '#avis-titre' });
}
function dire(texte, retour) {
  defaire = retour ?? null; const p = $('.avis-etat', tiroir); if (!p) return;
  p.textContent = $('#annonce').textContent = texte; if (retour) p.insertAdjacentHTML('beforeend', ' <button type="button" data-avis="annuler">Annuler</button>');
}
function basculer(ouvert, cible = '#avis-titre') {
  if (tiroir.hidden === !ouvert) return peindre(cible);
  tiroir.hidden = !ouvert; document.documentElement.classList.toggle('avis-ouvert', ouvert); etape = 'repondre'; cacher(); dessiner(); // la page se resserre à côté du tiroir : les graphiques suivent
  peindre(ouvert ? cible : null); if (!ouvert) (origine?.isConnected ? origine : ouvrir).focus({ preventScroll: true });
}

/* ---------- Remarques ---------- */
function noter() { const texte = $('#avis-texte', tiroir)?.value ?? ''; A.note = texte.trim() ? { k: cleAvis(), cible: $('#avis-cible', tiroir).value, ctx: contexte(), h: location.hash || '#accueil', texte } : null; garder(); }
function ranger() { // la remarque en cours rejoint la liste, même sans clic sur « Ajouter » : rien n'est perdu en changeant de page
  const n = A.note; if (!n) return ''; A.rem.push({ ...n, texte: n.texte.trim() }); A.note = null; garder(); return QUESTIONS[n.k][0];
}
function remarquer() {
  const faits = new Set(A.rem.filter(r => r.k === cleAvis()).map(r => r.cible));
  $$('#contenu .commenter').forEach(b => { const t = $('h2', b.parentElement).textContent, fait = faits.has(t); b.classList.toggle('fait', fait); b.setAttribute('aria-label', `Commenter : ${t}${fait ? ', déjà commenté' : ''}`); });
}

/* ---------- Envoi ---------- */
async function copier(t) {
  try { await navigator.clipboard.writeText(t); return true; } catch { /* droit refusé ou ancien navigateur : autre méthode */ }
  const z = $('#avis-message', tiroir); z.focus(); z.select(); try { return document.execCommand('copy'); } catch { return false; }
}
const GESTES = {
  ouvrir(b) { origine = b; basculer(true); },
  fermer() { basculer(false); },
  commenter(b) {
    const t = $('h2', b.parentElement).textContent, autre = A.note && (A.note.k !== cleAvis() || A.note.cible !== t) ? ranger() : ''; origine = b; etape = 'repondre';
    basculer(true, '#avis-texte'); $('#avis-cible', tiroir).value = t; if (autre) { remarquer(); dire('Votre remarque précédente est ajoutée.'); }
  },
  modifier(b) { ranger(); const [r] = A.rem.splice(+b.dataset.i, 1); A.note = r; garder(); if ((location.hash || '#accueil') !== r.h) { viser = '#avis-texte'; location.hash = r.h; } else { remarquer(); peindre('#avis-texte'); } },
  supprimer(b) { const i = +b.dataset.i, [r] = A.rem.splice(i, 1); garder(); remarquer(); peindre('#avis-titre'); dire('Remarque supprimée.', () => A.rem.splice(i, 0, r)); },
  effacer() { const avant = A; A = VIERGE(); garder(); etape = 'repondre'; remarquer(); peindre('#avis-titre'); dire('Vos réponses sont effacées.', () => { A = avant; }); },
  annuler() { defaire?.(); garder(); remarquer(); peindre('#avis-titre'); },
  envoyer() { ranger(); if (!nombreAvis()) return dire('Répondez à la question ou ajoutez une remarque avant d’envoyer.'); etape = 'envoyer'; remarquer(); peindre('#avis-titre'); },
  retour() { etape = 'repondre'; peindre('#avis-titre'); },
  async copier() { dire(await copier(messageAvis()) ? 'Message copié. Collez-le dans votre messagerie ou dans un e-mail.' : 'La copie est bloquée ici. Le message est sélectionné : copiez-le avec Ctrl+C.'); },
  async partager() { try { await navigator.share({ title: OBJET, text: messageAvis() }); dire('Message transmis à l’application choisie.'); } catch (e) { if (e.name !== 'AbortError') GESTES.copier(); } },
  async courriel() { // au-delà de 1 900 caractères, certaines messageries coupent le texte
    const t = messageAvis(), url = c => `mailto:?subject=${encodeURIComponent(OBJET)}&body=${encodeURIComponent(c.replace(/\n/g, '\r\n'))}`, long = url(t).length > 1900 && await copier(t);
    location.href = url(long ? 'Collez ici le message copié.' : t); dire(long ? 'Message copié. Collez-le dans l’e-mail qui s’ouvre.' : 'Votre messagerie devrait s’ouvrir. Sinon, copiez le message.');
  },
  fichier() {
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + messageAvis().replace(/\n/g, '\r\n')], { type: 'text/plain;charset=utf-8' }));
    a.download = `avis-${slug(A.nom) || 'rapport'}.txt`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1e4); dire('Fichier créé dans vos téléchargements. Joignez-le à votre message.');
  },
};
document.addEventListener('click', e => {
  const b = e.target.closest('[data-avis]'); if (b) return void GESTES[b.dataset.avis](b);
  // Là où le tiroir recouvre la page, un lien ou un appui à côté le referme pour laisser voir le rapport
  if (!tiroir.hidden && (e.target.closest('#avis') ? e.target.closest('a') && recouvre() : telephone())) basculer(false);
});
tiroir.addEventListener('submit', e => { e.preventDefault(); noter(); if (ranger()) { remarquer(); peindre('#avis-texte'); dire('Remarque ajoutée.'); } else { dire('Écrivez votre remarque avant de l’ajouter.'); $('#avis-texte', tiroir).focus(); } });
tiroir.addEventListener('change', e => { if (e.target.name === 'avis-rep') { A.rep[cleAvis()] = +e.target.value; garder(); peindre(`#avis-r${e.target.value}`); } else if (e.target.id === 'avis-cible') noter(); });
tiroir.addEventListener('input', e => {
  if (e.target.id === 'avis-texte') return noter();
  if (e.target.id === 'avis-nom') A.nom = e.target.value; else if (e.target.id === 'avis-ensemble') A.ensemble = e.target.value; else return;
  garder(); $('#avis-message', tiroir).value = messageAvis();
});
tiroir.addEventListener('keydown', e => { if (e.key === 'Escape') basculer(false); });

/* ---------- Branchement : app.js est le même dans les deux versions, trois fonctions sont enveloppées ici ---------- */
const sansAvis = { panneau, rendre, accueil: VUES.accueil };
panneau = x => sansAvis.panneau(x).replace('</header>', `<button type="button" class="commenter" data-avis="commenter" title="Commenter">${BULLE}</button></header>`);
VUES.accueil = () => sansAvis.accueil().replace('</h2>', `</h2><p class="avis-invite">${insecable('Sur chaque page, le bouton « Donner mon avis » vous pose une question et recueille vos remarques.')}</p>`);
rendre = nouvellePage => {
  sansAvis.rendre(nouvellePage); const ailleurs = A.note && A.note.k !== cleAvis() ? ranger() : ''; remarquer(); peindre(viser); viser = null;
  if (ailleurs) dire(`Votre remarque est ajoutée à la page ${ailleurs}.`); else if (!garde) dire('Ce navigateur ne garde pas vos réponses : envoyez-les avant de fermer la page.');
};
rendre(false);
