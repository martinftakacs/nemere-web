#!/usr/bin/env python3
"""Jogi oldalak (Impresszum, ÁSZF, Adatkezelési tájékoztató) előállítása közös fejléccel."""
import os, sys
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'

def T(x):
    return f'<mark class="todo">[{x}]</mark>'

HEAD = '''<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – Nemere Apartmanház</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="https://www.nemereapartmans.com/{fname}">
<link rel="icon" href="assets/logo/n-goldd.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon-192.png" sizes="192x192" type="image/png">
<link rel="stylesheet" href="assets/css/style.css?v={cssv}">
</head>
<body>
<header class="legal-top">
  <a href="/" aria-label="Vissza a főoldalra"><img src="assets/logo/kotel-white.svg" alt="Nemere Apartmanház Balatonkenese"></a>
  <a href="index.html">← Vissza a főoldalra</a>
</header>
<main class="legal">
<p class="kicker">Nemere Apartmanház</p>
<h1>{title}</h1>
<p class="other-lang">English and German versions will follow. Englische und deutsche Fassung folgt. The Hungarian version prevails.</p>
<div class="draft"><strong>Tervezet</strong> – a szöveg jogi átnézés alatt áll. A sárgával jelölt részek kitöltendők.</div>
'''

FOOT = '''<p><em>Hatályos: {date}{todo_date}</em></p>
</main>
<footer class="foot"><div class="wrap foot-inner">
  <nav class="foot-links"><a href="impresszum.html">Impresszum</a><a href="aszf.html">ÁSZF</a><a href="adatkezeles.html">Adatkezelési tájékoztató</a><a href="akadalymentesseg.html">Akadálymentesség</a></nav>
  <span>NTAK reg. szám: EG24094711 · © 2026 Nemere Apartmanház</span>
</div></footer>
</body>
</html>
'''

COMPANY = 'Szeráf Pannónia Kft.'
SEAT = '2900 Komárom, Igmándi út 12. 1. emelet'
REP = 'Takácsné Garai Tünde'
ADDR = '8174 Balatonkenese, Széchenyi István utca 28.'
PHONE = '+36 70 258 7981'
EMAIL = 'kenese@nemereapartmans.hu'
NTAK = 'EG24094711'
SOCIAL = '''<p class="social"><a href="https://www.facebook.com/nemereapartmans/" target="_blank" rel="noopener">Facebook</a><a href="https://www.instagram.com/nemereapartmans" target="_blank" rel="noopener">Instagram</a><a href="https://www.tiktok.com/@nemereapartmans" target="_blank" rel="noopener">TikTok</a><a href="https://www.linkedin.com/company/nemereapartmans" target="_blank" rel="noopener">LinkedIn</a></p>'''


LIVE = '--live' in sys.argv or 'nemereapartmans.com' in open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'CNAME')).read()   # élesben (.com) magától indexelhető
DESC = {
    'impresszum.html': 'A Nemere Apartmanház (Balatonkenese) üzemeltetőjének adatai: Szeráf Pannónia Kft., elérhetőségek, NTAK-regisztrációs szám.',
    'aszf.html': 'A Nemere Apartmanház foglalási és lemondási feltételei: előleg, fizetési módok, érkezés és távozás, házirend.',
    'akadalymentesseg.html': 'A Nemere Apartmanház weboldalának akadálymentességi nyilatkozata: mit teljesít az oldal, mik az ismert korlátok, és hová jelezheted, ha akadályba ütközöl.',
    'adatkezeles.html': 'Hogyan kezeli a Nemere Apartmanház a vendégek és a weboldal látogatóinak személyes adatait.',
}


def page(fname, title, body):
    robots = '' if LIVE else '<meta name="robots" content="noindex, nofollow">\n'
    import hashlib
    cssv = hashlib.md5(open(OUT + 'assets/css/style.css', 'rb').read()).hexdigest()[:8]
    html = HEAD.format(title=title, desc=DESC[fname], robots=robots, fname=fname, cssv=cssv) + body + FOOT.format(date='2026. november 1.', todo_date='')
    open(OUT + fname, 'w').write(html)


