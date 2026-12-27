# Compiler ce rapport

Ce dossier contient toutes les sources du PDF. Il se suffit à lui-même.

**Prérequis** : une distribution TeX Live ou MiKTeX récente, avec LuaLaTeX et
`latexmk`. Biber n'est nécessaire que si `parametres.tex` contient
`bibliographie = oui`.

Ouvrez un terminal dans ce dossier, puis lancez :

```powershell
latexmk main.tex
```

Le fichier `latexmkrc` sélectionne LuaLaTeX et interdit `shell-escape`. Le
résultat est `main.pdf`. Pour supprimer les fichiers intermédiaires :

```powershell
latexmk -c main.tex
```

Sans `latexmk`, lancez LuaLaTeX trois fois. Si une bibliographie est activée,
intercalez `biber main` après la première passe.

```powershell
lualatex -no-shell-escape main.tex
```

Le titre, l'auteur, les dates et les options se modifient dans `parametres.tex`.
Le texte se trouve dans `sections/` et la présentation dans `style/rapport.sty`.

Si `latexmk` signale une extension absente, installez-la avec
`tlmgr install <nom>`. Liste des extensions hors socle LaTeX : `babel-french`,
`biblatex`, `bookmark`, `csquotes`, `enumitem`, `fvextra`, `koma-script`,
`lastpage`, `lineno`, `microtype`, `multirow`, `needspace`, `pgfplots`,
`siunitx`, `sourcecodepro`, `sourcesans`, `tcolorbox`, `tex-gyre`,
`tex-gyre-math`, `unicode-math`, `upquote`, `xltabular`, `xurl`.
