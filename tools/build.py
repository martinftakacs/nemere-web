#!/usr/bin/env python3
"""
Nemere weboldal – nyelvi oldalak és SEO-fájlok generálása.

  python3 tools/build.py          # tesztüzem: noindex marad (nemereapartmans.eu)
  python3 tools/build.py --live   # éles: indexelhető (nemereapartmans.com)

Forrás: tools/template.html (magyar szöveg + data-i18n kulcsok) és assets/js/i18n.js.
Kimenet: főoldal, apartmanok és csoportok aloldal mindhárom nyelven, sitemap.xml, robots.txt.
A jogi oldalakhoz (impresszum, ászf, adatkezelés) a legal_build.py tartozik.
"""
import json, os, re, subprocess, sys, datetime, hashlib
from bs4 import BeautifulSoup
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.nemereapartmans.com'          # végleges domain
LIVE = '--live' in sys.argv or 'nemereapartmans.com' in open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'CNAME')).read()   # élesben (.com) magától indexelhető
LANGS = {'hu': '/', 'en': '/en/', 'de': '/de/'}
PATHS = {   # oldaltípus -> nyelv -> útvonal
    'home': LANGS,
    'apts': {'hu': '/apartmanok/', 'en': '/en/apartments/', 'de': '/de/apartments/'},
    'grp': {'hu': '/csoportoknak/', 'en': '/en/groups/', 'de': '/de/gruppen/'},
    'guest': {'hu': '/vendeg/', 'en': '/en/guests/', 'de': '/de/gaeste/'},
}
OLD_SITE = 'https://sites.google.com/view/nemere'   # a régi (Google Sites) weboldal címe; ha megvan, a láblécben megjelenik a „Régi weboldalunk” link
OG_LOCALE = {'hu': 'hu_HU', 'en': 'en_GB', 'de': 'de_DE'}

def _node(file, var):
    return json.loads(subprocess.check_output(
        ['node', '-e', "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window[process.argv[2]]))",
         os.path.join(ROOT, file), var]))


I18N = _node('assets/js/i18n.js', 'NEMERE_I18N')
APTS = _node('assets/js/data.js', 'NEMERE_APTS')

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


def price_range(lang):
    lo = '{:,}'.format(min(a['priceFrom'] for a in APTS))
    return {'hu': '%s Ft-tól / éj' % lo.replace(',', ' '), 'en': 'From %s HUF per night' % lo,
            'de': 'Ab %s HUF pro Nacht' % lo.replace(',', '.')}[lang]


