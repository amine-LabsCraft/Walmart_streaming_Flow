<#
.SYNOPSIS
    Vérifie le projet à la demande, affiche un bilan, puis se termine.

.DESCRIPTION
    Sans paramètre, tout peut être arrêté : le script lance des tests locaux sur des données
    inventées et relit les fichiers du projet. Il n'interroge aucun service.
    Il ne démarre, n'arrête et ne modifie rien. Il ne contacte jamais Databricks ni Power BI.

.PARAMETER Mode
    Local (par défaut), Plateforme (terminal 1 actif) ou Session (terminaux 1 et 2 actifs).

.PARAMETER AvecObservabilite
    Contrôle aussi Prometheus, Grafana et les autres services du profil observability.

.PARAMETER PortGenerateur
    Port affiché par Order Pulse dans le terminal 2, entre 5050 et 5099.

.PARAMETER Python
    Autre interpréteur que celui de .venv.

.EXAMPLE
    .\scripts\verifier-projet.ps1

.EXAMPLE
    .\scripts\verifier-projet.ps1 -Mode Plateforme -AvecObservabilite

.EXAMPLE
    .\scripts\verifier-projet.ps1 -Mode Session -PortGenerateur 5051
#>
[CmdletBinding()]
param(
    [ValidateSet('Local', 'Plateforme', 'Session')][string]$Mode = 'Local',
    [switch]$AvecObservabilite,
    [ValidateRange(5050, 5099)][int]$PortGenerateur,
    [string]$Python
)

$ErrorActionPreference = 'Stop'
if ($AvecObservabilite -and $Mode -eq 'Local') {
    throw '-AvecObservabilite demande -Mode Plateforme ou -Mode Session.'
}
if ($PSBoundParameters.ContainsKey('PortGenerateur') -and $Mode -ne 'Session') {
    throw '-PortGenerateur demande -Mode Session.'
}

