#!/usr/bin/env sh
# Run Lighthouse against the live site (or a URL you pass). Needs Node.js 18+ and Chrome.
URL="${1:-https://prafullj0shi.github.io/interactup-reimagine/}"
# Pass .../immersion.html as the first argument to measure the immersion page.
mkdir -p lighthouse-out
npx --yes lighthouse "$URL" --quiet --chrome-flags="--headless=new" --output=html --output=json --output-path=lighthouse-out/mobile
npx --yes lighthouse "$URL" --quiet --preset=desktop --chrome-flags="--headless=new" --output=html --output=json --output-path=lighthouse-out/desktop
echo "Reports written to lighthouse-out/"