def seo_head(lang, kind='home'):
    url = SITE + PATHS[kind][lang]
    title, desc = {'home': ('meta_title', 'meta_desc'), 'apts': ('aptsp_title', 'aptsp_desc'), 'grp': ('grpp_title', 'grpp_desc'),
                   'guest': ('gst_title', 'gst_desc')}[kind]
    title, desc = t(lang, title), t(lang, desc)
    ld = {
        '@context': 'https://schema.org', '@type': 'LodgingBusiness', '@id': SITE + '/#szallas',
        'name': 'Nemere Apartmanház', 'alternateName': ['Nemere Apartments', 'Nemere Apartmanhaus'],
        'url': url, 'description': desc, 'inLanguage': lang,
        'image': [SITE + '/assets/img/hero-l.jpg'],
        'telephone': '+36702587981', 'email': 'kenese@nemereapartmans.hu',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Széchenyi István u. 28.', 'addressLocality': 'Balatonkenese',
                    'postalCode': '8174', 'addressRegion': 'Veszprém', 'addressCountry': 'HU'},
        'checkinTime': '14:00', 'checkoutTime': '10:00', 'numberOfRooms': 5, 'priceRange': price_range(lang), 'petsAllowed': True,
        'currenciesAccepted': 'HUF', 'paymentAccepted': 'Cash, Credit Card, Bank transfer, SZÉP card',
        'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': a, 'value': True} for a in AMENITIES[lang]],
        'sameAs': SAME_AS,
    }
    if kind != 'home':
        crumbs = {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t(lang, 'back_home'), 'item': SITE + LANGS[lang]},
            {'@type': 'ListItem', 'position': 2, 'name': title.split(' | ')[0], 'item': url}]}
        ld = {'@context': 'https://schema.org', '@graph': [crumbs]}
        if kind == 'apts':
            for a in APTS:
                ld['@graph'].append({
                    '@type': 'Apartment', 'name': a['name'][lang], 'description': a['text'][lang], 'url': url + '#' + a['id'],
                    'numberOfRooms': a['bedrooms'], 'image': SITE + photo(a, 0, 'l'),
                    'occupancy': {'@type': 'QuantitativeValue', 'maxValue': sum(int(x) for x in re.findall(r'\d+', a['guests']))},
                    'containedInPlace': {'@id': SITE + '/#szallas'}})
    alt = '\n'.join('<link rel="alternate" hreflang="%s" href="%s">' % (l, SITE + p) for l, p in PATHS[kind].items())
    return '\n'.join([
        '<title>%s</title>' % esc(title),
        '<meta name="description" content="%s">' % esc(desc),
        '<meta name="theme-color" content="#0c1733">',
        '' if LIVE else '<!-- TESZTÜZEM: élesítéskor: python3 tools/build.py --live -->\n<meta name="robots" content="noindex, nofollow">',
        '<link rel="canonical" href="%s">' % url,
        alt,
        '<link rel="alternate" hreflang="x-default" href="%s">' % (SITE + PATHS[kind]['hu']),
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Nemere Apartmanház">',
        '<meta property="og:locale" content="%s">' % OG_LOCALE[lang],
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(desc),
        '<meta property="og:image" content="%s/assets/img/og-1200x630.jpg">' % SITE,
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False),
    ]).replace('\n\n', '\n')


def photo(a, i, size):
    return '/assets/img/%s-%02d-%s.webp' % (a['letter'].lower(), i + 1, size)


def apts_main(lang):
    home = LANGS[lang]
    stories = ''.join(
        '<li><a href="#%s"><span class="story-img"><img src="%s" alt="%s" width="600" height="400" loading="eager"></span>'
        '<span class="story-name">%s</span><span class="story-guests">%s %s</span></a></li>'
        % (a['id'], photo(a, 0, 's'), a['name'][lang], a['name'][lang], a['guests'], t(lang, 'guests')) for a in APTS)
    out = ['<section class="sub-hero"><div class="wrap">',
           '<nav class="crumbs" aria-label="breadcrumb"><a href="%s">%s</a><span aria-hidden="true">/</span><span>%s</span></nav>' % (home, t(lang, 'back_home'), t(lang, 'nav_apts')),
           '<p class="kicker">%s</p><h1>%s</h1><p class="sec-lead">%s %s</p>' % (t(lang, 'apts_kicker'), t(lang, 'apts_title'), t(lang, 'apts_lead'), t(lang, 'aptsp_lead')),
           '<ul class="stories">%s</ul></div></section>' % stories]
    for n, a in enumerate(APTS):
        welcome = ', '.join(t(lang, 'tag_' + k) for k in ('baby', 'dog', 'cat') if a.get(k)) or t(lang, 'tag_none')
        rows = [(t(lang, 'dlg_bedrooms'), a['bedrooms']), (t(lang, 'dlg_beds'), a['beds'][lang]),
                (t(lang, 'spec_floor'), t(lang, 'floor_' + a['floor'])), (t(lang, 'spec_entrance'), t(lang, 'entrance_' + a['entrance'])),
                (t(lang, 'spec_kitchen'), t(lang, 'kitchen_' + a['kitchen'])), (t(lang, 'dlg_welcome'), welcome)]
        specs = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
        loc = {'hu': 'hu-HU', 'en': 'en-GB', 'de': 'de-DE'}[lang]
        num = '{:,}'.format(a['priceFrom']).replace(',', '\u00a0' if lang != 'en' else ',')
        specs += '<div><dt>%s</dt><dd data-price="%s">%s Ft %s</dd></div>' % (t(lang, 'dlg_from'), a['priceKey'], num, t(lang, 'per_night'))
        pics = ''.join('<button type="button" data-full="%s"><img src="%s" alt="%s, %d" loading="%s"></button>'
                       % (photo(a, i, 'l'), photo(a, i, 'l'), a['name'][lang], i + 1, 'eager' if n == 0 and i < 2 else 'lazy')
                       for i in range(a['photos']))
        note = '<p class="fine">%s</p>' % a['note'][lang] if a.get('note') else ''
        out.append('<section class="apt-full" id="%s"><div class="wrap apt-full-grid">'
                   '<div class="apt-full-text"><p class="kicker">%s %s</p><h2>%s</h2><p>%s</p>%s'
                   '<dl class="dlg-specs">%s</dl><a class="btn btn-gold" href="%s#foglalas">%s</a></div>'
                   '<div class="apt-full-gallery gallery">%s</div></div></section>'
                   % (a['id'], a['guests'], t(lang, 'guests'), a['name'][lang], a['text'][lang], note, specs, home, t(lang, 'dlg_cta'), pics))
    return ''.join(out)


