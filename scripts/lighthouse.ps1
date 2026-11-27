# Run Lighthouse against the live site (or a URL you pass) on Windows.
# Needs Node.js 18+ and Google Chrome.  Usage:  .\scripts\lighthouse.ps1 [url]
param([string]$Url = "https://prafullj0shi.github.io/interactup-reimagine/")
New-Item -ItemType Directory -Force -Path "lighthouse-out" | Out-Null
npx --yes lighthouse $Url --quiet --chrome-flags="--headless=new" --output=html --output=json --output-path="lighthouse-out/mobile"
npx --yes lighthouse $Url --quiet --preset=desktop --chrome-flags="--headless=new" --output=html --output=json --output-path="lighthouse-out/desktop"
Write-Host "Reports written to lighthouse-out\"
