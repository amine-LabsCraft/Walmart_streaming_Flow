// Supercentre en coupe, dessiné en projection isométrique. Aucune donnée n'y figure.
// Repère : x vers la droite et le bas, y vers la gauche et le bas, z vers le haut.
const C30 = Math.cos(Math.PI / 6), S30 = 0.5;

export function creerScene({ ox, oy, u }) {
  const P = (x, y, z = 0) => [ox + (x - y) * C30 * u, oy + (x + y) * S30 * u - z * u];
  const n = v => Math.round(v * 10) / 10;
  const pts = l => l.map(p => P(...p).map(n).join(',')).join(' ');
  const poly = (l, fill, o = '') => `<polygon points="${pts(l)}" fill="${fill}" ${o}/>`;
  const ligne = (l, stroke, w = 1, o = '') => `<polyline points="${pts(l)}" fill="none" stroke="${stroke}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${o}/>`;

  // Boîte alignée sur les axes : dessus, face gauche (y max), face droite (x max)
  const boite = (x, y, z, a, b, h, [t, g, d], o = '') =>
    poly([[x, y, z + h], [x + a, y, z + h], [x + a, y + b, z + h], [x, y + b, z + h]], t, o) +
    poly([[x, y + b, z], [x + a, y + b, z], [x + a, y + b, z + h], [x, y + b, z + h]], g, o) +
    poly([[x + a, y, z], [x + a, y + b, z], [x + a, y + b, z + h], [x + a, y, z + h]], d, o);
  const plan = {
    // Rectangles posés sur les trois familles de faces
    gauche: (x, y, z, a, h, f, o) => poly([[x, y, z], [x + a, y, z], [x + a, y, z + h], [x, y, z + h]], f, o),
    droite: (x, y, z, b, h, f, o) => poly([[x, y, z], [x, y + b, z], [x, y + b, z + h], [x, y, z + h]], f, o),
    sol: (x, y, z, a, b, f, o) => poly([[x, y, z], [x + a, y, z], [x + a, y + b, z], [x, y + b, z]], f, o)
  };
  // Texte peint sur une face : « gauche » descend vers la droite, « droite » monte vers la droite
  const texte = (t, x, y, z, taille, face, fill, o = '') => {
    const [X, Y] = P(x, y, z), s = face === 'gauche' ? S30 : -S30;
    return `<text transform="matrix(${C30.toFixed(4)} ${s} 0 1 ${n(X)} ${n(Y)})" font-family="Segoe UI" font-weight="700" font-size="${taille}" fill="${fill}" ${o}>${t}</text>`;
  };
  return { P, n, poly, ligne, boite, plan, texte, u };
}

const T = {
  sol: '#EAF3FE', joint: '#D3E4F9', murG: '#CFE2FA', murD: '#E3EFFD', tranche: '#FFFFFF',
  marine: ['#0B3B86', '#002B68', '#00224F'], bleu: ['#4C93EA', '#0B62D6', '#0049AF'], ciel: ['#BFDCFB', '#8FC0F5', '#6FAEE8'],
  jaune: ['#FFD766', '#FFC220', '#E5A800'], blanc: ['#FFFFFF', '#E4EEFB', '#C6DAF4'], acier: ['#F5F9FF', '#D5E4F7', '#B4CDEE']
};
// Suite déterministe : le dessin est identique à chaque génération
const hasard = graine => () => (graine = (graine * 16807) % 2147483647) / 2147483647;