# ---------------------------------------------------------------- IMPRESSZUM
page('impresszum.html', 'Impresszum', f'''
<h2>Szolgáltató, szálláshely-üzemeltető</h2>
<dl>
  <dt>Cégnév</dt><dd>{COMPANY}</dd>
  <dt>Székhely</dt><dd>{SEAT}</dd>
  <dt>Képviseli</dt><dd>{REP}</dd>
  <dt>Cégjegyzékszám</dt><dd>Cg. 11-09-026585</dd>
  <dt>Nyilvántartó bíróság</dt><dd>Tatabányai Törvényszék Cégbírósága</dd>
  <dt>Adószám</dt><dd>25755439-2-11</dd>
  <dt>Közösségi adószám</dt><dd>HU25755439</dd>
</dl>

<h2>A szálláshely</h2>
<dl>
  <dt>Név</dt><dd>Nemere Apartmanház</dd>
  <dt>Cím</dt><dd>{ADDR}</dd>
  <dt>NTAK regisztrációs szám</dt><dd>{NTAK}</dd>
  <dt>Szálláshely típusa</dt><dd>egyéb szálláshely {T('ellenőrizendő az NTAK-regisztráció alapján')}</dd>
</dl>

<h2>Elérhetőség</h2>
<dl>
  <dt>Telefon</dt><dd><a href="tel:+36702587981">{PHONE}</a></dd>
  <dt>E-mail</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
</dl>
{SOCIAL}

<h2>Tárhelyszolgáltató</h2>
<dl>
  <dt>Név</dt><dd>GitHub, Inc. (GitHub Pages)</dd>
  <dt>Cím</dt><dd>88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA</dd>
  <dt>Weboldal</dt><dd><a href="https://github.com" target="_blank" rel="noopener">github.com</a></dd>
</dl>
<p>A foglaltsági és árinformációkat a Google Ireland Ltd. (Gordon House, Barrow Street, Dublin 4, Írország) szolgáltatásai (Google Táblázatok, Google Apps Script) szolgálják ki.</p>

<h2>Szerzői jogok</h2>
<p>A weboldalon található fényképek, logók és szövegek a {COMPANY} tulajdonát képezik, vagy azok felhasználására a {COMPANY} jogosult. Felhasználásuk előzetes írásbeli engedély nélkül nem megengedett.</p>
''')