GRP_PICS = [('a-02', 'alt_grp1'), ('b-02', 'alt_grp2'), ('img-1224', 'alt_g3'), ('img-6631', 'alt_w1'),
            ('img-7710', 'alt_w3'), ('img-pingpong', 'alt_g1'), ('img-1248', 'alt_g2')]


def grp_main(lang):
    home = LANGS[lang]
    lis = ''.join('<li>%s</li>' % t(lang, 'grp_%d' % i) for i in range(1, 5))
    pics = ''.join('<button type="button" data-full="/assets/img/%s-l.webp"><img src="/assets/img/%s-l.webp" alt="%s" loading="%s"></button>'
                   % (f, f, t(lang, k), 'eager' if i < 2 else 'lazy') for i, (f, k) in enumerate(GRP_PICS))
    return ''.join([
        '<section class="sub-hero"><div class="wrap">',
        '<nav class="crumbs" aria-label="breadcrumb"><a href="%s">%s</a><span aria-hidden="true">/</span><span>%s</span></nav>' % (home, t(lang, 'back_home'), t(lang, 'nav_groups')),
        '<p class="kicker">%s</p><h1>%s</h1><p class="sec-lead">%s</p><p class="fine">%s</p></div></section>' % (t(lang, 'grp_kicker'), t(lang, 'grp_title'), t(lang, 'grp_text'), t(lang, 'grp_note')),
        '<section class="grp-page"><div class="wrap grp-page-grid"><div class="grp-page-text">',
        '<dl class="groups-facts"><div><dt>27</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>' % (t(lang, 'grp_f1'), t(lang, 'grp_f2t'), t(lang, 'grp_f2')),
        '<ul class="groups-list">%s</ul>' % lis,
        '<div class="groups-actions"><a class="btn btn-gold" id="grpMail" href="mailto:kenese@nemereapartmans.hu">%s</a>'
        '<a class="btn-line" href="tel:+36702587981">+36 70 258 7981</a></div></div>' % t(lang, 'grp_cta'),
        '<div class="grp-page-gallery gallery">%s</div></div></section>' % pics])