$Racine = Split-Path -Parent $PSScriptRoot
if (-not $Python) { $Python = Join-Path $Racine '.venv\Scripts\python.exe' }
$Travail = Join-Path ([IO.Path]::GetTempPath()) ('walmart-verification-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$Bilan = New-Object System.Collections.Generic.List[object]
$EnCours = New-Object System.Collections.Generic.List[object]
$Debut = Get-Date

# Tests locaux. « SQL local » exécute le SQL du projet sur DuckDB et PostgreSQL embarqués ;
# « DAX local » y ajoute les formules du rapport, dans un moteur Analysis Services privé ;
# « statique » lit les fichiers sans exécuter de SQL ; « simulation » remplace les services.
$Tests = @(
    @{ Fichier = 'test_project_files.py'; Nature = 'statique'; Nom = 'YAML, JSON, liens et illustrations' }
    @{ Fichier = 'test_dbt_selection.py'; Nature = 'statique'; Nom = 'Sélections dbt : chaque test une seule fois' }
    @{ Fichier = 'test_gold_reconciliation.py'; Nature = 'SQL local'; Nom = 'Ticket de 42 $ et rapprochement Silver-Gold' }
    @{ Fichier = 'test_ingestion.py'; Nature = 'SQL local'; Nom = 'Copie par lots et reprise après une panne' }
    @{ Fichier = 'test_gold_publication.py'; Nature = 'SQL local'; Nom = 'Gold invalide jamais publié' }
    @{ Fichier = 'test_pipeline.py'; Nature = 'SQL local'; Nom = 'Graphe du DAG et enchaînement des tâches' }
    @{ Fichier = 'test_verification_script.py'; Nature = 'simulation'; Nom = 'Modes Plateforme et Session de ce script' }
    @{ Fichier = 'test_exporter.py'; Nature = 'SQL local'; Nom = 'Mesures de la supervision' }
    @{ Fichier = 'test_alert_rules.py'; Nature = 'simulation'; Nom = 'Alertes : pannes signalées, arrêts voulus ignorés' }
    @{ Fichier = 'test_alert_emails.py'; Nature = 'simulation'; Nom = 'E-mails, vers une boîte de ce PC' }
    @{ Fichier = 'test_power_bi_measures.py'; Nature = 'DAX local'; Nom = 'Mesures Power BI : mêmes chiffres que Gold' }
    @{ Fichier = 'test_web_report.py'; Nature = 'statique'; Nom = 'Version web : totaux, phrases et dates' }
    @{ Fichier = 'test_alert_page.py'; Nature = 'DAX local'; Nom = 'Page Alertes : règle, seuils et rôles inventés' }
)
$Modules = 'pytest', 'duckdb', 'sqlglot', 'pgserver', 'aiosmtpd', 'yaml', 'psycopg2', 'prometheus_client', 'airflow', 'dbt'

# Services des sections 1 et 5 du RUNBOOK.
$ServicesPlateforme = 'walmart-source-db', 'postgres', 'redis', 'airflow-apiserver', 'airflow-scheduler',
    'airflow-dag-processor', 'airflow-worker'
$ServicesObservabilite = 'prometheus', 'grafana', 'loki', 'alloy', 'blackbox-exporter',
    'airflow-postgres-exporter', 'cadvisor', 'walmart-exporter', 'alertmanager'

function Add-Controle([string]$Etat, [string]$Nom, [string]$Detail) {
    $Bilan.Add([pscustomobject]@{ Etat = $Etat; Nom = $Nom; Detail = $Detail })
    $couleur = switch ($Etat) { 'réussi' { 'Green' } 'échoué' { 'Red' } default { 'Yellow' } }
    Write-Host ('  {0,-12}' -f $Etat) -ForegroundColor $couleur -NoNewline
    Write-Host $Nom -NoNewline
    if ($Detail) { Write-Host " : $Detail" -ForegroundColor DarkGray } else { Write-Host '' }
}

function Start-Programme([string]$Fichier, [string]$Arguments, [string]$Dossier = $Racine) {
    $info = New-Object System.Diagnostics.ProcessStartInfo $Fichier, $Arguments
    $info.WorkingDirectory = $Dossier
    $info.UseShellExecute = $false
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $info.StandardOutputEncoding = $info.StandardErrorEncoding = New-Object Text.UTF8Encoding $false
    $info.EnvironmentVariables['PYTHONIOENCODING'] = 'utf-8'
    $info.EnvironmentVariables['PYTHONDONTWRITEBYTECODE'] = '1'
    # Un test ne doit trouver aucun accès réel, même si la session PowerShell en contient.
    foreach ($nom in 'DATABRICKS_HOST', 'DATABRICKS_TOKEN', 'DATABRICKS_HTTP_PATH', 'WALMART_SOURCE_DB_URL',
        'POSTGRES_CONNECTION', 'WALMART_GOLD_MODE', 'WALMART_ALERT_RECIPIENTS', 'WALMART_ALERT_EMAIL_ENABLED',
        'WALMART_ALERT_FROM', 'WALMART_SMTP_HOST', 'WALMART_SMTP_USER') {
        $info.EnvironmentVariables.Remove($nom)
    }
    $processus = [System.Diagnostics.Process]::Start($info)
    $programme = [pscustomobject]@{
        Processus = $processus
        Sortie    = $processus.StandardOutput.ReadToEndAsync()
        Erreurs   = $processus.StandardError.ReadToEndAsync()
    }
    $EnCours.Add($programme)
    return $programme
}

function Wait-Programme($Programme, [int]$DelaiSecondes) {
    if (-not $Programme.Processus.WaitForExit($DelaiSecondes * 1000)) {
        $Programme.Processus.Kill()
        return $null
    }
    return [pscustomobject]@{
        Code  = $Programme.Processus.ExitCode
        Texte = ($Programme.Sortie.Result + $Programme.Erreurs.Result).Trim()
    }
}

# Lecture seule, sur ce PC uniquement : ni proxy, ni redirection.
function Get-PageLocale([int]$Port, [string]$Chemin) {
    $requete = [System.Net.WebRequest]::Create("http://127.0.0.1:$Port$Chemin")
    $requete.Method = 'GET'
    $requete.Timeout = $requete.ReadWriteTimeout = 3000
    $requete.Proxy = $null
    $requete.AllowAutoRedirect = $false
    $reponse = $requete.GetResponse()
    try { return (New-Object IO.StreamReader $reponse.GetResponseStream(), ([Text.Encoding]::UTF8)).ReadToEnd() }
    finally { $reponse.Close() }
}

function Test-Local {
    Write-Host "`nFichiers et tests locaux (données inventées, aucun service)"

    $node = Get-Command node -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($node) {
        $guides = Wait-Programme (Start-Programme $node.Source 'Docs/actualiser-visite.mjs --check') 60
        if ($guides -and $guides.Code -eq 0) { Add-Controle 'réussi' '[statique] Guides de la visite' $guides.Texte }
        else {
            $lignes = @("$($guides.Texte)" -split '\r?\n' | Where-Object { $_.Trim() })
            $motif = $lignes | Where-Object { $_ -match '^\w*Error: ' } | Select-Object -First 1
            if (-not $motif) { $motif = if ($lignes) { $lignes[-1] } else { 'aucune réponse en 60 s' } }
            Add-Controle 'échoué' '[statique] Guides de la visite' $motif
        }
    }
    else { Add-Controle 'échoué' '[statique] Guides de la visite' 'Node.js est absent du PATH.' }

    $manque = $null
    if (Test-Path -LiteralPath $Python) {
        $code = "import importlib.util as u, sys; print(' '.join(m for m in sys.argv[1:] if not u.find_spec(m)))"
        $recherche = Wait-Programme (Start-Programme $Python "-c `"$code`" $Modules") 60
        if (-not $recherche -or $recherche.Code -ne 0) { $manque = "Python ne répond pas : $Python" }
        elseif ($recherche.Texte) { $manque = "modules absents : $($recherche.Texte)" }
    }
    else { $manque = "interpréteur absent : $Python" }
    if ($manque) {
        Add-Controle 'échoué' 'Dépendances des tests' "$manque. Installez-les une fois : uv sync --group verification --inexact"
        foreach ($test in $Tests) { Add-Controle 'non exécuté' "[$($test.Nature)] $($test.Nom)" 'dépendances absentes' }
        return
    }

    Write-Host '  Tests en cours, une à deux minutes...' -ForegroundColor DarkGray
    foreach ($test in $Tests) {
        $nom = [IO.Path]::GetFileNameWithoutExtension($test.Fichier)
        $test.Rapport = Join-Path $Travail "$nom.xml"
        $test.Programme = Start-Programme $Python ("-m pytest -q -p no:cacheprovider -W ignore --tb=short " +
            "--basetemp=`"$(Join-Path $Travail $nom)`" --junitxml=`"$($test.Rapport)`" $($test.Fichier)") (Join-Path $Racine 'tests')
    }
    foreach ($test in $Tests) { Read-Tests $test }
}

function Read-Tests($Test) {
    $nom = "[$($Test.Nature)] $($Test.Nom)"
    $resultat = Wait-Programme $Test.Programme 600
    if (-not $resultat) { Add-Controle 'échoué' $nom 'arrêté après 10 minutes'; return }
    $journal = [IO.Path]::ChangeExtension($Test.Rapport, '.txt')
    [IO.File]::WriteAllText($journal, $resultat.Texte)
    if (-not (Test-Path -LiteralPath $Test.Rapport)) { Add-Controle 'échoué' $nom "pytest s'est arrêté (code $($resultat.Code))"; return }

    $cas = @(([xml][IO.File]::ReadAllText($Test.Rapport)).SelectNodes('//testcase'))
    $rates = @($cas | Where-Object { $_.SelectSingleNode('failure|error') })
    $sautes = @($cas | Where-Object { $_.SelectSingleNode('skipped') })
    $reussis = $cas.Count - $rates.Count - $sautes.Count
    if ($rates.Count -or $resultat.Code -notin 0, 5) {
        $noms = ($rates | Select-Object -First 4 | ForEach-Object { $_.name }) -join ', '
        Add-Controle 'échoué' $nom "$($rates.Count) sur $($cas.Count) : $noms"
    }
    elseif ($reussis) { Add-Controle 'réussi' $nom "$reussis tests" }
    if ($sautes.Count -or -not $cas.Count) {
        $motifs = $sautes | ForEach-Object {
            $saut = $_.SelectSingleNode('skipped')
            if ($saut.InnerText -match "'Skipped: (.+)'\)") { $Matches[1] } else { $saut.message }
        } | Select-Object -Unique
        if (-not $motifs) { $motifs = 'aucun test trouvé' }
        Add-Controle 'non exécuté' $nom ($motifs -join ' ; ')
    }
}

function Get-Conteneurs {
    $docker = Get-Command docker -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $docker) { throw 'la commande docker est absente du PATH' }
    $arguments = 'ps --all --no-trunc --filter label=com.docker.compose.project=airflow --format "{{json .}}"'
    $liste = Wait-Programme (Start-Programme $docker.Source $arguments) 20
    if (-not $liste) { throw 'Docker ne répond pas' }
    if ($liste.Code -ne 0) { throw 'Docker Desktop est arrêté ou inaccessible' }
    $conteneurs = @{}
    foreach ($ligne in ($liste.Texte -split "`r?`n" | Where-Object { $_.StartsWith('{') })) {
        $conteneur = $ligne | ConvertFrom-Json
        if ($conteneur.Labels -match '(?:^|,)com\.docker\.compose\.service=([^,]+)') { $conteneurs[$Matches[1]] = $conteneur }
    }
    return $conteneurs
}