# ---------------------------------------------------------------- ÁSZF
page('aszf.html', 'Általános Szerződési Feltételek', f'''
<h2>1. Általános rendelkezések</h2>
<p>Jelen Általános Szerződési Feltételek (a továbbiakban: ÁSZF) a {COMPANY} (székhely: {SEAT}; a továbbiakban: Szolgáltató) által üzemeltetett Nemere Apartmanház ({ADDR}; NTAK regisztrációs szám: {NTAK}) szálláshely-szolgáltatására vonatkoznak, a Szolgáltatónál közvetlenül (telefonon, e-mailben, személyesen vagy a weboldalon keresztül kért ajánlat alapján) foglalt szállásokra.</p>
<p>A foglalási portálokon (pl. Booking.com, Szallas.hu) keresztül létrejött foglalásokra elsősorban az adott portál feltételei irányadók; jelen ÁSZF ezekre annyiban terjed ki, amennyiben a portál feltételei eltérően nem rendelkeznek.</p>
<p>A jelen ÁSZF-ben nem szabályozott kérdésekben a Polgári Törvénykönyvről szóló 2013. évi V. törvény (Ptk.) és a vonatkozó jogszabályok rendelkezései az irányadók.</p>

<h2>2. A szolgáltatás</h2>
<p>A Szolgáltató öt, saját fürdőszobával rendelkező apartmant ad bérbe szálláshely-szolgáltatás keretében. Az apartmanok felszereltségét, férőhelyét és a ház közös szolgáltatásait (pl. jacuzzi, szauna, fedett terasz, grill, játékok) a weboldal ismerteti. A közös szolgáltatások elérhetősége időszakonként eltérhet. A jacuzzi és a szauna használata jelenleg promóciós időszakban díjmentes; a Szolgáltató az esetleges díj bevezetéséről a foglalás előtt tájékoztatja a Vendéget.</p>

<h2>3. A foglalás menete, a szerződés létrejötte</h2>
<p>Foglalást kizárólag 18. életévét betöltött, cselekvőképes személy tehet. Kiskorú vendég csak nagykorú kísérővel szállhat meg.</p>
<ol>
  <li>A Vendég telefonon, e-mailben vagy a weboldal ajánlatkérő funkciójával ajánlatot kér. A weboldalon megjelenő árak tájékoztató jellegűek, az ajánlatkérés önmagában nem minősül foglalásnak.</li>
  <li>A Szolgáltató a rendelkezésre állás ellenőrzése után e-mailben vagy telefonon ajánlatot, illetve foglalási visszaigazolást küld.</li>
  <li>A foglalás akkor válik véglegessé, és a szerződés akkor jön létre, amikor az előleg a Szolgáltató bankszámlájára megérkezett, vagy azt a Vendég más módon megfizette, és a Szolgáltató a foglalást visszaigazolta.</li>
</ol>

<h2>4. Árak, idegenforgalmi adó</h2>
<p>A szállás díját a visszaigazolás tartalmazza. Az árak forintban értendők, és tartalmazzák az általános forgalmi adót. A szállásdíj az idegenforgalmi adót nem tartalmazza; az idegenforgalmi adó Balatonkenese Város Önkormányzatának rendelete szerint, a jogszabályi mentességek figyelembevételével fizetendő. A weboldal árkalkulátora által mutatott végösszeg az idegenforgalmi adót is tartalmazza.</p>
<p>Kisállat elhelyezése előzetes egyeztetés alapján, az erre alkalmas apartmanokban lehetséges, külön díj nélkül. Ha a kisállat kárt okoz, a szokásosnál nagyobb szennyeződést hagy maga után, vagy a többi vendéget zavarja, a Szolgáltató a kárnak, illetve a többletköltségnek megfelelő díjat számít fel.</p>

<h2>5. Előleg, fizetés</h2>
<p>A foglalás véglegesítéséhez a Szolgáltató a szállásdíj 20%-ának megfelelő előleget kér, amelyet a visszaigazolásban megadott határidőig kell megfizetni. A fennmaradó összeg érkezéskor fizetendő.</p>
<p>Elfogadott fizetési módok: készpénz, banki átutalás, valamint a helyszínen bankkártya és SZÉP-kártya.</p>

<h2>6. Lemondás, módosítás</h2>
<p>A szálláshely-szolgáltatásra – mivel az meghatározott időpontra szól – a fogyasztó és a vállalkozás közötti szerződések részletes szabályairól szóló 45/2014. (II. 26.) Korm. rendelet szerinti 14 napos indokolás nélküli elállási jog nem vonatkozik. A lemondás feltételei:</p>
<ul>
  <li>az érkezés előtt több mint 7 nappal történő lemondás esetén a Szolgáltató a megfizetett előleget tartja meg, további díjat nem számít fel;</li>
  <li>az érkezés előtti 7 napon belül történő lemondás esetén a lemondási díj a teljes szállásdíj 50%-a;</li>
  <li>ha a Vendég a foglalást nem mondja le, és nem érkezik meg (no-show), a teljes szállásdíj (100%) fizetendő.</li>
</ul>
<p>Az időpont módosítása a rendelkezésre állás függvényében, előzetes egyeztetéssel lehetséges.</p>

<h2>7. Érkezés, távozás, bejelentkezés</h2>
<dl>
  <dt>Érkezés</dt><dd>14:00 órától</dd>
  <dt>Távozás</dt><dd>10:00 óráig</dd>
</dl>
<p>A jogszabályok értelmében a Szolgáltató köteles a Vendégek meghatározott adatait a szálláshely-kezelő szoftverben rögzíteni, ehhez bejelentkezéskor a személyazonosító okmány bemutatása szükséges. Az adatkezelés részleteit az Adatkezelési tájékoztató tartalmazza.</p>

<h2>8. Házirend</h2>
<p>A Vendégek kötelesek a házirendet betartani. Főbb pontjai:</p>
<ul>
  <li>Az épületben a dohányzás szigorúan tilos (ezt tábla is jelzi); dohányozni kizárólag az udvaron és a teraszokon lehet.</li>
  <li>Csendes pihenő: 22:00 és 07:00 óra között. Ennek megszegése, illetve a többi vendég zavarása esetén a Szolgáltató az okozott kárnak, illetve az esetleges bírságnak megfelelő díjat számít fel.</li>
  <li>A jacuzzi és a szauna használata saját felelősségre történik; gyermekek csak felnőtt felügyelete mellett használhatják. Nem rendeltetésszerű használat esetén a Szolgáltató legalább 30 000 Ft díjat számít fel (például a jacuzzi vízcseréjére); ha a kár ennél nagyobb, a tényleges kár összegét.</li>
</ul>

<h2>9. Felelősség, kártérítés</h2>
<p>A Vendég a szálláshelyen általa vagy kísérői által okozott kárért a Ptk. szabályai szerint felel. A Szolgáltató értékmegőrzést nem biztosít, készpénzt, ékszert, értékpapírt és egyéb értéktárgyat megőrzésre nem vesz át. Kérjük, hogy értéktárgyait ne hagyja őrizetlenül, és az apartmant elhagyásakor mindig zárja be. A Vendég által a szálláshelyen hagyott tárgyakért a Szolgáltató kizárólag a jogszabályban kötelezően előírt mértékben felel.</p>

<h2>10. Panaszkezelés, jogorvoslat</h2>
<p>Panaszát a Vendég a fenti elérhetőségeken jelezheti; a Szolgáltató a panaszt kivizsgálja, és arra 30 napon belül érdemben válaszol.</p>
<p>Fogyasztói jogvita esetén a Vendég a lakóhelye vagy tartózkodási helye szerint illetékes, illetve a Szolgáltató székhelye szerint illetékes békéltető testülethez fordulhat: a Szolgáltató székhelye szerint illetékes testület a Fejér Vármegyei Békéltető Testület (8000 Székesfehérvár, Hosszúsétatér 4–6.; telefon: (22) 510-310; e-mail: bekeltetes@fmkik.hu; <a href="https://www.bekeltetesfejer.hu" target="_blank" rel="noopener">www.bekeltetesfejer.hu</a>), amely Komárom-Esztergom vármegyére is illetékes.</p>

<h2>11. Záró rendelkezések</h2>
<p>A Szolgáltató jogosult az ÁSZF-et egyoldalúan módosítani; a módosítás a már visszaigazolt foglalásokat nem érinti.</p>
''')

