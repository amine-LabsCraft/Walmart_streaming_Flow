<#
.SYNOPSIS
    Indique aux alertes ce qui est attendu pendant cette session, puis se termine.

.DESCRIPTION
    Par défaut, rien n'est attendu d'Order Pulse : le terminal 2 peut rester fermé sans alerte.
    Ce script écrit un petit fichier local, airflow/monitoring/runtime/session.json. Il ne
    démarre et n'arrête rien. Chaque déclaration finit seule après la durée choisie.

.PARAMETER Action
    Etat (par défaut), Attendre, Liberer, Pause ou Reprendre.

.PARAMETER Minutes
    Durée de Attendre (240 par défaut) ou de Pause (60 par défaut), 720 au maximum.

.EXAMPLE
    .\scripts\session-alertes.ps1

.EXAMPLE
    .\scripts\session-alertes.ps1 Attendre -Minutes 120

.EXAMPLE
    .\scripts\session-alertes.ps1 Pause -Minutes 30
#>
[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [ValidateSet('Etat', 'Attendre', 'Liberer', 'Pause', 'Reprendre')][string]$Action = 'Etat',
    [ValidateRange(1, 720)][int]$Minutes
)

$ErrorActionPreference = 'Stop'
if ($Minutes -and $Action -notin 'Attendre', 'Pause') { throw '-Minutes demande Attendre ou Pause.' }
$Fichier = Join-Path (Split-Path -Parent $PSScriptRoot) 'airflow\monitoring\runtime\session.json'
$Maintenant = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds()

# Secondes depuis 1970 ; 0 signifie « non ». L'exporter lit ces trois noms.
$Session = [ordered]@{ order_pulse_expected_since = 0; order_pulse_expected_until = 0; notifications_paused_until = 0 }
if (Test-Path -LiteralPath $Fichier) {
    try {
        $lu = [IO.File]::ReadAllText($Fichier) | ConvertFrom-Json
        foreach ($nom in @($Session.Keys)) { $Session[$nom] = [long]$lu.$nom }
    }
    catch { Write-Warning 'Le fichier de session était illisible. Il repart de zéro.' }
}

function Get-Duree([int]$Defaut) { if ($Minutes) { return $Minutes } else { return $Defaut } }
switch ($Action) {
    'Attendre' {
        # Une prolongation ne rouvre pas la période de démarrage.
        if ($Session.order_pulse_expected_until -le $Maintenant) { $Session.order_pulse_expected_since = $Maintenant }
        $Session.order_pulse_expected_until = $Maintenant + 60 * (Get-Duree 240)
    }
    'Liberer' { $Session.order_pulse_expected_since = $Session.order_pulse_expected_until = 0 }
    'Pause' { $Session.notifications_paused_until = $Maintenant + 60 * (Get-Duree 60) }
    'Reprendre' { $Session.notifications_paused_until = 0 }
}
if ($Action -ne 'Etat') {
    # Écriture puis remplacement : l'exporter ne lit jamais un fichier à moitié écrit.
    $provisoire = [IO.Path]::ChangeExtension($Fichier, '.tmp')
    [IO.File]::WriteAllText($provisoire, ($Session | ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
    Move-Item -LiteralPath $provisoire -Destination $Fichier -Force
}

function Get-Heure([long]$Secondes) { return [DateTimeOffset]::FromUnixTimeSeconds($Secondes).LocalDateTime.ToString('dd/MM/yyyy HH:mm') }
if ($Session.order_pulse_expected_until -gt $Maintenant) {
    Write-Host "Order Pulse : attendu jusqu'au $(Get-Heure $Session.order_pulse_expected_until). Une alerte part s'il ne répond plus."
}
else { Write-Host 'Order Pulse : non attendu. Le terminal 2 peut rester fermé.' }
if ($Session.notifications_paused_until -gt $Maintenant) {
    Write-Host "Notifications : en pause jusqu'au $(Get-Heure $Session.notifications_paused_until)."
}
else { Write-Host 'Notifications : actives, si l''envoi est configuré.' }
if ($Action -ne 'Etat') { Write-Host 'Pris en compte en moins d''une minute si la supervision est démarrée.' }