function Test-Service([string]$Service, $Conteneurs) {
    $conteneur = $Conteneurs[$Service]
    if (-not $conteneur) { Add-Controle 'échoué' $Service 'conteneur absent. Démarrage : section 1 du RUNBOOK' }
    elseif ($conteneur.State -ne 'running') { Add-Controle 'échoué' $Service "arrêté ($($conteneur.Status))" }
    elseif ($conteneur.Status -match '\(health: starting\)') { Add-Controle 'échoué' $Service 'démarrage en cours, relancez dans une minute' }
    elseif ($conteneur.Status -match '\(unhealthy\)') { Add-Controle 'échoué' $Service "en marche, mais son contrôle de santé échoue" }
    elseif ($conteneur.Status -match '\(healthy\)') { Add-Controle 'réussi' $Service 'en marche, contrôle de santé réussi' }
    else { Add-Controle 'réussi' $Service 'en marche (sans contrôle de santé)' }
}

# Le port publié vient de Docker : il suit une éventuelle modification du projet.
function Test-Interface([string]$Nom, [string]$Service, [int]$PortInterne, [string]$Chemin, $Conteneurs, [scriptblock]$Controle) {
    $conteneur = $Conteneurs[$Service]
    if (-not $conteneur -or $conteneur.Ports -notmatch "(?:^|[ :])(\d+)->$PortInterne/tcp") {
        Add-Controle 'non exécuté' $Nom 'aucun port publié par le conteneur'
        return
    }
    try { $defaut = & $Controle (Get-PageLocale ([int]$Matches[1]) $Chemin) }
    catch { $defaut = "aucune réponse valable de http://127.0.0.1:$($Matches[1])$Chemin" }
    if ($defaut) { Add-Controle 'échoué' $Nom $defaut } else { Add-Controle 'réussi' $Nom 'répond' }
}

