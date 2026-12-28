// Jeu d'icônes unique : la tuile d'accueil et la page de destination partagent le même dessin (grille de 24).
export const ICONES = {
  alertes: 'M6 9A6 6 0 0 1 18 9C18 15 20.500 17 20.500 17H3.500C3.500 17 6 15 6 9Z M10 20.500Q12 22.300 14 20.500',
  reglages: 'M3 7H10.500 M16.500 7H21 M3 17H7.500 M13.500 17H21 M10.500 7A3 3 0 1 1 16.500 7A3 3 0 1 1 10.500 7 M7.500 17A3 3 0 1 1 13.500 17A3 3 0 1 1 7.500 17',
  fermer: 'M5 5L19 19 M19 5L5 19',
  actualiser: 'M20 11A8 8 0 0 0 5.6 7.200 M4.600 3.500V7.800H8.900 M4 13A8 8 0 0 0 18.400 16.800 M19.400 20.500V16.200H15.100',
  baisse: 'M3 6L10 13L14 9L21 17 M21 10V17H14',
  ventes: 'M2 20H22 M3 15L9 9L13 13L21 4 M14 4H21V11',
  ecarts: 'M3 21H21 M12 21V4 M5 6.500L12 4L19 6.500 M1.800 13.500L5 6.500L8.200 13.500Q5 16.600 1.800 13.500Z M15.800 13.500L19 6.500L22.200 13.500Q19 16.600 15.800 13.500Z',
  magasins: 'M4 11V21H20V11 M2 8L5 3H19L22 8Q22 14 17 10Q14 14 12 10Q9 14 7 10Q2 14 2 8Z M9 21V15H15V21',
  produits: 'M3 7L12 2L21 7V17L12 22L3 17Z M3 7L12 12L21 7 M12 12V22 M8 5L17 10',
  clients: 'M10 8A4 4 0 1 1 2 8A4 4 0 1 1 10 8 M1 20V18Q1 14 6 14Q9 14 10 16 M23 15A6 6 0 1 1 11 15A6 6 0 1 1 23 15 M17 12V15L19 16'
};
export const icone = (nom, x, y, taille, couleur, trait = 1.9) =>
  `<path d="${ICONES[nom]}" transform="translate(${x} ${y}) scale(${taille / 24})" fill="none" stroke="${couleur}" stroke-width="${trait}" stroke-linecap="round" stroke-linejoin="round"/>`;
export const fleche = (x, y, couleur, l = 22) =>
  `<path d="M${x} ${y}h${l}M${x + l - 8} ${y - 8}l8 8-8 8" fill="none" stroke="${couleur}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>`;
export const marque = (x = 26, y = 13) =>
  `<g transform="translate(${x} ${y})" stroke="#FFC220" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M1 5H6L10 24H31L35 10M13 12V17M19 8V17M25 4V17"/><circle cx="14" cy="31" r="2" fill="#FFC220"/><circle cx="28" cy="31" r="2" fill="#FFC220"/></g>` +
  `<text x="${x + 49}" y="${y + 25}" font-size="24" fill="#FFFFFF" font-weight="700">Walmart</text>`;