GUEST_RESTAURANTS = [
    {'name': 'Kenese Bistro Bringatanya', 'town': 'Balatonkenese', 'links': [('fb', 'https://www.facebook.com/kenesebistro/', 'Facebook')],
     'phones': [('phone', '+36 30 455 0598')]},
    {'name': 'Bringa Pizza Balatonkenese', 'town': 'Balatonkenese', 'links': [('fb', 'https://www.facebook.com/people/Bringa-Pizza-Balatonkenese/61590627742049/', 'Facebook')],
     'phones': [('phone', '+36 20 299 9277')]},
    {'name': 'Nike étterem', 'town': 'Balatonfűzfő', 'links': [('web', 'https://nikeétterem.hu', 'nikeétterem.hu')],
     'phones': [('mobile', '+36 20 952 1768'), ('landline', '+36 88 586 155')]}
]
NAV_LINKS = [('Google Maps', 'https://maps.app.goo.gl/N2wvhYW5vLNQtxCt8'),
             ('Waze', 'https://ul.waze.com/ul?place=ChIJFeQBcmuTaUcRgkZudwma7Rs&ll=47.03509390%2C18.11223230&navigate=yes'),
             ('Apple Maps', 'https://maps.apple.com/?address=Sz%C3%A9chenyi%20Istv%C3%A1n%20utca%2028,%208174%20Balatonkenese&ll=47.035124,18.112163&q=Nemere%20Apartmanh%C3%A1z')]
RECEPTION = '+36 70 501 2901'
REVIEW_URL = 'https://g.page/r/CYJGbncJmu0bEBM/review'
GEL_INCI = ('Aqua, Sodium Laureth Sulfate, Sodium Chloride, Cocamidopropyl Betaine, Hydrolyzed Milk Protein, Mel, Niacinamide, '
            'Coco-Glucoside, Glyceryl Oleate, Tocopherol, Hydrogenated Palm Glycerides Citrate, Glycerin, Starch Hydroxypropyltrimonium Chloride, '
            'PEG-3 Distearate, Sodium Sulfate, Propylene Glycol, Parfum, Sodium Benzoate, Potassium Sorbate, Benzoic Acid, Citric Acid, '
            'Sodium Hydroxide, CI 15510, CI 16035, CI 19140, CI 15985, CI 47005')
GEL_HU = ('víz, nátrium-laureth-szulfát, nátrium-klorid, kokamidopropil-betain, hidrolizált tejfehérje, méz, niacinamid, kókusz-glükozid, '
          'gliceril-oleát, tokoferol, hidrogénezett pálma-glicerid-citrát, glicerin, keményítő-hidroxipropil-trimónium-klorid, PEG-3-disztearát, '
          'nátrium-szulfát, propilénglikol, parfüm, nátrium-benzoát, kálium-szorbát, benzoesav, citromsav, nátrium-hidroxid, '
          'CI 15510, CI 16035, CI 19140, CI 15985, CI 47005')
G = {
    'hu': dict(title='Vendégeinknek', lead='Ezen az oldalon az apartmant foglalt, hozzánk érkező, illetve nálunk tartózkodó vendégeink számára találhatók hasznos információk.',
               call='Recepció hívása', review='Vélemény írása', nav='Irány az apartman!', nav_lead='Útvonaltervezés a 8174 Balatonkenese, Széchenyi István u. 28. címre:',
               food='Pizza és ételrendelés', web='Weboldal', mobile='Mobil', landline='Vezetékes', phone='Telefon',
               gel='Tusfürdőink leírása', gel_lead='50 ml, HDPE flakon. Tejes és mézes vagy egzotikus mangó (vagy citrusos) illattal. Gyengéden ápoló komplexszel.',
               gel_warn='Szembe ne kerüljön!', gel_ing='Összetevők', gel_resp='Felelős személy',
               review_lead='Ha jól érezted magad nálunk, egy rövid Google-értékeléssel sokat segítesz nekünk.'),
    'en': dict(title='For our guests', lead='Useful information for guests who have booked an apartment, are on their way, or are staying with us.',
               call='Call reception', review='Write a review', nav='Directions to the house', nav_lead='Get directions to Széchenyi István u. 28, 8174 Balatonkenese:',
               food='Pizza and food delivery', web='Website', mobile='Mobile', landline='Landline', phone='Phone',
               gel='About our shower gels', gel_lead='50 ml, HDPE bottle. Milk and honey or exotic mango (or citrus) scent, with a gentle care complex.',
               gel_warn='Avoid contact with eyes.', gel_ing='Ingredients', gel_resp='Responsible person',
               review_lead='If you enjoyed your stay, a short Google review helps us a lot.'),
    'de': dict(title='Für unsere Gäste', lead='Nützliche Informationen für Gäste, die ein Apartment gebucht haben, gerade anreisen oder bei uns wohnen.',
               call='Rezeption anrufen', review='Bewertung schreiben', nav='Anfahrt zum Haus', nav_lead='Route zur Adresse Széchenyi István u. 28, 8174 Balatonkenese:',
               food='Pizza und Essen bestellen', web='Website', mobile='Mobil', landline='Festnetz', phone='Telefon',
               gel='Unsere Duschgels', gel_lead='50 ml, HDPE-Flasche. Duft Milch und Honig oder exotische Mango (oder Zitrus), mit sanftem Pflegekomplex.',
               gel_warn='Kontakt mit den Augen vermeiden.', gel_ing='Inhaltsstoffe', gel_resp='Verantwortliche Person',
               review_lead='Wenn es Ihnen bei uns gefallen hat, hilft uns eine kurze Google-Bewertung sehr.'),
}