function Test-Plateforme {
    Write-Host "`nPlateforme (terminal 1), lecture seule"
    try { $conteneurs = Get-Conteneurs }
    catch {
        Add-Controle 'échoué' 'Services Docker' "$($_.Exception.Message)"
        return
    }
    foreach ($service in $ServicesPlateforme) { Test-Service $service $conteneurs }
    Test-Interface 'Santé interne d''Airflow' 'airflow-apiserver' 8080 '/api/v2/monitor/health' $conteneurs {
        param($texte)
        $sante = $texte | ConvertFrom-Json
        $malades = 'metadatabase', 'scheduler', 'dag_processor' | Where-Object { $sante.$_.status -ne 'healthy' }
        if ($malades) { "en défaut : $($malades -join ', ')" }
    }
    if ($AvecObservabilite) {
        foreach ($service in $ServicesObservabilite) { Test-Service $service $conteneurs }
        Test-Interface 'Prometheus' 'prometheus' 9090 '/-/ready' $conteneurs { }
        Test-Interface 'Grafana' 'grafana' 3000 '/api/health' $conteneurs {
            param($texte)
            if (($texte | ConvertFrom-Json).database -ne 'ok') { 'sa base ne répond pas' }
        }
        Test-Interface 'Alertmanager' 'alertmanager' 9093 '/-/ready' $conteneurs { }
    }
}

