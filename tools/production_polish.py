from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
index = root / 'index.html'
s = index.read_text(encoding='utf-8')

marker = '<!-- production-polish:v1 -->'
if marker not in s:
    old_title = '<title>AMBERES · Una respiración en 16 tiempos · V2.12</title>'
    new_head = marker + '''<title>AMBERES · Una respiración en 16 tiempos | Begoña Arlin</title><meta name="description" content="Valencia Elemental · Begoña Arlin · 2026. Recorrido digital de la selección expuesta en Amberes: una respiración en 16 tiempos y la lectura completa de las 32 obras."/><meta name="author" content="Begoña Arlin"/><meta name="robots" content="index,follow,max-image-preview:large"/><link rel="canonical" href="https://valenciaelemental.begonaarlin.art/"/><link rel="icon" href="favicon.svg" type="image/svg+xml"/><link rel="apple-touch-icon" href="icon-180.png" sizes="180x180"/><link rel="manifest" href="site.webmanifest"/><meta property="og:type" content="website"/><meta property="og:locale" content="es_ES"/><meta property="og:site_name" content="Valencia Elemental · Begoña Arlin"/><meta property="og:title" content="AMBERES · Una respiración en 16 tiempos"/><meta property="og:description" content="Valencia Elemental · Begoña Arlin · 2026. Una exposición entendida como una sola respiración en 16 tiempos."/><meta property="og:url" content="https://valenciaelemental.begonaarlin.art/"/><meta property="og:image" content="https://valenciaelemental.begonaarlin.art/assets/hero.webp"/><meta property="og:image:alt" content="Valencia Elemental · Begoña Arlin · Amberes 2026"/><meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="AMBERES · Una respiración en 16 tiempos"/><meta name="twitter:description" content="Valencia Elemental · Begoña Arlin · 2026."/><meta name="twitter:image" content="https://valenciaelemental.begonaarlin.art/assets/hero.webp"/>'''
    if old_title not in s:
        raise SystemExit('Expected V2.12 title was not found; refusing to patch an unknown document.')
    s = s.replace(old_title, new_head, 1)

    css_needle = 'button,summary{font:inherit}'
    css_replacement = '''button,summary{font:inherit}.skip-link{position:absolute;left:12px;top:12px;z-index:200;transform:translateY(-180%);padding:12px 16px;background:var(--deep);color:#fff;border:1px solid var(--accent);font-size:12px;letter-spacing:.06em}.skip-link:focus{transform:translateY(0)}#contenido:focus{outline:none}'''
    if css_needle not in s:
        raise SystemExit('Expected CSS insertion point was not found.')
    s = s.replace(css_needle, css_replacement, 1)

    mobile_old = '.mobile-nav-trigger{display:block;justify-self:end;font-size:22px;font-weight:600;line-height:1;padding:8px;color:var(--burgundy);border:0;background:transparent}'
    mobile_new = '.mobile-nav-trigger{display:flex;align-items:center;justify-content:center;justify-self:end;min-width:44px;min-height:44px;font-size:22px;font-weight:600;line-height:1;padding:8px;color:var(--burgundy);border:0;background:transparent}'
    if mobile_old not in s:
        raise SystemExit('Expected mobile navigation rule was not found.')
    s = s.replace(mobile_old, mobile_new, 1)

    s = s.replace('<body>', '<body><a class="skip-link" href="#contenido">Saltar al contenido</a>', 1)
    s = s.replace('<section class="v21-manifesto">', '<main id="contenido" tabindex="-1"><section class="v21-manifesto">', 1)
    s = s.replace('<footer class="footer">', '</main><footer class="footer">', 1)
    index.write_text(s, encoding='utf-8')

required = {
    'professional title': '<title>AMBERES · Una respiración en 16 tiempos | Begoña Arlin</title>',
    'canonical': 'rel="canonical" href="https://valenciaelemental.begonaarlin.art/"',
    'favicon': 'favicon.svg',
    'manifest': 'site.webmanifest',
    'skip link': 'class="skip-link"',
    'main landmark': '<main id="contenido"',
    'touch target': 'min-width:44px',
}
for name, needle in required.items():
    if needle not in s:
        raise SystemExit(f'Quality check failed: {name}')
for filename in ('favicon.svg','icon-180.png','icon-192.png','icon-512.png','site.webmanifest','robots.txt','sitemap.xml','README.md','404.html'):
    if not (root / filename).exists():
        raise SystemExit(f'Quality check failed: missing {filename}')
print('Production polish v1 applied and verified.')
