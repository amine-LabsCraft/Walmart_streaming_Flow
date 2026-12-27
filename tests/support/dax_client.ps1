# Sends commands to the private engine started by dax.py, and nothing else.
# Standard input: one request per line, base64 of UTF-8 text. "!text" runs a
# command; "@model" on a first line of its own, then the text, queries a model.
# "@model<tab>role<tab>account" queries it as that account sees it under that role.
# Standard output: base64 of a JSON answer.
param([Parameter(Mandatory)][string]$Dll, [Parameter(Mandatory)][int]$Port)
$ErrorActionPreference = 'Stop'
$utf8 = [Text.UTF8Encoding]::new($false)
[void][Reflection.Assembly]::LoadFrom($Dll)
Add-Type -AssemblyName System.Web.Extensions
$json = [Web.Script.Serialization.JavaScriptSerializer]::new()
$json.MaxJsonLength = [int]::MaxValue
$connection = [Microsoft.AnalysisServices.AdomdClient.AdomdConnection]::new("Data Source=127.0.0.1:$Port;Connect Timeout=20")

function Read-Tables($text, $connection) {
    $command = $connection.CreateCommand()
    $command.CommandTimeout = 120
    $command.CommandText = $text
    $reader = $command.ExecuteReader()
    $tables = [Collections.ArrayList]::new()
    try {
        do {
            $rows = [Collections.ArrayList]::new()
            while ($reader.Read()) {
                $row = [object[]]::new($reader.FieldCount)
                for ($i = 0; $i -lt $row.Length; $i++) {
                    $value = $reader.GetValue($i)
                    if ($value -is [DBNull]) { $value = $null }
                    elseif ($value -is [DateTime]) { $value = $value.ToString('s') }
                    $row[$i] = $value
                }
                [void]$rows.Add($row)
            }
            [void]$tables.Add($rows)
        } while ($reader.NextResult())
    } finally { $reader.Close() }
    , $tables
}

function Open-As($model, $role, $account) {
    $user = [Security.SecurityElement]::Escape($account)
    $identity = "<Properties><UserName>$user</UserName><BypassAuthorization>true</BypassAuthorization><RestrictCatalog>$model</RestrictCatalog></Properties>"
    $reader = [Microsoft.AnalysisServices.AdomdClient.AdomdConnection]::new(
        "Data Source=127.0.0.1:$Port;Connect Timeout=20;Catalog=$model;Authentication Scheme=ActAs;Ext Auth Info='$identity';Roles=$role")
    $reader.Open()
    $reader
}

function Get-Answer($text) {
    if ($connection.State -ne 'Open') { $connection.Open() }
    if ($text.StartsWith('!')) {
        $command = $connection.CreateCommand()
        $command.CommandTimeout = 120
        $command.CommandText = $text.Substring(1)
        [void]$command.ExecuteNonQuery()
        return $json.Serialize(@{ ok = $true })
    }
    $target, $query = $text.Substring(1) -split "`n", 2
    $model, $role, $account = $target -split "`t"
    if ($role) {
        $reader = Open-As $model $role $account
        try { return $json.Serialize(@{ ok = $true; tables = (Read-Tables $query $reader) }) }
        finally { $reader.Close() }
    }
    $connection.ChangeDatabase($model)
    $json.Serialize(@{ ok = $true; tables = (Read-Tables $query $connection) })
}

while ($null -ne ($line = [Console]::In.ReadLine())) {
    $text = $utf8.GetString([Convert]::FromBase64String($line))
    # A dropped connection is reopened once: every request gives the same result when repeated.
    foreach ($attempt in 1, 2) {
        try { $answer = Get-Answer $text; break }
        catch {
            $cause = $_.Exception
            while ($cause.InnerException -and $cause -isnot [Microsoft.AnalysisServices.AdomdClient.AdomdException]) {
                $cause = $cause.InnerException
            }
            $answer = $json.Serialize(@{ ok = $false; error = $cause.Message })
            if ($cause -isnot [Microsoft.AnalysisServices.AdomdClient.AdomdConnectionException]) { break }
            try { $connection.Close() } catch { }
        }
    }
    [Console]::Out.WriteLine([Convert]::ToBase64String($utf8.GetBytes($answer)))
}
$connection.Close()