def tel(n):
    return 'tel:' + n.replace(' ', '')


def guest_main(lang):
    g, home = G[lang], LANGS[lang]
    cards = ''
    for r in GUEST_RESTAURANTS:
        rows = ''.join('<li><span>%s</span><a href="%s">%s</a></li>' % (g[k], tel(n), n) for k, n in r['phones'])
        rows += ''.join('<li><span>%s</span><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (g['web'] if k == 'web' else 'Facebook', u, lbl) for k, u, lbl in r['links'])
        cards += '<article class="gst-card"><h3>%s</h3><p class="gst-town">%s</p><ul>%s</ul></article>' % (r['name'], r['town'], rows)
    navs = ''.join('<a class="btn-out" href="%s" target="_blank" rel="noopener">%s</a>' % (esc(u), n) for n, u in NAV_LINKS)
    ing = '<p><strong>Ingredients:</strong> %s</p>' % GEL_INCI
    if lang != 'en':
        ing += '<p lang="hu"><strong>Összetevők:</strong> %s</p>' % GEL_HU
    return ''.join([
        '<section class="sub-hero"><div class="wrap">',
        '<nav class="crumbs" aria-label="breadcrumb"><a href="%s">%s</a><span aria-hidden="true">/</span><span>%s</span></nav>' % (home, t(lang, 'back_home'), g['title']),
        '<h1>%s</h1><p class="sec-lead">%s</p>' % (g['title'], g['lead']),
        '<div class="gst-actions"><a class="btn btn-gold" href="%s">%s · <span class="nowrap">%s</span></a><a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">%s</a></div>'
        % (tel(RECEPTION), g['call'], RECEPTION, REVIEW_URL, g['review']),
        '</div></section>',
        '<section class="gst"><div class="wrap">',
        '<div class="gst-block"><h2>%s</h2><div class="gst-cards">%s</div></div>' % (g['food'], cards),
        '<div class="gst-block"><h2>%s</h2><p class="gst-lead">%s</p><div class="gst-navs">%s</div></div>' % (g['nav'], g['nav_lead'], navs),
        '<div class="gst-block"><h2>%s</h2><p class="gst-lead">%s</p><p><a class="btn btn-gold" href="%s" target="_blank" rel="noopener">%s</a></p></div>' % (g['review'], g['review_lead'], REVIEW_URL, g['review']),
        '<details class="gst-block gst-gel"><summary><h2>%s</h2></summary><p>%s <strong>%s</strong></p>%s'
        '<p class="fine">%s: Dirk Rossmann GmbH, Isernhägener Str. 16, 30938 Burgwedel, Németország / Germany</p></details>'
        % (g['gel'], g['gel_lead'], g['gel_warn'], ing, g['gel_resp']),
        '</div></section>'])


# Valós vendégértékelések (frissítsd, ha változnak) – az oldalon és az llms.txt-ben is ezek jelennek meg
RATINGS_DATE = '2026-12'
RATINGS = [('Google', '4,9 / 5', 46), ('Booking.com', '9,1 / 10', 32), ('Szallas.hu', '9,7 / 10', 14)]


def ratings_html(lang):
    unit = {'hu': 'értékelés', 'en': 'reviews', 'de': 'Bewertungen'}[lang]
    items = ''.join('<span><strong>%s</strong> %s <small>(%d %s)</small></span>' % (n, sc.replace(',', '.') if lang == 'en' else sc, c, unit)
                       for n, sc, c in RATINGS)
    return '<span class="ratings-label">%s:</span> %s' % (t(lang, 'ratings_label'), items)


def llms_txt():
    r = '; '.join('%s %s (%d reviews)' % (n, sc.replace(',', '.'), c) for n, sc, c in RATINGS)
    rh = '; '.join('%s %s (%d értékelés)' % (n, sc, c) for n, sc, c in RATINGS)
    prices = '; '.join('%s from %s HUF' % (a['name']['en'], '{:,}'.format(a['priceFrom'])) for a in APTS)
    return """# Nemere Apartmanház (Nemere Apartments), Balatonkenese, Hungary

> Family-run holiday apartment house with five self-catering apartments (11 bedrooms, up to 27 guests with extra beds) in the centre of Balatonkenese, on the eastern shore of Lake Balaton, two streets from the lake. Open all year. Garden jacuzzi and Finnish sauna for guests. Book directly with the owners, with no booking-site fees.

## Key facts
- Address: Széchenyi István u. 28., 8174 Balatonkenese, Hungary
- Phone (bookings): +36 70 258 7981 · Reception for staying guests: +36 70 501 2901 · E-mail: kenese@nemereapartmans.hu
- Website: %(site)s/ (Hungarian), %(site)s/en/ (English), %(site)s/de/ (German)
- Apartments: Family Apartment (4+2, ground floor, step-free), Sailor's Apartment (4+1, ground floor), Panorama Apartment (6+2, upstairs, balcony with a lake glimpse), Friends' Apartment (4, attic), Cottage Apartment (4, separate cottage). Every apartment has its own bathroom, air conditioning, TV and Wi-Fi.
- Wellness: outdoor jacuzzi with mood lighting and music (summer evenings) and a Finnish sauna (ideal in winter).
- Garden: covered terraces with a table for each apartment, table tennis, table football, charcoal grill, two large cauldrons for outdoor cooking, enclosed garden with fairy-tale and animal figures.
- Families: cot, high chair, toys, enclosed garden. Pets: welcome in selected apartments (dogs and/or cats).
- Groups: up to 27 people all year; outside the summer season two ground-floor apartments open into one shared room for meals and evenings.
- Payment: cash, bank card, bank transfer and Hungarian SZÉP card (OTP, MBH, K&H); 20%% deposit by bank transfer, no online payment.
- Check-in from 14:00, check-out by 10:00. Parking is currently free, on the street or in the courtyard (first come, first served).\n- The jacuzzi and the sauna are currently free of charge for guests.\n- Prices per apartment per night (from, as of %(date)s): %(prices)s. Direct booking on the website or by phone, with no booking-site fees.
- Guest ratings (as of %(date)s): %(r)s.
- Nearby: beach, marina, bakery and restaurants within walking distance; Soós Hill lookout, the high loess bank and the Tatar Holes; the Balaton cycle route passes through town. Balatonalmádi, Balatonfüred and Siófok are a short drive away; Budapest is about an hour by car.

## Pages
- [Apartments with photos, beds and prices](%(site)s/apartmanok/): all five apartments in detail
- [Group stays](%(site)s/csoportoknak/): groups of up to 27 people
- [Information for guests](%(site)s/vendeg/): reception, directions, food delivery
- [Booking and availability](%(site)s/#foglalas): live availability calendar, direct booking
- [English site](%(site)s/en/) · [German site](%(site)s/de/)

## Magyarul
Családi üzemeltetésű apartmanház Balatonkenese központjában, a Balaton keleti partján, két utcányira a tótól. Öt apartman, 11 hálószoba, pótágyakkal akár 27 fő. Egész évben nyitva. Jacuzzi és finn szauna a vendégeknek. Jacuzzi és szauna jelenleg díjmentes, a parkolás ingyenes (érkezési sorrendben). Fizetés: készpénz, bankkártya, átutalás és SZÉP-kártya (OTP, MBH, K&H). Közvetlen foglalás plusz költségek nélkül: +36 70 258 7981, kenese@nemereapartmans.hu. Vendégértékelések (%(date)s): %(rh)s.
""" % {'site': SITE, 'date': RATINGS_DATE, 'r': r, 'rh': rh, 'prices': prices}


def build_page(lang, template, kind='home'):
    soup = BeautifulSoup(template, 'html.parser')
    soup.html['lang'] = lang
    if kind != 'home':
        main = soup.find('main')
        main.clear()
        main.append(BeautifulSoup({'apts': apts_main, 'grp': grp_main, 'guest': guest_main}[kind](lang), 'html.parser'))
        soup.body['class'] = 'sub'
        for sc in soup.find_all('script', src=True):
            if 'kereso' in sc['src']:
                sc.decompose()
    if lang != 'hu':   # a SZÉP-kártyás becsúszó csak a magyar oldalakon
        for el in soup.select('#szep'):
            el.decompose()
    for el in soup.select('[data-i18n]'):
        el.string = t(lang, el['data-i18n'])
    for el in soup.select('[data-i18n-alt]'):
        el['alt'] = t(lang, el['data-i18n-alt'])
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
    for el in soup.select('[data-ratings]'):
        el.clear()
        el.append(BeautifulSoup(ratings_html(lang), 'html.parser'))
    for a in soup.select('[data-page]'):
        a['href'] = PATHS[a['data-page']][lang]
    if kind != 'home':   # a fejléc és lábléc belső hivatkozásai a nyelvi főoldalra mutassanak
        for a in soup.select('header a[href^="#"], footer a[href^="#"]'):
            if not a.has_attr('data-old-site'):
                a['href'] = LANGS[lang] + ('' if a['href'] == '#top' else a['href'])
    for a in soup.select('[data-old-site]'):
        if OLD_SITE:
            a['href'] = OLD_SITE
        else:
            a.decompose()
    for a in soup.select('.lang a'):
        a['href'] = PATHS[kind][a['data-lang']]
        if a['data-lang'] == lang:
            a['aria-current'] = 'page'
    html = str(soup)
    html = html.replace('<!--SEO-->', seo_head(lang, kind))
    # gyökér-abszolút útvonalak, hogy a /en/ és /de/ alól is működjön
    html = re.sub(r'(src|srcset|href|data-full)="(assets/|impresszum\.html|aszf\.html|adatkezeles\.html|akadalymentesseg\.html)', r'\1="/\2', html)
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


# A régi (Google Sites) oldal címei, amelyeket a Google még ismer: ezekről az új oldal megfelelő részére irányítunk.
ADMIN_URL = 'https://script.google.com/macros/s/AKfycbw0feEolEdbBsa6Z7ZRmVH8iijk_2iTCgfQe1MH1vnjOnxM0wnIneteCPhtrYaTlxZjKw/exec'

OLD_REDIRECTS = {
    'apartmanház': '/', 'balatoni-apartmanjaink': '/apartmanok/', 'arak': '/apartmanok/',
    'foglaltsag': '/#foglalas', 'foglalas': '/#foglalas', 'balatonkenese': '/#kenese',
}


def redirect_page(target):
    url = SITE + target
    return ('<!DOCTYPE html>\n<html lang="hu"><head><meta charset="utf-8">'
            '<title>Nemere Apartmanház</title><meta name="robots" content="noindex">'
            '<link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=%s">'
            '<script>location.replace(%s)</script></head>'
            '<body><p><a href="%s">Nemere Apartmanház</a></p></body></html>\n' % (url, target, json.dumps(target), target))


def page_404():
    return '''<!DOCTYPE html>
<html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Az oldal nem található | Nemere Apartmanház</title><meta name="robots" content="noindex">
<link rel="icon" href="/assets/logo/n-goldd.svg" type="image/svg+xml">
<style>
@font-face{font-family:'Brygada 1918';src:url(/assets/fonts/brygada-1918-latin-wght-normal.woff2) format('woff2');font-weight:400 700}
@font-face{font-family:Jost;src:url(/assets/fonts/jost-latin-wght-normal.woff2) format('woff2');font-weight:300 700}
body{margin:0;min-height:100svh;display:flex;align-items:center;justify-content:center;background:#0c1733;color:#fff;font:400 17px/1.6 Jost,sans-serif;text-align:center;padding:24px}
img{width:220px;height:auto;margin:0 auto 28px;display:block}h1{font:400 clamp(30px,5vw,46px)/1.15 'Brygada 1918',Georgia,serif;margin:0 0 14px}
p{color:rgba(255,255,255,.75);margin:0 0 6px}a{color:#d6bd8a}nav{margin-top:26px;display:flex;gap:22px;justify-content:center;flex-wrap:wrap}
</style></head><body><main>
<img src="/assets/logo/kotel-white.svg" alt="Nemere Apartmanház Balatonkenese">
<h1>Ez az oldal nem található</h1>
<p>Lehet, hogy elköltözött: megújult a weboldalunk.</p>
<p lang="en">This page could not be found. <span lang="de">Diese Seite wurde nicht gefunden.</span></p>
<nav><a href="/">Főoldal</a><a href="/apartmanok/">Apartmanok</a><a href="/#foglalas">Foglalás</a><a href="/en/">English</a><a href="/de/">Deutsch</a></nav>
</main></body></html>
'''


def main():
    template = open(os.path.join(ROOT, 'tools/template.html'), encoding='utf-8').read()
    today = datetime.date.today().isoformat()
    urls = []
    for kind, paths in PATHS.items():
        alt = ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, SITE + p) for l, p in paths.items())
        for lang, p in paths.items():
            write(p.strip('/') + ('/' if p != '/' else '') + 'index.html', build_page(lang, template, kind))
            urls.append('<url><loc>%s</loc><lastmod>%s</lastmod>%s</url>' % (SITE + p, today, alt))
    urls += ['<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>' % (SITE, f, today)
             for f in ('impresszum.html', 'aszf.html', 'adatkezeles.html', 'akadalymentesseg.html')]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + '\n'.join(urls) + '\n</urlset>\n')
    for old, target in OLD_REDIRECTS.items():
        write(old + '/index.html', redirect_page(target))
    write('404.html', page_404())
    # Rövid cím a belső foglalóhoz: www.nemereapartmans.com/admin -> Apps Script webalkalmazás (Google-bejelentkezés + hozzáférési lista védi)
    write('admin/index.html', '<!DOCTYPE html>\n<html lang="hu"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">'
          '<title>Nemere – belső foglaló</title><meta http-equiv="refresh" content="0; url=%s"><script>location.replace(%s)</script></head>'
          '<body><p><a href="%s">Belső foglaló megnyitása</a></p></body></html>\n' % (ADMIN_URL, json.dumps(ADMIN_URL), ADMIN_URL))
    write('llms.txt', llms_txt())
    write('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    print('kész:', 'ÉLES' if LIVE else 'tesztüzem (noindex)', '|', ', '.join(LANGS))


if __name__ == '__main__':
    main()
