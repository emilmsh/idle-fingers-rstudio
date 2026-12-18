# Publiserer Idle Fingers (RStudio) til Open VSX (Positron) og Visual Studio Marketplace (VS Code).
# Kjør selv i PowerShell fra denne mappa:  .\publiser.ps1
# Tilgangsnøklene skrives inn her og lagres ikke noe sted.

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$pkg = Get-Content package.json -Raw | ConvertFrom-Json
if ($pkg.publisher -eq "UTGIVER") { throw "Sett publisher i package.json først." }
$vsix = "$($pkg.name)-$($pkg.version).vsix"

Write-Host "Pakker $vsix ..."
npx --yes @vscode/vsce@latest package --no-dependencies --out $vsix

Write-Host "`n1) Open VSX (Positron)"
$ovsx = Read-Host "Lim inn Open VSX-tilgangsnøkkel (tom = hopp over)" -AsSecureString
$ovsxTxt = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($ovsx))
if ($ovsxTxt) {
    npx --yes ovsx@latest create-namespace $pkg.publisher -p $ovsxTxt 2>$null
    npx --yes ovsx@latest publish $vsix -p $ovsxTxt
}

Write-Host "`n2) Visual Studio Marketplace (VS Code)"
$vs = Read-Host "Lim inn Azure DevOps-tilgangsnøkkel med Marketplace: Manage (tom = hopp over)" -AsSecureString
$vsTxt = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($vs))
if ($vsTxt) {
    npx --yes @vscode/vsce@latest publish --no-dependencies --packagePath $vsix -p $vsTxt
}

Write-Host "`nFerdig."
