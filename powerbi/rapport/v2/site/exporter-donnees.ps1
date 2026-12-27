# Exporte, en lecture seule, les totaux affichés par le rapport V2 à sept pages pour chaque combinaison de filtres.
# Aucune ligne de commande et aucun client ne sort du modèle.
# 1. Ouvrir la copie privée Walmart_Streaming_Flow_V2.pbix dans Power BI Desktop et l'actualiser.
# 2. .\exporter-donnees.ps1 -Sortie <dossier vide>      (285 combinaisons ; -Reprendre après une coupure)
# 3. node construire.mjs <dossier>
# Pour aller plus vite : deux consoles, avec -Lots 2 -Lot 0 et -Lots 2 -Lot 1.
param([Parameter(Mandatory)][string]$Sortie, [int]$PidPbi = 0, [DateTime]$Debut = '2026-07-13', [DateTime]$Fin = '2026-10-11', [int]$Lot = 0, [int]$Lots = 1, [int]$Max = 9999, [int]$Delai = 180, [switch]$Reprendre)
$ErrorActionPreference = 'Stop'; $u = [Text.UTF8Encoding]::new($false); $ci = [Globalization.CultureInfo]::InvariantCulture
if (-not $PidPbi) { $f = @(Get-Process PBIDesktop -ErrorAction SilentlyContinue); if ($f.Count -ne 1) { throw "$($f.Count) fenêtres Power BI ouvertes : préciser -PidPbi" }; $PidPbi = $f[0].Id }
$Sortie = (New-Item -ItemType Directory -Force $Sortie).FullName
$moteur = @(Get-CimInstance Win32_Process -Filter "Name='msmdsrv.exe' AND ParentProcessId=$PidPbi"); if ($moteur.Count -ne 1) { throw 'Moteur introuvable' }
$port = @(Get-NetTCPConnection -State Listen -OwningProcess $moteur[0].ProcessId | Select-Object -ExpandProperty LocalPort -Unique)[0]
$dll = Get-ChildItem "$env:ProgramFiles\Microsoft SQL Server Management Studio*\Release\Common7\IDE\Microsoft.AnalysisServices.AdomdClient.dll" | Select-Object -Last 1
[void][Reflection.Assembly]::LoadFrom($dll.FullName)
$cnx = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection "Data Source=localhost:$port;Connect Timeout=20"; $cnx.Open()
$cartes = [IO.File]::ReadAllText("$PSScriptRoot\mesures.json", $u) | ConvertFrom-Json
function Row($noms) { 'ROW ( ' + ((0..($noms.Count - 1) | ForEach-Object { '"' + "v$_" + '", [' + $noms[$_] + ']' }) -join ', ') + ' )' }
function Lire($texte) {
  $cmd = $cnx.CreateCommand(); $cmd.CommandTimeout = $Delai; $cmd.CommandText = $texte; $r = $cmd.ExecuteReader(); $tout = New-Object Collections.ArrayList
  do {
    $lignes = New-Object Collections.ArrayList
    while ($r.Read()) {
      # Un taux garde 8 décimales : arrondi trop tôt, 1,249977 % s'afficherait 1,3 % au lieu de 1,2 %.
      $l = New-Object object[] $r.FieldCount
      for ($i = 0; $i -lt $r.FieldCount; $i++) { $v = $r.GetValue($i)
        if ($v -is [double] -or $v -is [decimal]) { $l[$i] = [Math]::Round([double]$v, $(if ([Math]::Abs($v) -lt 10) { 8 } else { 5 })) } elseif ($v -is [DateTime]) { $l[$i] = $v.ToString('yyyy-MM-dd', $ci) } elseif ($v -is [DBNull]) { $l[$i] = $null } else { $l[$i] = $v } }
      [void]$lignes.Add($l) }
    [void]$tout.Add($lignes)
  } while ($r.NextResult())
  $r.Close(); , $tout
}
function Json($o) { if ($null -eq $o) { 'null' } elseif ($o -is [string]) { '"' + $o.Replace('\', '\\').Replace('"', '\"').Replace("`r", '').Replace("`n", '\n') + '"' } elseif ($o -is [Collections.IEnumerable]) { '[' + (($o | ForEach-Object { Json $_ }) -join ',') + ']' } elseif ($o -is [bool]) { "$o".ToLower() } else { ([IFormattable]$o).ToString($null, $ci) } }
$per = "DATESBETWEEN ( dim_date[date], DATE ( $($Debut.ToString('yyyy, M, d', $ci)) ), DATE ( $($Fin.ToString('yyyy, M, d', $ci)) ) )"
# Repères affichés sur l'accueil : période, dernière commande, lecture de Gold par le modèle, lot Gold, jour de l'export
$rep = (Lire 'EVALUATE CALCULATETABLE ( ROW ( "d", FORMAT ( [Dernière commande], "yyyy-mm-dd hh:nn" ), "m", FORMAT ( MAX ( fact_orders[actualise_le_utc] ), "yyyy-mm-dd hh:nn" ), "l", FORMAT ( MAX ( fact_orders[processed_at] ), "yyyy-mm-dd hh:nn" ) ), REMOVEFILTERS () )')[0][0]
[IO.File]::WriteAllText("$Sortie\meta.json", '{"periode":["' + $Debut.ToString('yyyy-MM-dd', $ci) + '","' + $Fin.ToString('yyyy-MM-dd', $ci) + '"],"derniere":"' + $rep[0] + '","modele":"' + $rep[1] + '","lot":"' + $rep[2] + '","export":"' + (Get-Date).ToString('yyyy-MM-dd', $ci) + '"}', $u)
$dims = Lire "EVALUATE SUMMARIZE ( dim_store, dim_store[store_province] ) ORDER BY dim_store[store_province] EVALUATE SUMMARIZE ( dim_product, dim_product[category_label] ) ORDER BY dim_product[category_label] EVALUATE SUMMARIZE ( dim_store, dim_store[store_name] ) ORDER BY dim_store[store_name]"
$prov = @($null) + @($dims[0] | ForEach-Object { $_[0] }); $cats = @($null) + @($dims[1] | ForEach-Object { $_[0] }); $mags = @($dims[2] | ForEach-Object { $_[0] }); $can = @($null, 'En magasin', 'En ligne')
$travaux = New-Object Collections.ArrayList
foreach ($p in $prov) { foreach ($c in $can) { foreach ($g in $cats) { [void]$travaux.Add(@('R', $p, $c, $g)) } } }
foreach ($s in $mags) { foreach ($c in $can) { [void]$travaux.Add(@('F', $s, $c, $null)) } }
$suite = ''
if ($Reprendre) {
  # Garde les combinaisons déjà exportées et ne calcule que celles qui manquent.
  $faits = New-Object 'Collections.Generic.HashSet[string]'
  foreach ($fic in Get-ChildItem "$Sortie\export-*.jsonl") { foreach ($lg in [IO.File]::ReadLines($fic.FullName, $u)) { if ($lg.EndsWith('}') -and $lg -match '^\{"t":(\[.*?\]),"r":') { [void]$faits.Add($Matches[1]) } } }
  $reste = New-Object Collections.ArrayList; foreach ($t in $travaux) { if (-not $faits.Contains((Json $t))) { [void]$reste.Add($t) } }
  $travaux = $reste; $suite = "r$(Get-Date -Format HHmmss)-"
}
$ecr = New-Object IO.StreamWriter "$Sortie\export-$suite$Lot.jsonl", $false, $u; $n = 0; $t0 = Get-Date
try {
  for ($i = $Lot; $i -lt $travaux.Count -and $n -lt $Max; $i += $Lots) {
    $t = $travaux[$i]; $f = @(); $n++
    if ($t[0] -eq 'R') { if ($t[1]) { $f += 'dim_store[store_province] = "' + $t[1] + '"' } } else { $f += 'dim_store[store_name] = "' + $t[1] + '"' }
    if ($t[2]) { $f += 'dim_order_profile[channel_label] = "' + $t[2] + '"' }; if ($t[3]) { $f += 'dim_product[category_label] = "' + $t[3] + '"' }
    $fa = (@($per) + $f) -join ', '; $fm = if ($f.Count) { ', ' + ($f -join ', ') } else { '' }
    $A = { param($x) "EVALUATE CALCULATETABLE ( $x, $fa )" }; $M = { param($x) if ($fm) { "EVALUATE CALCULATETABLE ( $x$fm )" } else { "EVALUATE $x" } }
    if ($t[0] -eq 'R') { $q = @(
      (& $A (Row $cartes.reseau)), (& $M (Row $cartes.mensuel)),
      (& $A 'SUMMARIZECOLUMNS ( dim_date[date], "a", [CA net hebdo], "b", [CA net hebdo période précédente] )'),
      (& $A 'SUMMARIZECOLUMNS ( dim_store[store_province], "e", [Écart CA], "x", [Écart CA %], "m", [CA moyen par magasin avec ventes] )'),
      (& $A 'SUMMARIZECOLUMNS ( dim_store[store_name], dim_store[store_province], "ca", [CA net], "e", [Écart CA], "x", [Écart CA %], "n", [Commandes payées], "p", [Panier moyen], "r", [Taux de retour en valeur] )'),
      (& $A 'SUMMARIZECOLUMNS ( dim_store[store_name], dim_date[date], "a", [CA net hebdo] )'),
      ((& $A 'TOPN ( 10, SUMMARIZECOLUMNS ( dim_product[product_name], "n", [Produit court], "ca", [CA net], "x", [Écart CA %], "q", [Articles vendus], "p", [Prix moyen vendu] ), [ca], DESC )') + ' ORDER BY [ca] DESC, dim_product[product_name]'),
      ((& $A 'TOPN ( 10, SUMMARIZECOLUMNS ( dim_product[product_name], "n", [Produit court], "ca", [CA net], "x", [Écart CA %], "q", [Articles vendus], "p", [Prix moyen vendu] ), [q], DESC )') + ' ORDER BY [q] DESC, dim_product[product_name]'),
      ((& $A 'TOPN ( 8, SUMMARIZECOLUMNS ( dim_product[brand], "ca", [CA par marque], "m", [Mention maison] ), [ca], DESC )') + ' ORDER BY [ca] DESC, dim_product[brand]'),
      (& $M 'SUMMARIZECOLUMNS ( dim_product[category_label], dim_date[date], "v", [Cellule historique catégorie] )'),
      (& $M 'SUMMARIZECOLUMNS ( dim_product[category_label], "a", [CA net du dernier mois complet], "b", [Évolution du dernier mois complet] )'),
      (& $M 'SUMMARIZECOLUMNS ( dim_product[category_label], dim_date[year_month], "a", [CA net mensuel] )'),
      (& $A 'SUMMARIZECOLUMNS ( dim_date[day_of_week], dim_time[time_key], "n", [Commandes par créneau] )'),
      (& $M 'SUMMARIZECOLUMNS ( dim_date[date], "v", [Part en ligne du mois] )') )
    } else { $q = @(
      (& $A (Row $cartes.fiche)),
      (& $A 'SUMMARIZECOLUMNS ( dim_date[date], "a", [Fiche CA hebdo], "b", [Fiche CA hebdo période précédente] )'),
      (& $A 'SUMMARIZECOLUMNS ( dim_product[category_label], "a", [Part du CA], "b", [Part du CA réseau], "c", [Écart de part en points] )'),
      (& $A 'SUMMARIZECOLUMNS ( dim_time[time_key], "n", [Commandes par créneau] )'),
      ((& $A 'TOPN ( 10, SUMMARIZECOLUMNS ( dim_product[product_name], "n", [Produit court], "ca", [CA net], "q", [Articles vendus], "r", [Montant retourné] ), [ca], DESC )') + ' ORDER BY [ca] DESC, dim_product[product_name]') ) }
    $ecr.WriteLine('{"t":' + (Json $t) + ',"r":' + (Json (Lire ($q -join "`n"))) + '}')
  }
} finally { $ecr.Close(); $cnx.Close() }
"lot $Lot : $n combinaisons sur $($travaux.Count), $([int]((Get-Date) - $t0).TotalSeconds) s"