function Get-PortGenerateur {
    if ($PortGenerateur) { return $PortGenerateur }
    $cible = Join-Path $Racine 'airflow\monitoring\runtime\generator-targets.json'
    if (-not (Test-Path -LiteralPath $cible)) { throw "Order Pulse n'a pas encore enregistré son port" }
    $texte = [IO.File]::ReadAllText($cible)
    if ($texte -notmatch '"[^"\s]+:(\d+)"' -or [int]$Matches[1] -notin 5050..5099) { throw 'le port enregistré est illisible ou hors de 5050 à 5099' }
    return [int]$Matches[1]
}

function Test-Generateur {
    Write-Host "`nOrder Pulse (terminal 2), lecture seule"
    $aide = "Relancez avec -PortGenerateur et le port affiché dans le terminal 2"
    try { $port = Get-PortGenerateur }
    catch { Add-Controle 'échoué' 'Order Pulse' "$($_.Exception.Message). $aide"; return }
    try { $texte = Get-PageLocale $port '/api/status' }
    catch {
        $source = if ($PortGenerateur) { '' } else { ' Le port enregistré est peut-être périmé.' }
        Add-Controle 'échoué' 'Order Pulse' "aucune réponse sur le port $port.$source $aide"
        return
    }
    try { $etat = $texte | ConvertFrom-Json } catch { $etat = $null }
    switch ($etat.mode) {
        'idle' { Add-Controle 'réussi' 'Order Pulse' "joignable sur le port $port, génération en pause (état normal)" }
        { $_ -in 'starting', 'running' } { Add-Controle 'réussi' 'Order Pulse' "génération active sur le port $port, une commande toutes les $($etat.interval_seconds) s" }
        'stopping' { Add-Controle 'réussi' 'Order Pulse' "joignable sur le port $port, arrêt de la génération en cours" }
        'error' { Add-Controle 'échoué' 'Order Pulse' "la génération s'est arrêtée sur une erreur. Le message est affiché sur http://127.0.0.1:$port" }
        default { Add-Controle 'échoué' 'Order Pulse' "une autre application répond sur le port $port. $aide" }
    }
}

[void](New-Item -ItemType Directory -Path $Travail)
$termine = $false
try {
    Write-Host "Vérification de Walmart Streaming Flow, mode $Mode"
    Test-Local
    if ($Mode -ne 'Local') { Test-Plateforme }
    if ($Mode -eq 'Session') { Test-Generateur }

    Write-Host "`nHors du périmètre choisi"
    if ($Mode -eq 'Local') { Add-Controle 'non exécuté' 'Docker, PostgreSQL et Airflow' 'demandez -Mode Plateforme' }
    if (-not $AvecObservabilite) { Add-Controle 'non exécuté' 'Prometheus, Grafana et exporters' 'demandez -AvecObservabilite' }
    if ($Mode -ne 'Session') { Add-Controle 'non exécuté' 'Order Pulse' 'peut rester fermé ; demandez -Mode Session' }
    Add-Controle 'non exécuté' 'Databricks et Power BI' 'jamais contactés par ce script'
    $termine = $true
}
finally {
    # Après Ctrl+C, les tests ferment d'abord leur PostgreSQL temporaire.
    foreach ($programme in $EnCours) {
        if (-not $programme.Processus.WaitForExit(15000)) { $programme.Processus.Kill() }
    }
    if ($termine -and -not ($Bilan | Where-Object Etat -eq 'échoué')) {
        Remove-Item -LiteralPath $Travail -Recurse -Force -ErrorAction SilentlyContinue
    }
}

$compte = { param($etat) @($Bilan | Where-Object Etat -eq $etat).Count }
$echecs = & $compte 'échoué'
$duree = [int]((Get-Date) - $Debut).TotalSeconds
Write-Host "`nBilan : $(& $compte 'réussi') réussis, $echecs échoués, $(& $compte 'non exécuté') non exécutés en $duree s"
if ($echecs) {
    Write-Host "Journaux des tests : $Travail" -ForegroundColor DarkGray
    exit 1
}
exit 0
