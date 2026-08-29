from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
html = (root / 'index.html').read_text(encoding='utf-8')
errors = []

def require(label, condition):
    if not condition:
        errors.append(label)

require('professional document title', '<title>AMBERES · Una respiración en 16 tiempos | Begoña Arlin</title>' in html)
require('meta description', 'name="description"' in html)
require('canonical production URL', 'rel="canonical" href="https://valenciaelemental.begonaarlin.art/"' in html)
require('favicon', 'rel="icon" href="favicon.svg"' in html)
require('Apple touch icon', 'rel="apple-touch-icon" href="icon-180.png"' in html)
require('web manifest', 'rel="manifest" href="site.webmanifest"' in html)
require('Open Graph title', 'property="og:title"' in html)
require('Open Graph production URL', 'property="og:url" content="https://valenciaelemental.begonaarlin.art/"' in html)
require('Twitter card', 'name="twitter:card" content="summary_large_image"' in html)
require('skip link', 'class="skip-link" href="#contenido"' in html)
require('main landmark', '<main id="contenido"' in html and '</main>' in html)
require('mobile 44px touch target', 'min-width:44px' in html and 'min-height:44px' in html)
require('reduced motion support', 'prefers-reduced-motion:reduce' in html)
require('CNAME', (root / 'CNAME').read_text(encoding='utf-8').strip() == 'valenciaelemental.begonaarlin.art')

for i in range(1, 17):
    anchor = f'id="tiempo-{i:02d}"'
    require(f'unique QR destination tiempo-{i:02d}', html.count(anchor) == 1)

for filename in ('favicon.svg','icon-180.png','icon-192.png','icon-512.png','site.webmanifest','robots.txt','sitemap.xml','README.md','404.html'):
    require(f'required file {filename}', (root / filename).is_file())

assets = sorted((root / 'assets').glob('*.webp'))
require('33 optimized WEBP assets', len(assets) == 33)

try:
    manifest = json.loads((root / 'site.webmanifest').read_text(encoding='utf-8'))
    require('manifest name', manifest.get('name') == 'Valencia Elemental · Begoña Arlin')
    require('manifest 192 icon', any(i.get('sizes') == '192x192' for i in manifest.get('icons', [])))
    require('manifest 512 icon', any(i.get('sizes') == '512x512' for i in manifest.get('icons', [])))
except Exception as exc:
    errors.append(f'valid site.webmanifest JSON ({exc})')

if errors:
    print('SITE QUALITY CHECK FAILED')
    for error in errors:
        print(f'- {error}')
    sys.exit(1)

print('SITE QUALITY CHECK PASSED')
print('16/16 QR fragment destinations present')
print('33/33 optimized WEBP assets present')
print('Production metadata, accessibility hooks and identity assets present')