# ---------------------------------------------------------------- ADATKEZELÉS
page('adatkezeles.html', 'Adatkezelési tájékoztató', f'''
<h2>1. Az adatkezelő</h2>
<dl>
  <dt>Név</dt><dd>{COMPANY}</dd>
  <dt>Székhely</dt><dd>{SEAT}</dd>
  <dt>Képviseli</dt><dd>{REP}</dd>
  <dt>Elérhetőség</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a>, {PHONE}</dd>
</dl>
<p>Az adatkezelés az Európai Parlament és a Tanács (EU) 2016/679 rendelete (GDPR), valamint az információs önrendelkezési jogról és az információszabadságról szóló 2011. évi CXII. törvény (Infotv.) alapján történik.</p>

<h2>2. A kezelt adatok, az adatkezelés célja, jogalapja és időtartama</h2>
<table>
  <thead><tr><th>Cél</th><th>Kezelt adatok</th><th>Jogalap</th><th>Időtartam</th></tr></thead>
  <tbody>
    <tr><td>Ajánlatkérés, kapcsolattartás</td><td>név, telefonszám, e-mail-cím, a kért időpont, létszám, különleges kérések</td><td>szerződés előkészítése – GDPR 6. cikk (1) b)</td><td>ha nem jön létre foglalás: az e-mail-fiókban, az érintett törlési kérelméig</td></tr>
    <tr><td>Foglalás teljesítése</td><td>név, elérhetőség, időpont, létszám (felnőtt/gyermek), apartman, kérések, ár, előleg</td><td>szerződés teljesítése – GDPR 6. cikk (1) b)</td><td>a szerződés teljesítésétől számított 5 év (Ptk. elévülés), a számviteli bizonylatokhoz kapcsolódó adatok esetén 8 év</td></tr>
    <tr><td>Vendégnyilvántartás, kötelező adatszolgáltatás</td><td>a jogszabályban meghatározott személyes adatok, a személyazonosító okmány adatai, amelyeket a szálláshely-kezelő szoftver a Vendéginformációs Zárt Adatbázisba (VIZA) továbbít</td><td>jogi kötelezettség – GDPR 6. cikk (1) c), a turisztikai térségek fejlesztésének állami feladatairól szóló 2016. évi CLVI. törvény és végrehajtási rendeletei</td><td>a jogszabályban meghatározott ideig. Távoli bejelentkezésnél a megküldött személyazonosító okmány képét csak addig őrizzük meg, amíg az adatokat a szálláshely-kezelő szoftverben rögzítjük, és azok a VIZA-ba továbbításra kerülnek; ezt követően – legkésőbb a vendég távozásakor, kérésre korábban – töröljük.</td></tr>
    <tr><td>Kamerás megfigyelés</td><td>a parkolóról és a bejárati kapuról készült képfelvétel (a látott személyek képmása, a járművek rendszáma)</td><td>az adatkezelő jogos érdeke (vagyonvédelem, a vendégek és járműveik biztonsága) – GDPR 6. cikk (1) f)</td><td>a rendszer a felvételeket kb. 1,5 hónap után automatikusan törli, legfeljebb 2 hónapig őrizzük; ha a felvételt hatósági vagy bírósági eljárásban felhasználják, az eljárás lezárásáig</td></tr>
    <tr><td>Számlázás</td><td>név, cím, (cég esetén) adószám, a számla adatai</td><td>jogi kötelezettség – GDPR 6. cikk (1) c), a számvitelről szóló 2000. évi C. törvény 169. §</td><td>8 év</td></tr>
  </tbody>
</table>

<h2>3. Kamerás megfigyelés</h2>
<p>Vendégeink és járműveik biztonsága, valamint az apartmanház rendeltetésszerű használata érdekében kamerarendszer működik. A kamerák a parkolót figyelik mindkét irányban, valamint a bejárati kaput. A látótér miatt az udvar egy része is látszik a felvételeken, ezt a részt azonban célzottan nem figyeljük. Más területet, így az apartmanok belsejét sem figyeli kamera.</p>
<p>A felvételeket rögzítjük. A rendszer kb. 1,5 hónap után automatikusan törli őket, így legfeljebb 2 hónapig őrizzük meg a felvételeket. Ez alól csak az a kivétel, ha egy felvételt hatósági vagy bírósági eljárásban, illetve kár bizonyítására felhasználunk; ilyenkor az eljárás lezárásáig őrizzük meg. A felvételekbe csak az adatkezelő erre jogosult képviselője tekinthet bele, és csak akkor, ha erre konkrét ok van (pl. kár, lopás, baleset). A felvételeket harmadik félnek csak hatóság vagy bíróság megkeresésére adjuk át. {T('ellenőrizendő: ki tekinthet bele a felvételekbe, hol tárolódnak (helyi rögzítő vagy felhő), van-e figyelmeztető tábla, elkészült-e az érdekmérlegelési teszt')}</p>
<p>A megfigyelt területre figyelmeztető tábla hívja fel a figyelmet. Az érintett kérheti, hogy a róla készült felvételt ne töröljük, ha a jogai érvényesítéséhez szüksége van rá, és a jogos érdeken alapuló adatkezelés ellen tiltakozhat.</p>

<h2>4. A weboldal használata</h2>
<ul>
  <li>A weboldal nem használ nyomkövető, reklám- vagy statisztikai sütiket.</li>
  <li>A kiválasztott nyelvet a böngésző helyi tárhelyén (localStorage) jegyezzük meg; ez személyes adatot nem tartalmaz, és nem kerül továbbításra.</li>
  <li>A foglaltsági naptár és az árak megjelenítéséhez a böngésző a Google szervereihez kapcsolódik; ennek során a látogató IP-címe a Google Ireland Ltd.-hez jut.</li>
  <li>A tárhelyszolgáltató (GitHub, Inc.) a kiszolgáláshoz technikai naplót (pl. IP-cím) kezelhet.</li>
  <li>A betűtípusokat a saját tárhelyünkről töltjük be, azok nem a Google Fonts szolgáltatásból érkeznek.</li>
</ul>

<h2>5. Adatfeldolgozók, címzettek</h2>
<ul>
  <li>Google Ireland Ltd. (Gordon House, Barrow Street, Dublin 4, Írország) – foglalási naptár és táblázat</li>
  <li>GitHub, Inc. (88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA) – a weboldal tárhelye</li>
  <li>Felhőmatrac Informatikai Kft. (1071 Budapest, Damjanich utca 35. 3. em. 17.; cégjegyzékszám: 01-09-359881; adószám: 27975619-2-42; felhomatrac.hu) – szálláshely-kezelő szoftver, a vendégnyilvántartás vezetése és a kötelező adatszolgáltatás (NTAK, VIZA)</li>
</ul>
<p>Az e-mail-levelezést az adatkezelő saját üzemeltetésű levelezőszerverén kezeli; ehhez külső adatfeldolgozót nem vesz igénybe.</p>
<p>A foglalási portálokon (Booking.com, Szallas.hu) keresztül történt foglalásoknál az adott portál önálló adatkezelőként jár el; erről a portál saját adatkezelési tájékoztatója ad információt.</p>
<p>Az Egyesült Államokba irányuló adattovábbítás az EU–USA adatvédelmi keretrendszer, illetve általános adatvédelmi kikötések alapján történik. {T('ellenőrizendő')}</p>

<h2>6. Az érintettek jogai</h2>
<p>Az érintett kérheti a személyes adataihoz való hozzáférést, azok helyesbítését, törlését vagy kezelésének korlátozását, tiltakozhat az adatkezelés ellen, és élhet az adathordozhatósághoz való jogával. Kérelmét az adatkezelő fenti elérhetőségein terjesztheti elő; az adatkezelő legfeljebb egy hónapon belül válaszol.</p>
<p>Panaszával a Nemzeti Adatvédelmi és Információszabadság Hatósághoz fordulhat (1055 Budapest, Falk Miksa utca 9–11.; postacím: 1363 Budapest, Pf. 9.; <a href="https://www.naih.hu" target="_blank" rel="noopener">www.naih.hu</a>; ugyfelszolgalat@naih.hu), illetve bírósághoz fordulhat.</p>

<h2>7. Adatbiztonság</h2>
<p>Az adatkezelő a személyes adatokhoz való hozzáférést a szükséges személyekre korlátozza, a rendszerekhez kétlépcsős azonosítással védett fiókokon keresztül fér hozzá, és megtesz minden ésszerű technikai és szervezési intézkedést az adatok védelme érdekében.</p>
''')
print('ok')


