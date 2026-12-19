#!/usr/bin/env python3
"""
Nemere weboldal – nyelvi oldalak és SEO-fájlok generálása.

  python3 tools/build.py          # tesztüzem: noindex marad (nemereapartmans.eu)
  python3 tools/build.py --live   # éles: indexelhető (nemereapartmans.com)

Forrás: tools/template.html (magyar szöveg + data-i18n kulcsok) és assets/js/i18n.js.
Kimenet: index.html (HU), en/index.html, de/index.html, sitemap.xml, robots.txt.
A jogi oldalakhoz (impresszum, ászf, adatkezelés) a legal_build.py tartozik.
"""
import json, os, re, subprocess, sys, datetime, hashlib
from bs4 import BeautifulSoup
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.nemereapartmans.com'          # végleges domain
LIVE = '--live' in sys.argv
LANGS = {'hu': '/', 'en': '/en/', 'de': '/de/'}
OG_LOCALE = {'hu': 'hu_HU', 'en': 'en_GB', 'de': 'de_DE'}

I18N = json.loads(subprocess.check_output(
    ['node', '-e', "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.NEMERE_I18N))",
     os.path.join(ROOT, 'assets/js/i18n.js')]))

SAME_AS = ['https://www.facebook.com/nemereapartmans/', 'https://www.instagram.com/nemereapartmans',
           'https://www.tiktok.com/@nemereapartmans', 'https://www.linkedin.com/company/nemereapartmans']
AMENITIES = {
    'hu': ['Jacuzzi', 'Szauna', 'Fedett terasz', 'Kert', 'Grillező és bogrács', 'Pingpong és csocsó', 'Gyerekbarát', 'Kisállat hozható'],
    'en': ['Jacuzzi', 'Sauna', 'Covered terrace', 'Garden', 'Barbecue', 'Table tennis and table football', 'Family friendly', 'Pets allowed'],
    'de': ['Whirlpool', 'Sauna', 'Überdachte Terrasse', 'Garten', 'Grill', 'Tischtennis und Tischfußball', 'Familienfreundlich', 'Haustiere erlaubt'],
}


def t(lang, key):
    return I18N[lang].get(key) or I18N['hu'].get(key, '')


def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def seo_head(lang):
    url = SITE + LANGS[lang]
    title, desc = t(lang, 'meta_title'), t(lang, 'meta_desc')
    ld = {
        '@context': 'https://schema.org', '@type': 'LodgingBusiness', '@id': SITE + '/#szallas',
        'name': 'Nemere Apartmanház', 'alternateName': ['Nemere Apartments', 'Nemere Apartmanhaus'],
        'url': url, 'description': desc, 'inLanguage': lang,
        'image': [SITE + '/assets/img/hero-l.jpg'],
        'telephone': '+36702587981', 'email': 'kenese@nemereapartmans.hu',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Széchenyi István u. 28.', 'addressLocality': 'Balatonkenese',
                    'postalCode': '8174', 'addressRegion': 'Veszprém', 'addressCountry': 'HU'},
        'checkinTime': '14:00', 'checkoutTime': '10:00', 'numberOfRooms': 5, 'petsAllowed': True,
        'currenciesAccepted': 'HUF', 'paymentAccepted': 'Cash, Credit Card, Bank transfer, SZÉP card',
        'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': a, 'value': True} for a in AMENITIES[lang]],
        'sameAs': SAME_AS,
    }
    alt = '\n'.join('<link rel="alternate" hreflang="%s" href="%s">' % (l, SITE + p) for l, p in LANGS.items())
    return '\n'.join([
        '<title>%s</title>' % esc(title),
        '<meta name="description" content="%s">' % esc(desc),
        '<meta name="theme-color" content="#0c1733">',
        '' if LIVE else '<!-- TESZTÜZEM: élesítéskor: python3 tools/build.py --live -->\n<meta name="robots" content="noindex, nofollow">',
        '<link rel="canonical" href="%s">' % url,
        alt,
        '<link rel="alternate" hreflang="x-default" href="%s/">' % SITE,
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Nemere Apartmanház">',
        '<meta property="og:locale" content="%s">' % OG_LOCALE[lang],
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(desc),
        '<meta property="og:image" content="%s/assets/img/hero-l.jpg">' % SITE,
        '<meta property="og:image:width" content="1800">',
        '<meta property="og:image:height" content="1200">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False),
    ]).replace('\n\n', '\n')


def build_page(lang, template):
    soup = BeautifulSoup(template, 'html.parser')
    soup.html['lang'] = lang
    for el in soup.select('[data-i18n]'):
        el.string = t(lang, el['data-i18n'])
    for el in soup.select('[data-i18n-aria]'):
        el['aria-label'] = t(lang, el['data-i18n-aria'])
    for el in soup.select('[data-i18n-html]'):
        el.clear()
        frag = BeautifulSoup(t(lang, el['data-i18n-html']), 'html.parser')
        for node in list(frag.contents):
            el.append(node)
    # képméretek a HTML-ben (a böngésző előre lefoglalja a helyet, nem ugrik a tartalom)
    for img in soup.find_all('img'):
        src = img.get('src', '')
        if src.startswith('assets/img/') and not img.get('width'):
            try:
                with Image.open(os.path.join(ROOT, src)) as im:
                    img['width'], img['height'] = str(im.width), str(im.height)
            except OSError:
                pass
    for a in soup.select('.lang a'):
        if a['data-lang'] == lang:
            a['aria-current'] = 'page'
    html = str(soup)
    html = html.replace('<!--SEO-->', seo_head(lang))
    # gyökér-abszolút útvonalak, hogy a /en/ és /de/ alól is működjön
    html = re.sub(r'(src|srcset|href|data-full)="(assets/|impresszum\.html|aszf\.html|adatkezeles\.html)', r'\1="/\2', html)
    return bust(html)


def bust(html):
    """Verziózott CSS/JS: módosítás után a böngészők biztosan az új fájlt töltik le."""
    def ver(m):
        attr, slash, rel = m.group(1), m.group(2), m.group(3)
        with open(os.path.join(ROOT, rel), 'rb') as f:
            h = hashlib.md5(f.read()).hexdigest()[:8]
        return '%s="%s%s?v=%s"' % (attr, slash, rel, h)
    return re.sub(r'(src|href)="(/?)(assets/(?:css|js)/[^"?]+)"', ver, html)


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)


def main():
    template = open(os.path.join(ROOT, 'tools/template.html'), encoding='utf-8').read()
    for lang, p in LANGS.items():
        write(p.strip('/') + ('/' if p != '/' else '') + 'index.html', build_page(lang, template))
    today = datetime.date.today().isoformat()
    alt = ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, SITE + p) for l, p in LANGS.items())
    urls = ['<url><loc>%s</loc><lastmod>%s</lastmod>%s</url>' % (SITE + p, today, alt) for p in LANGS.values()]
    urls += ['<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>' % (SITE, f, today)
             for f in ('impresszum.html', 'aszf.html', 'adatkezeles.html')]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + '\n'.join(urls) + '\n</urlset>\n')
    write('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    print('kész:', 'ÉLES' if LIVE else 'tesztüzem (noindex)', '|', ', '.join(LANGS))


if __name__ == '__main__':
    main()
