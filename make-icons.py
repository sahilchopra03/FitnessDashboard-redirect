# Writes the page's icon set into icons/ from V1's Phurtix Charcoal Lime logo files
# (FitnessDashboard/V1/MasterDashboard/Brand/charcoal-lime/): the supplied PNGs are COPIED unchanged, byte for byte;
# only icon-192.png is made here (a LANCZOS downscale of the 512 icon). Re-run only when those files change,
# then `node build-from-v1.js`.
#   python3 make-icons.py [path/to/FitnessDashboard]     (needs Pillow, for icon-192.png only)
#
#   favicon-32.png        browser tab + bookmarks (desktop / Android)
#   apple-touch-icon.png  iPhone / iPad home screen and Safari bookmarks & favourites (180 px, iOS rounds it);
#                         also V1's own tab icon, so it must stay byte-identical to V1's "touch" image
#   icon-192.png / -512   Android home screen (manifest.webmanifest, purpose "any")
#   icon-maskable-512.png Android adaptive icon (the supplied file already keeps the runner in the safe zone)
import os, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
repo = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'FitnessDashboard'))
src = os.path.join(repo, 'V1', 'MasterDashboard', 'Brand', 'charcoal-lime')
out = os.path.join(HERE, 'icons'); os.makedirs(out, exist_ok=True)

COPIES = (('phurtix-charcoal-lime-app-icon-180.png', 'apple-touch-icon.png'),
          ('phurtix-charcoal-lime-favicon-32.png', 'favicon-32.png'),
          ('phurtix-charcoal-lime-app-icon-512.png', 'icon-512.png'),
          ('phurtix-charcoal-lime-app-icon-maskable-512.png', 'icon-maskable-512.png'))
for from_name, to_name in COPIES:
    shutil.copyfile(os.path.join(src, from_name), os.path.join(out, to_name))
    print(to_name, os.path.getsize(os.path.join(out, to_name)))

big = Image.open(os.path.join(src, 'phurtix-charcoal-lime-app-icon-512.png')).convert('RGBA')
big.resize((192, 192), Image.LANCZOS).save(os.path.join(out, 'icon-192.png'), optimize=True)
print('icon-192.png', os.path.getsize(os.path.join(out, 'icon-192.png')))