export function supercentre({ ox, oy, u }) {
  const S = creerScene({ ox, oy, u }), { P, n, poly, ligne, boite, plan, texte } = S;
  const h = hasard(20261011), choix = l => l[Math.floor(h() * l.length)];
  const L = 19, D = 13.4, H = 4.4; // longueur, profondeur, hauteur des murs
  let s = '';

  // Terrain : trottoir, stationnement et quai
  s += boite(-2.6, -2.2, -0.55, L + 7.4, D + 6.4, 0.55, ['#0047AE', '#003C93', '#00327B']);
  s += plan.sol(-0.7, -0.7, 0, L + 1.7, D + 1.9, '#2C78DE');
  s += plan.sol(-0.7, D + 1.05, 0, L + 1.7, 0.15, '#6FAEE8');
  s += plan.sol(L + 0.85, -0.7, 0, 0.15, D + 1.9, '#6FAEE8');
  for (let i = 0; i <= 5; i++) s += plan.sol(-0.4 + i * 1.75, D + 1.75, 0, 0.09, 2.35, '#8FC0F5');
  for (let i = 0; i < 6; i++) s += plan.sol(11.15 + i * 0.72, D + 1.35, 0, 0.38, 3.05, '#CFE2FA', 'opacity=".9"');

  // Dalle et quadrillage du sol
  s += plan.sol(0, 0, 0, L, D, T.sol);
  for (let x = 1; x < L; x++) s += ligne([[x, 0], [x, D]], T.joint, 0.8);
  for (let y = 1; y < D; y++) s += ligne([[0, y], [L, y]], T.joint, 0.8);

  // Murs du fond, bandeau marine et filet jaune
  s += poly([[0, 0, 0], [0, D, 0], [0, D, H], [0, 0, H]], T.murG);
  s += poly([[0, 0, 0], [L, 0, 0], [L, 0, H], [0, 0, H]], T.murD);
  s += poly([[0, 0, 3.1], [0, D, 3.1], [0, D, H], [0, 0, H]], '#0A418F');
  s += poly([[0, 0, 3.1], [L, 0, 3.1], [L, 0, H], [0, 0, H]], '#002B68');
  s += poly([[0, 0, 2.95], [0, D, 2.95], [0, D, 3.1], [0, 0, 3.1]], '#E5A800');
  s += poly([[0, 0, 2.95], [L, 0, 2.95], [L, 0, 3.1], [0, 0, 3.1]], '#FFC220');
  s += boite(-0.28, -0.28, H - 0.02, L + 0.28, 0.28, 0.1, T.blanc) + boite(-0.28, 0, H - 0.02, 0.28, D, 0.1, T.blanc);
  s += poly([[L, -0.28, 0], [L, 0, 0], [L, 0, H], [L, -0.28, H]], '#C6DAF4') + poly([[-0.28, D, 0], [0, D, 0], [0, D, H], [-0.28, D, H]], '#E4EEFB');
  s += texte('Walmart', 1.7, 0, 3.42, u * 0.98, 'gauche', '#FFFFFF', 'letter-spacing="-.2"');

  // Horloge murale : la dernière page analyse les heures d'achat
  {
    const c = (r, f, o = '') => { const l = []; for (let i = 0; i < 40; i++) { const a = i * Math.PI / 20; l.push([15.6 + r * Math.cos(a), 0, 3.75 + r * Math.sin(a)]); } return poly(l, f, o); };
    s += c(0.56, '#FFC220') + c(0.45, '#FFFFFF') + ligne([[15.6, 0, 4.06], [15.6, 0, 3.75], [15.84, 0, 3.66]], '#002B68', 1.8);
  }

  // Armoires réfrigérées le long du mur gauche
  s += boite(0.02, 0.9, 0, 0.95, D - 1.7, 2.35, T.acier);
  for (let i = 0; i < 9; i++) {
    const y = 1.1 + i * 1.25;
    s += plan.droite(0.97, y, 0.25, 1.1, 1.92, '#1C6FD8');
    for (let e = 0; e < 4; e++) {
      const z = 0.3 + e * 0.47;
      for (let k = 0; k < 6; k++) s += plan.droite(0.97, y + 0.06 + k * 0.165, z, 0.15, 0.2 + h() * 0.13, choix(['#FFFFFF', '#8FC0F5', '#FFC220', '#CFE2FA', '#FFFFFF', '#CFE2FA']));
      s += plan.droite(0.97, y + 0.03, z - 0.045, 1.04, 0.045, '#E4EEFB');
    }
    s += poly([[0.97, y + 0.55, 0.25], [0.97, y + 1.1, 0.25], [0.97, y + 0.62, 2.17], [0.97, y + 0.2, 2.17]], '#FFFFFF', 'opacity=".14"');
    s += ligne([[0.99, y + 0.98, 0.95], [0.99, y + 0.98, 1.45]], '#002B68', 1.5);
  }
  // Rayonnage du mur droit
  s += boite(1.6, 0.02, 0, L - 2.4, 0.8, 0.22, T.acier);
  for (let e = 0; e < 3; e++) {
    s += boite(1.6, 0.02, 0.22 + e * 0.78, L - 2.4, 0.8, 0.07, T.blanc);
    for (let x = 1.75; x < L - 1.2;) {
      const w = 0.3 + h() * 0.34, c = choix([T.bleu, T.ciel, T.jaune, T.blanc, T.marine, T.bleu, T.ciel]);
      if (x + w > L - 0.95) break;
      s += boite(x, 0.2, 0.29 + e * 0.78, w - 0.06, 0.55, 0.34 + h() * 0.26, c); x += w;
    }
  }

  // Objets du magasin, dessinés du fond vers l'avant
  const objets = [], poser = (cle, dessin) => objets.push([cle, dessin]);
  const gondole = (x, y, a) => {
    let g = plan.sol(x - 0.08, y - 0.06, 0, a + 0.3, 1.34, '#C2D8F3', 'opacity=".75"');
    g += boite(x, y, 0, a, 1.0, 0.18, T.acier);
    g += boite(x, y + 0.42, 0.18, a, 0.16, 1.62, T.blanc);
    for (let e = 0; e < 2; e++) {
      g += boite(x, y + 0.56, 0.18 + e * 0.8, a, 0.42, 0.06, T.blanc);
      for (let k = x + 0.08; k < x + a - 0.2;) {
        const w = 0.27 + h() * 0.3, c = choix([T.bleu, T.ciel, T.jaune, T.blanc, T.marine, T.bleu, T.ciel, T.blanc]);
        if (k + w > x + a - 0.02) break;
        g += boite(k, y + 0.6, 0.24 + e * 0.8, w - 0.05, 0.34, 0.36 + h() * 0.26, c); k += w;
      }
    }
    g += boite(x + a, y, 0, 0.1, 1.0, 1.86, ['#4C93EA', '#0B62D6', '#0054C8']);
    g += plan.droite(x + a + 0.1, y + 0.2, 1.2, 0.6, 0.42, '#FFFFFF');
    return g;
  };
  [2.35, 4.85, 7.35, 9.85].forEach((y, i) => poser(y * 10, gondole(2.5, y, i === 3 ? 6.4 : 7.2)));

  // Îlots de fruits et légumes
  const ilot = (x, y, c) => {
    let g = plan.sol(x - 0.05, y, 0, 2.0, 1.75, '#C2D8F3', 'opacity=".75"') + boite(x, y, 0, 1.8, 1.5, 0.55, ['#D5E4F7', '#0B62D6', '#0049AF']) + boite(x, y, 0.55, 1.8, 1.5, 0.12, T.blanc);
    for (let j = 0; j < 5; j++) for (let i = 0; i < 6; i++) {
      const [X, Y] = P(x + 0.2 + i * 0.28, y + 0.2 + j * 0.28, 0.72 + (j % 2 ? 0.06 : 0.02));
      g += `<ellipse cx="${n(X)}" cy="${n(Y)}" rx="${n(u * 0.15)}" ry="${n(u * 0.135)}" fill="${c[(i + j) % c.length]}"/>`;
    }
    return g;
  };
  poser(23, ilot(11.3, 2.3, ['#FFC220', '#FFD766']));
  poser(23.4, ilot(14.6, 2.3, ['#0054C8', '#4C93EA']));
  poser(50, ilot(11.3, 5.0, ['#4C93EA', '#8FC0F5']));
  poser(50.4, ilot(14.6, 5.0, ['#FFD766', '#FFC220']));

  // Caisses : comptoir, écran et mât lumineux
  const caisse = x => {
    let g = plan.sol(x - 0.06, 8.5, 0, 1.1, 2.75, '#C2D8F3', 'opacity=".75"') + boite(x, 8.5, 0, 0.82, 2.45, 0.78, T.blanc) + boite(x + 0.12, 8.72, 0.78, 0.56, 1.35, 0.05, ['#38567F', '#002B68', '#00224F']);
    g += boite(x + 0.2, 10.3, 0.78, 0.44, 0.12, 0.5, T.marine) + boite(x + 0.08, 8.62, 0.78, 0.07, 0.07, 1.4, T.blanc) + boite(x - 0.1, 8.5, 2.18, 0.42, 0.3, 0.3, T.jaune);
    g += boite(x + 0.22, 9.1, 0.83, 0.26, 0.26, 0.24, T.ciel) + boite(x + 0.28, 9.5, 0.83, 0.2, 0.26, 0.34, T.jaune);
    return g;
  };
  [10.6, 12.7, 14.8].forEach((x, i) => poser(85 + i * 0.1, caisse(x)));

  // Personnes et chariots, volontairement schématiques
  const personne = (x, y, c, tete = '#FFFFFF') => {
    const [X, Y] = P(x, y), k = u / 22;
    return `<g transform="translate(${n(X)} ${n(Y)}) scale(${k.toFixed(3)})"><ellipse cx="0" cy="0" rx="9" ry="4.4" fill="#9FC0EA" opacity=".8"/>` +
      `<path d="M-4.6 -15h9.2l-1 14.4q-.1 1-1.2 1h-1.2q-.9 0-1-.9l-.2-8.6-.2 8.6q-.1.9-1 .9h-1.2q-1.1 0-1.2-1z" fill="#002B68"/>` +
      `<path d="M-6.200 -17.500c0-6 2.600-9.300 6.200-9.300s6.200 3.300 6.200 9.300v3.600q0 1.600-1.600 1.600h-9.200q-1.600 0-1.600-1.600z" fill="${c}"/>` +
      `<circle cx="0" cy="-31.800" r="5.300" fill="${tete}"/><path d="M-5.300 -32.300a5.300 5.300 0 0 1 10.600 0q-2.600-2.400-5.300-2.400t-5.300 2.400z" fill="#00224F"/></g>`;
  };
  const chariot = (x, y) => {
    const f = [[x, y], [x + 0.95, y], [x + 0.95, y + 0.62], [x, y + 0.62]], z0 = 0.42, z1 = 0.86;
    let g = boite(x + 0.12, y + 0.1, z0, 0.36, 0.4, 0.34, T.jaune) + boite(x + 0.52, y + 0.12, z0, 0.3, 0.36, 0.26, T.bleu);
    g += poly(f.map(p => [...p, z1]), 'none', 'stroke="#002B68" stroke-width="1.300"') + ligne([[...f[3], z0], [...f[2], z0], [...f[1], z0]], '#002B68', 1.3);
    for (const p of [f[1], f[2], f[3]]) g += ligne([[...p, z0], [...p, z1]], '#002B68', 1.3) + ligne([[...p, z0], [...p, 0.08]], '#002B68', 1.1);
    return g + ligne([[...f[0], z1], [x - 0.2, y, z1 + 0.2], [x - 0.2, y + 0.62, z1 + 0.2], [...f[3], z1]], '#002B68', 1.3);
  };
  poser(41.9, personne(4.2, 4.2, '#FFC220') + chariot(4.75, 3.9));
  poser(66, personne(7.9, 6.6, '#0054C8'));
  poser(67, personne(3.4, 6.85, '#4C93EA'));
  poser(91, chariot(3.8, 9.1) + personne(5.25, 9.25, '#FFFFFF'));
  poser(44, personne(13.65, 4.35, '#0B62D6') + chariot(13.95, 4.15));
  poser(72, personne(10.35, 7.2, '#FFC220'));
  poser(86, personne(12.05, 9.5, '#0054C8') + personne(14.15, 9.35, '#0054C8') + personne(16.25, 9.5, '#0054C8'));
  poser(108, chariot(11.65, 10.75) + personne(11.35, 11.2, '#4C93EA'));
  poser(110, personne(16.1, 11.5, '#FFFFFF'));
  poser(121, chariot(5.1, 12.05) + personne(4.75, 12.4, '#0B62D6'));
  poser(122, personne(7.7, 12.2, '#FFC220'));
  poser(123, personne(8.35, 12.45, '#4C93EA'));
  objets.sort((a, b) => a[0] - b[0]).forEach(o => { s += o[1]; });

  // Murs avant, coupés bas pour laisser voir l'intérieur
  s += boite(0, D, 0, 10.4, 0.3, 0.55, T.blanc) + boite(15.9, D, 0, L - 15.9, 0.3, 0.55, T.blanc) + boite(L, 0, 0, 0.3, D + 0.3, 0.55, T.blanc);
  s += plan.gauche(0, D + 0.3, 0.12, 10.4, 0.1, '#FFC220') + plan.gauche(15.9, D + 0.3, 0.12, L - 15.6, 0.1, '#FFC220') + plan.droite(L + 0.3, 0, 0.12, D + 0.3, 0.1, '#E5A800');

  // Portail d'entrée et portes vitrées
  s += plan.gauche(10.9, D + 0.1, 0, 1.55, 2.5, '#BFDCFB', 'opacity=".55"') + plan.gauche(13.85, D + 0.1, 0, 1.55, 2.5, '#BFDCFB', 'opacity=".55"');
  for (const x of [10.9, 11.67, 12.43, 13.85, 14.62, 15.38]) s += ligne([[x, D + 0.1, 0], [x, D + 0.1, 2.5]], '#FFFFFF', 1.4);
  s += boite(10.4, D - 0.15, 0, 0.5, 0.75, 2.5, T.marine) + boite(15.4, D - 0.15, 0, 0.5, 0.75, 2.5, T.marine);
  s += boite(10.4, D - 0.15, 2.5, 5.5, 0.75, 1.75, ['#2A6BC9', '#002B68', '#001F4C']);
  s += plan.gauche(10.4, D + 0.6, 2.5, 5.5, 0.16, '#FFC220') + plan.droite(15.9, D - 0.15, 2.5, 0.75, 0.16, '#E5A800');
  s += texte('Walmart', 10.98, D + 0.6, 3.02, u * 1.22, 'gauche', '#FFFFFF', 'letter-spacing="-.3"');

  // Camion au quai de livraison
  s += plan.sol(L + 1.35, 2.3, 0, 2.95, 8.3, '#003C93');
  s += boite(L + 1.6, 2.6, 0.5, 2.05, 5.4, 2.35, ['#FFFFFF', '#DCE9F8', '#F4F8FE']) + plan.droite(L + 3.65, 2.6, 0.5, 5.4, 0.32, '#0054C8') + plan.droite(L + 3.65, 2.6, 0.82, 5.4, 0.12, '#FFC220');
  s += texte('Walmart', L + 3.65, 7.35, 1.42, u * 1.02, 'droite', '#0054C8', 'letter-spacing="-.2"');
  s += boite(L + 1.75, 8.1, 0.42, 1.75, 1.55, 1.75, T.bleu) + plan.gauche(L + 1.95, 9.65, 1.22, 1.35, 0.72, '#CFE2FA') + plan.droite(L + 3.5, 8.6, 1.22, 0.85, 0.72, '#8FC0F5') + plan.gauche(L + 1.75, 9.65, 0.42, 1.75, 0.2, '#002B68');
  for (const y of [3.4, 4.5, 7.2, 8.95]) { const [X, Y] = P(L + 3.66, y, 0.36); s += `<ellipse cx="${n(X)}" cy="${n(Y)}" rx="${n(u * 0.3)}" ry="${n(u * 0.42)}" fill="#00183B"/><ellipse cx="${n(X)}" cy="${n(Y)}" rx="${n(u * 0.12)}" ry="${n(u * 0.17)}" fill="#8FC0F5"/>`; }

  // Voitures, lampadaires et conifères
  const voiture = (x, y, c) => plan.sol(x - 0.05, y - 0.05, 0, 1.3, 2.3, '#003C93') + boite(x, y, 0.2, 1.15, 2.05, 0.42, c) + boite(x + 0.1, y + 0.45, 0.62, 0.95, 1.05, 0.38, ['#F4F8FE', '#5E8FCB', '#2F66AE']) +
    [0.45, 1.6].map(k => { const [X, Y] = P(x + 1.16, y + k, 0.2); return `<ellipse cx="${n(X)}" cy="${n(Y)}" rx="${n(u * 0.15)}" ry="${n(u * 0.21)}" fill="#00183B"/>`; }).join('');
  s += voiture(-0.05, D + 1.9, T.blanc) + voiture(3.45, D + 1.9, T.jaune) + voiture(5.2, D + 1.9, T.ciel);
  const sapin = (x, y, k = 1) => {
    const [X, Y] = P(x, y), e = k * u / 22; let g = `<g transform="translate(${n(X)} ${n(Y)}) scale(${e.toFixed(3)})"><ellipse cx="0" cy="0" rx="13" ry="6" fill="#003078" opacity=".7"/><path d="M-2 0v-10h4v10z" fill="#00224F"/>`;
    [[-8, 17, 24], [-22, 14, 22], [-35, 10.5, 20]].forEach(([y0, w, a]) => { g += `<path d="M0 ${y0 - a}L${-w} ${y0}Q${-w / 2} ${y0 + 3.5} 0 ${y0 + 4}z" fill="#8FC0F5"/><path d="M0 ${y0 - a}L${w} ${y0}Q${w / 2} ${y0 + 3.5} 0 ${y0 + 4}z" fill="#4C93EA"/>`; });
    return g + '</g>';
  };
  s += sapin(-1.7, 14.6, 1.05) + sapin(9.6, D + 2.9, 0.9) + sapin(17.0, D + 2.6, 1.05) + sapin(L + 2.7, 12.6, 1.15) + sapin(L + 3.7, D + 2.7, 0.95);
  return s;
}

export function ville(x, y) {
  const b = (a, h, l, f = '#1466DA') => `<path d="M${x + a} ${y}v${-h}h${l}v${h}z" fill="${f}"/>`;
  const fen = (a, h, l, n) => Array.from({ length: n }, (_, i) => `<path d="M${x + a + 7 + i * 9} ${y - h + 12}v${h - 12}" stroke="#2C78DE" stroke-width="3"/>`).join('');
  return b(0, 118, 40) + fen(0, 118, 40, 4) + b(52, 158, 34, '#0F5FD2') + b(94, 92, 46) + fen(94, 92, 46, 4) + b(172, 132, 42) + fen(172, 132, 42, 4) + b(222, 86, 40, '#0F5FD2') +
    `<path d="M${x + 156} ${y}l3-168h4l3 168z" fill="#5F9DEB"/><path d="M${x + 159.8} ${y - 168}v-62" stroke="#8FC0F5" stroke-width="2.2" stroke-linecap="round"/>` +
    `<path d="M${x + 149} ${y - 172}h24l-4 11h-16z" fill="#BFDCFB"/><path d="M${x + 152.500} ${y - 177}h17v5h-17z" fill="#FFFFFF"/>`;
}
