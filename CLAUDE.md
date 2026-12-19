# FitnessDashboard-redirect

A **permanent URL** for ~100-200 users: a static `index.html` on GitHub Pages that links to the V1 Apps Script app, so a deployment URL
change never changes what users were given. Live: `https://sahilchopra03.github.io/FitnessDashboard-redirect/` (repo `sahilchopra03/FitnessDashboard-redirect`,
public, Pages from `main` `/`; rebuilds ~1 min after a push, browsers may cache 10 min — accepted, staying on GitHub Pages).

## The page is generated — never hand-edit or full-Read `index.html` (~130 KB, long base64 lines)
`node build-from-v1.js` runs V1's real `doGet()` (from `../FitnessDashboard`) and writes `index.html` and `manifest.webmanifest`: an exact copy of
the V1 homepage plus title, icon tags and the two role links to `BASE_URL`. Rebuild when the V1 homepage changes or the deployment URL changes
(`BASE_URL`, top of the script).

## Icons (`icons/`)
`make-icons.py` (needs Pillow, only for `icon-192.png`) COPIES V1's supplied Phurtix Charcoal Lime icon files
(`V1/MasterDashboard/Brand/charcoal-lime/`) byte for byte and downsizes the 512 icon to 192; icon URLs carry a content hash.
The build refuses to run if `apple-touch-icon.png` differs from V1's icon: then re-run `make-icons.py`.
**Never rename or move `icons/apple-touch-icon.png`:** V1's tab icon is that file's Pages URL (`BRAND_ICON_URL`, Utils.gs), so pushing a new one
changes V1's icon too, with no Apps Script release.

## Deploy (owner's go-ahead: it is public)
```bash
cd /Users/sahilchopra0003/Projects/FitnessDashboard-redirect
node build-from-v1.js && git add -A && git commit -m "Rebuild from the V1 homepage" && git push
curl -s https://sahilchopra03.github.io/FitnessDashboard-redirect/ | grep -o 'href="https://script[^"]*"'
```
