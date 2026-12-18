"""Pakker temaet som .vsix uten vsce. Kjør: python lag_vsix.py  (fra denne mappa).
Installer etterpå: positron --install-extension idle-fingers-rstudio-1.0.0.vsix
"""
import json
import zipfile
from pathlib import Path

mappe = Path(__file__).parent
pkg = json.loads((mappe / "package.json").read_text(encoding="utf-8"))
navn, versjon, utgiver = pkg["name"], pkg["version"], pkg["publisher"]
ut = mappe / f"{navn}-{versjon}.vsix"

manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="{navn}" Version="{versjon}" Publisher="{utgiver}" />
    <DisplayName>{pkg["displayName"]}</DisplayName>
    <Description xml:space="preserve">{pkg["description"]}</Description>
    <Categories>Themes</Categories>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{pkg["engines"]["vscode"]}" />
    </Properties>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code" /></Installation>
  <Dependencies />
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />
  </Assets>
</PackageManifest>
"""
typer = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json" />
  <Default Extension=".vsixmanifest" ContentType="text/xml" />
</Types>
"""
with zipfile.ZipFile(ut, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("extension.vsixmanifest", manifest)
    z.writestr("[Content_Types].xml", typer)
    z.write(mappe / "package.json", "extension/package.json")
    for f in (mappe / "themes").glob("*.json"):
        z.write(f, f"extension/themes/{f.name}")
print(ut)