# ---------------------------------------------------------------- AKADÁLYMENTESSÉG
page('akadalymentesseg.html', 'Akadálymentességi nyilatkozat', f'''
<p>A {COMPANY} (a Nemere Apartmanház üzemeltetője) fontosnak tartja, hogy weboldalát mindenki használni tudja, ezért törekszik arra, hogy a <a href="https://www.nemereapartmans.com/">www.nemereapartmans.com</a> oldal megfeleljen a WCAG 2.1 irányelv AA szintjének és az EN 301 549 európai szabványnak.</p>
<p>Ez a nyilatkozat a weboldal minden aloldalára és nyelvi változatára (magyar, angol, német) vonatkozik.</p>
{T('Ellenőrizendő: mikrovállalkozásként a 2025. június 28-tól alkalmazandó akadálymentességi követelmények (EAA) szolgáltatásokra vonatkozó része várhatóan nem kötelező ránk – ellenőrizendő; a nyilatkozatot önkéntesen tesszük közzé.')}

<h2>Megfelelőségi státusz</h2>
<p>A weboldal saját ellenőrzésünk alapján <strong>részben megfelel</strong> a WCAG 2.1 AA szintnek: a lent felsorolt kivételekkel a követelmények teljesülnek.</p>

<h2>Amit a weboldal biztosít</h2>
<ul>
  <li>Minden tartalmi képnek van szöveges leírása (alt szöveg) mindhárom nyelven; a díszítő képeket a felolvasóprogramok átugorják.</li>
  <li>Az oldal teljes egészében billentyűzettel használható: a Tab billentyűvel minden link és gomb sorban elérhető, az Enter megnyitja, a képnézegetőben a nyilak lapoznak, az Esc bezárja.</li>
  <li>Az első Tab lenyomásra megjelenik az „Ugrás a tartalomra” link, amellyel a menü átugorható.</li>
  <li>A kijelölt (fókuszban lévő) elem jól látható keretet kap.</li>
  <li>A szövegek és a háttér színe között megfelelő a kontraszt; a betűk a böngészőben 200%-ig nagyíthatók tartalomvesztés nélkül.</li>
  <li>Minden oldal nyelve jelölve van, így a felolvasóprogramok a helyes kiejtést használják.</li>
  <li>Az ikonos gombok (közösségi oldalak, menü, lapozás) szöveges nevet kaptak.</li>
  <li>Ha a készüléken be van kapcsolva a „mozgás csökkentése” beállítás, az oldal kikapcsolja az animációkat, a panorámakép pedig sima görgetéssel nézhető.</li>
  <li>Az oldalon nincs időkorlát, automatikusan induló hang vagy villogó tartalom.</li>
</ul>

<h2>Ismert korlátok</h2>
<ul>
  <li>A jogi oldalak (impresszum, ÁSZF, adatkezelési tájékoztató és ez a nyilatkozat) egyelőre csak magyarul érhetők el.</li>
  <li>A foglalási naptár és az árak egy külső szolgáltatásból (Google-táblázat) töltődnek be; ha ez átmenetileg nem elérhető, kérjük, telefonon vagy e-mailben érdeklődj.</li>
  <li>Az útvonaltervező linkek (Google Maps, Waze, Apple Maps) és a közösségi oldalak külső szolgáltatók oldalaira visznek, ezek akadálymentességéért nem tudunk felelősséget vállalni.</li>
  <li>A kerti panorámakép görgetésre mozdul; a kép tartalmát szöveges leírás is ismerteti.</li>
</ul>

<h2>A nyilatkozat elkészítése</h2>
<p>A nyilatkozat 2026. december 19-én készült, önértékelés alapján: automatikus ellenőrzéssel (képleírások, címsorok, űrlapmezők, gombnevek, kontraszt) és kézi billentyűzetes teszteléssel asztali gépen és mobiltelefonon. A nyilatkozatot évente, illetve a weboldal jelentős módosításakor felülvizsgáljuk.</p>

<h2>Visszajelzés és elérhetőség</h2>
<p>Ha a weboldal bármely részét nem tudod használni, vagy akadálymentességi hibát találsz, kérjük, jelezd nekünk – a kért információt más formában (például telefonon vagy e-mailben) is megadjuk.</p>
<dl>
  <dt>E-mail</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
  <dt>Telefon</dt><dd><a href="tel:+36702587981">{PHONE}</a></dd>
</dl>
<p>A bejelentésekre legkésőbb 30 napon belül válaszolunk.</p>

<h2>Jogorvoslat</h2>
<p>Ha a válaszunkkal nem vagy elégedett, panaszoddal fordulhatsz {T('az illetékes piacfelügyeleti hatósághoz – a hatóság neve és elérhetősége ellenőrizendő')}, illetve fogyasztói jogvita esetén a Fejér Vármegyei Békéltető Testülethez.</p>
''')
