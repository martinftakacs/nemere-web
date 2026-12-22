/* Nemere Apartmanház: e-mail sablonok (HU / EN / DE)
 * NemereMail.render(type, lang, d) -> { subject, html, text }
 * type: 'confirm' | 'arrival' | 'thanks'
 * Outlook-biztos felépítés: táblázatok, beágyazott stílusok, webes betűtípus nélkül.
 */
(function (root) {
  var SITE = 'https://www.nemereapartmans.com';
  var LOGO = SITE + '/assets/img/email-logo.png';
  var MAIL = 'kenese@nemereapartmans.hu';
  var PHONE_REC = '+36 70 501 2901';
  var PHONE_BOOK = '+36 70 258 7981';
  var REVIEW = 'https://g.page/r/CYJGbncJmu0bEBM/review';
  var MAPS = 'https://maps.app.goo.gl/N2wvhYW5vLNQtxCt8';
  // Átutaláshoz: EGYSZER kell kitölteni. Üresen hagyva a levélben sárga „kitöltendő” jelölés látszik.
  var BANK = { holder: 'Nemere Apartmanház', account: '', iban: '', swift: '' };

  var NAVY = '#0c1733', GOLD = '#6e521d', SAND = '#f4efe4', LINE = '#e6dfd0', INK = '#1f2430', MUTED = '#4f5461';
  var SERIF = "Georgia,'Times New Roman',serif";
  var SANS = "Verdana,Arial,Helvetica,sans-serif";

  var L = {
    hu: {
      months: ['január', 'február', 'március', 'április', 'május', 'június', 'július', 'augusztus', 'szeptember', 'október', 'november', 'december'],
      days: ['vasárnap', 'hétfő', 'kedd', 'szerda', 'csütörtök', 'péntek', 'szombat'],
      hello: function (n) { return n ? 'Kedves ' + n + '!' : 'Kedves Vendégünk!'; },
      sign: 'Üdvözlettel:', rec: 'Recepció', book: 'Foglalás', addr: '8174 Balatonkenese, Széchenyi István u. 28.',
      fill: 'kitöltendő', nights: function (n) { return n + ' éj'; },
      guests: function (a, k) { return a + ' felnőtt' + (k ? ', ' + k + ' gyermek' : ''); },
      // visszaigazolás
      c_subj: function (d) { return 'Foglalás visszaigazolása: ' + d.from_s; },
      c_intro: 'Köszönjük a foglalását! Az alábbiakban összefoglaltuk a részleteket.',
      c_head: 'A foglalás adatai', apt: 'Apartman', arr: 'Érkezés', dep: 'Távozás', len: 'Időtartam', ppl: 'Létszám',
      total: 'Szállásdíj összesen', ifa: 'Az idegenforgalmi adót (18 év felett) a helyszínen kell megfizetni.',
      from14: 'érkezés 14:00 órától', to10: 'távozás 10:00 óráig',
      dep_head: 'Előleg', dep_text: function (a, due) { return 'A foglalás véglegesítéséhez kérjük, utaljanak <b>' + a + '</b> előleget <b>' + due + '</b>-ig az alábbi számlára:'; },
      holder: 'Kedvezményezett', account: 'Számlaszám', ref: 'Közlemény',
      rest: 'A fennmaradó összeget érkezéskor kérjük kiegyenlíteni: készpénzzel, bankkártyával, SZÉP-kártyával vagy előzetes átutalással.',
      final: 'A foglalás az előleg beérkezésével válik véglegessé. Erről külön értesítjük.',
      canc_head: 'Lemondás',
      canc: 'Az érkezés előtt több mint 7 nappal az előleg megtartásával, további díj nélkül; 7 napon belül a szállásdíj 50%-a; meg nem érkezés esetén a teljes szállásdíj fizetendő.',
      terms: 'Általános Szerződési Feltételek', terms_pre: 'Részletek:',
      c_outro: 'Érkezés előtt néhány nappal küldjük a bejutással kapcsolatos tudnivalókat (kapunyitás, kulcsok). Ha bármilyen kérdésük van, keressenek bátran!',
      // érkezés
      a_subj: function (d) { return 'Tudnivalók az érkezéshez: ' + d.from_s; },
      a_intro: function (d) { return 'Közeleg az érkezésük (<b>' + d.from_s + '</b>), ezért összegyűjtöttük a legfontosabb tudnivalókat.'; },
      a_h1: 'Érkezés és bejelentkezés',
      early: function (t) { return '<b>Korai érkezés:</b> az apartmant érkezésük napján már <b>' + t + '</b> órától elfoglalhatják.'; },
      std: '<b>Érkezés:</b> 14:00 órától.',
      form: '<b>Vendégadat bekérő:</b> erre az e-mail-címre külön elküldtük, kérjük, érkezésükig töltsék ki.',
      ids: '<b>Személyi igazolványok:</b> a jogszabály szerint minden vendég okmányát rögzítenünk kell. Kérjük, a fényképes oldalról készült fotót küldjék el erre az e-mail-címre (élesen, csillogás nélkül), vagy hozzák magukkal.',
      a_h2: 'Bejutás és parkolás az udvarban',
      gate: 'A nagykaput egy webes alkalmazással lehet nyitni és zárni. Telepíteni semmit nem kell, a link a megadott időszakban bárkinek működik.',
      valid: 'A link érvényes', vfrom: 'ettől', vto: 'eddig', gate_note: 'A gombra koppintva nyílik, illetve zárul a nagykapu. Másfél perc után a kapu magától bezár.',
      gate_btn: 'Kapunyitó megnyitása',
      park: 'Az udvarban ingyenesen parkolhatnak, érkezési sorrendben.',
      a_h3: 'Apartman és kulcsok',
      safe: function (n) { return 'Az apartman kulcsát a teraszon lévő <b>' + n + '. kulcsszéfben</b> találják.'; },
      code: 'Kulcsszéf kódja', video: 'Videó a bejutásról',
      keys: 'A többi kulcs a szobák ajtajában van. A kulcsok jelentése:',
      k1: '<b>Fém, színezés nélküli kulcs:</b> az adott szoba ajtaját zárja', k2: '<b>Sárga kerek kulcs:</b> az első, utca felőli apartman ajtaját nyitja', k3: '<b>Zöld kerek kulcs:</b> a kiskaput nyitja és zárja',
      wifi: 'WiFi', pass: 'jelszó',
      a_h4: 'Házirend röviden',
      quiet: 'Balatonkenesén 22:00 óráig szabad kültéren hangosabban beszélgetni, zenét hallgatni. Utána kérjük, bent és halkabban folytassák az estét.',
      smoke: 'Az épületben tilos a dohányzás, az udvaron és a teraszokon lehet.',
      a_h5: 'Távozás',
      leave: function (d) { return '<b>' + d.to_s + ', 10:00 óráig.</b> Kérjük, távozás előtt jelezzék a ' + PHONE_REC + ' telefonszámon, a kulcsokat pedig az ajtók bezárása után dobják a postaládába.'; },
      guide: 'Éttermek, pizzarendelés, útvonal és hasznos tudnivalók:', guide_l: 'Vendégeinknek oldal', guide_u: '/vendeg/',
      a_outro: 'Jó utat és kellemes pihenést kívánunk!',
      // köszönő
      t_subj: 'Köszönjük, hogy nálunk pihentek!',
      t_text: 'Reméljük, jól érezték magukat a Nemere Apartmanházban, és hazatérve is jó szívvel gondolnak vissza a Balatonra.',
      t_rev: 'Egy rövid Google-értékeléssel sokat segítenének nekünk, és a jövőbeli vendégeinknek is.',
      t_btn: 'Értékelés írása',
      t_back: 'Ha legközelebb is jönnének, keressenek minket közvetlenül: így a foglalás plusz költségek nélkül, a legjobb áron történik.',
      t_outro: 'Szeretettel várjuk Önöket újra!'
    },
    en: {
      months: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
      days: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
      hello: function (n) { return n ? 'Dear ' + n + ',' : 'Dear Guest,'; },
      sign: 'Kind regards,', rec: 'Reception', book: 'Bookings', addr: 'Széchenyi István u. 28., 8174 Balatonkenese, Hungary',
      fill: 'to be filled in', nights: function (n) { return n + (n === 1 ? ' night' : ' nights'); },
      guests: function (a, k) { return a + (a === 1 ? ' adult' : ' adults') + (k ? ', ' + k + (k === 1 ? ' child' : ' children') : ''); },
      c_subj: function (d) { return 'Booking confirmation: ' + d.from_s; },
      c_intro: 'Thank you for your booking! Please find the details below.',
      c_head: 'Your booking', apt: 'Apartment', arr: 'Arrival', dep: 'Departure', len: 'Length of stay', ppl: 'Guests',
      total: 'Total accommodation price', ifa: 'Local tourist tax (guests over 18) is payable on site.',
      from14: 'check-in from 2:00 pm', to10: 'check-out by 10:00 am',
      dep_head: 'Deposit', dep_text: function (a, due) { return 'To finalise your booking, please transfer a deposit of <b>' + a + '</b> by <b>' + due + '</b> to the account below:'; },
      holder: 'Beneficiary', account: 'Account number', ref: 'Reference',
      rest: 'The remaining amount is payable on arrival in cash, by bank card or by bank transfer in advance.',
      final: 'Your booking becomes final once the deposit has arrived. We will let you know.',
      canc_head: 'Cancellation',
      canc: 'More than 7 days before arrival: we keep the deposit, no further charge. Within 7 days: 50% of the accommodation price. No-show: the full price.',
      terms: 'Terms and Conditions (in Hungarian)', terms_pre: 'Details:',
      c_outro: 'A few days before your arrival we will send you the check-in details (gate, keys). If you have any questions, just let us know.',
      a_subj: function (d) { return 'Your arrival: ' + d.from_s; },
      a_intro: function (d) { return 'Your stay is coming up (<b>' + d.from_s + '</b>), so here is everything you need for a smooth arrival.'; },
      a_h1: 'Arrival and check-in',
      early: function (t) { return '<b>Early arrival:</b> you can move in from <b>' + t + '</b> on your day of arrival.'; },
      std: '<b>Check-in:</b> from 2:00 pm.',
      form: '<b>Guest registration form:</b> we have sent it to this e-mail address separately. Please fill it in before you arrive.',
      ids: '<b>ID documents:</b> by law we have to register the ID of every guest. Please send a photo of the page with the picture to this e-mail address (sharp, without glare), or bring the documents with you.',
      a_h2: 'Getting in and parking',
      gate: 'The main gate is opened and closed with a web app. Nothing to install; the link works for anyone during the period below.',
      valid: 'The link works', vfrom: 'from', vto: 'until', gate_note: 'Tap the button to open or close the gate. It closes automatically after 90 seconds.',
      gate_btn: 'Open the gate app',
      park: 'Parking in the courtyard is free, first come, first served.',
      a_h3: 'Apartment and keys',
      safe: function (n) { return 'The key to your apartment is in <b>key safe no. ' + n + '</b> on the terrace.'; },
      code: 'Key safe code', video: 'Watch the check-in video',
      keys: 'The other keys are in the doors of the rooms:',
      k1: '<b>Plain metal key:</b> locks the door of that room', k2: '<b>Yellow round key:</b> opens the front apartment (street side)', k3: '<b>Green round key:</b> opens and locks the small gate',
      wifi: 'WiFi', pass: 'password',
      a_h4: 'House rules in brief',
      quiet: 'In Balatonkenese, music and louder talk outdoors are allowed until 10:00 pm. After that, please continue the evening indoors and more quietly.',
      smoke: 'No smoking inside the building; you are welcome to smoke in the courtyard and on the terraces.',
      a_h5: 'Departure',
      leave: function (d) { return '<b>' + d.to_s + ', by 10:00 am.</b> Please call us at ' + PHONE_REC + ' before you leave, and drop the keys in the letterbox after locking the doors.'; },
      guide: 'Restaurants, pizza delivery, directions and useful tips:', guide_l: 'For our guests', guide_u: '/en/guests/',
      a_outro: 'Have a safe trip, we look forward to seeing you!',
      t_subj: 'Thank you for staying with us!',
      t_text: 'We hope you enjoyed your time at Nemere Apartments and will remember Lake Balaton fondly.',
      t_rev: 'A short Google review would help us a lot, and future guests too.',
      t_btn: 'Write a review',
      t_back: 'If you come again, book directly with us: no extra fees and the best price.',
      t_outro: 'We hope to welcome you back soon!'
    },
    de: {
      months: ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'],
      days: ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'],
      hello: function (n) { return n ? 'Liebe/r ' + n + ',' : 'Liebe Gäste,'; },
      sign: 'Herzliche Grüße', rec: 'Rezeption', book: 'Buchungen', addr: 'Széchenyi István u. 28., 8174 Balatonkenese, Ungarn',
      fill: 'auszufüllen', nights: function (n) { return n + (n === 1 ? ' Nacht' : ' Nächte'); },
      guests: function (a, k) { return a + (a === 1 ? ' Erwachsener' : ' Erwachsene') + (k ? ', ' + k + (k === 1 ? ' Kind' : ' Kinder') : ''); },
      c_subj: function (d) { return 'Buchungsbestätigung: ' + d.from_s; },
      c_intro: 'Vielen Dank für Ihre Buchung! Hier sind die Details.',
      c_head: 'Ihre Buchung', apt: 'Apartment', arr: 'Anreise', dep: 'Abreise', len: 'Aufenthalt', ppl: 'Personen',
      total: 'Unterkunftspreis gesamt', ifa: 'Die Kurtaxe (ab 18 Jahren) ist vor Ort zu zahlen.',
      from14: 'Check-in ab 14:00 Uhr', to10: 'Check-out bis 10:00 Uhr',
      dep_head: 'Anzahlung', dep_text: function (a, due) { return 'Um Ihre Buchung abzuschließen, überweisen Sie bitte eine Anzahlung von <b>' + a + '</b> bis <b>' + due + '</b> auf folgendes Konto:'; },
      holder: 'Empfänger', account: 'Kontonummer', ref: 'Verwendungszweck',
      rest: 'Der Restbetrag ist bei Anreise in bar, mit Bankkarte oder vorab per Überweisung zu zahlen.',
      final: 'Die Buchung ist mit Eingang der Anzahlung verbindlich. Wir geben Ihnen Bescheid.',
      canc_head: 'Stornierung',
      canc: 'Mehr als 7 Tage vor Anreise: Die Anzahlung wird einbehalten, keine weiteren Kosten. Innerhalb von 7 Tagen: 50 % des Unterkunftspreises. Nichterscheinen: der volle Preis.',
      terms: 'Allgemeine Geschäftsbedingungen (auf Ungarisch)', terms_pre: 'Details:',
      c_outro: 'Einige Tage vor Ihrer Anreise schicken wir Ihnen die Infos zum Einchecken (Tor, Schlüssel). Bei Fragen melden Sie sich gerne!',
      a_subj: function (d) { return 'Infos zu Ihrer Anreise: ' + d.from_s; },
      a_intro: function (d) { return 'Ihre Anreise steht bevor (<b>' + d.from_s + '</b>). Hier finden Sie alles Wichtige.'; },
      a_h1: 'Anreise und Check-in',
      early: function (t) { return '<b>Frühe Anreise:</b> Sie können das Apartment am Anreisetag schon ab <b>' + t + ' Uhr</b> beziehen.'; },
      std: '<b>Check-in:</b> ab 14:00 Uhr.',
      form: '<b>Gästeformular:</b> Wir haben es Ihnen separat an diese E-Mail-Adresse geschickt. Bitte füllen Sie es vor der Anreise aus.',
      ids: '<b>Ausweise:</b> Gesetzlich müssen wir die Ausweise aller Gäste erfassen. Bitte senden Sie ein Foto der Seite mit dem Lichtbild an diese E-Mail-Adresse (scharf, ohne Spiegelung) oder bringen Sie die Ausweise mit.',
      a_h2: 'Zufahrt und Parken',
      gate: 'Das große Tor öffnen und schließen Sie mit einer Web-App. Keine Installation nötig; der Link funktioniert im angegebenen Zeitraum für alle.',
      valid: 'Der Link gilt', vfrom: 'ab', vto: 'bis', gate_note: 'Tippen Sie auf die Taste, um das Tor zu öffnen oder zu schließen. Es schließt nach 90 Sekunden automatisch.',
      gate_btn: 'Tor-App öffnen',
      park: 'Parken im Hof ist kostenlos, in der Reihenfolge der Ankunft.',
      a_h3: 'Apartment und Schlüssel',
      safe: function (n) { return 'Den Schlüssel zu Ihrem Apartment finden Sie im <b>Schlüsselsafe Nr. ' + n + '</b> auf der Terrasse.'; },
      code: 'Code des Schlüsselsafes', video: 'Video zum Check-in ansehen',
      keys: 'Die übrigen Schlüssel stecken in den Zimmertüren:',
      k1: '<b>Einfacher Metallschlüssel:</b> schließt die jeweilige Zimmertür', k2: '<b>Gelber runder Schlüssel:</b> öffnet das vordere Apartment (Straßenseite)', k3: '<b>Grüner runder Schlüssel:</b> öffnet und schließt die kleine Pforte',
      wifi: 'WLAN', pass: 'Passwort',
      a_h4: 'Hausordnung kurz',
      quiet: 'In Balatonkenese sind Musik und lautere Unterhaltung im Freien bis 22:00 Uhr erlaubt. Danach setzen Sie den Abend bitte drinnen und leiser fort.',
      smoke: 'Im Gebäude ist Rauchen verboten, im Hof und auf den Terrassen erlaubt.',
      a_h5: 'Abreise',
      leave: function (d) { return '<b>' + d.to_s + ', bis 10:00 Uhr.</b> Bitte rufen Sie uns vor der Abreise unter ' + PHONE_REC + ' an und werfen Sie die Schlüssel nach dem Abschließen in den Briefkasten.'; },
      guide: 'Restaurants, Pizzadienst, Anfahrt und nützliche Tipps:', guide_l: 'Für unsere Gäste', guide_u: '/de/gaeste/',
      a_outro: 'Gute Reise, wir freuen uns auf Sie!',
      t_subj: 'Danke, dass Sie bei uns waren!',
      t_text: 'Wir hoffen, Sie hatten eine schöne Zeit im Nemere Apartmanhaus und denken gern an den Balaton zurück.',
      t_rev: 'Eine kurze Google-Bewertung würde uns und künftigen Gästen sehr helfen.',
      t_btn: 'Bewertung schreiben',
      t_back: 'Wenn Sie wiederkommen, buchen Sie direkt bei uns: ohne Zusatzkosten und zum besten Preis.',
      t_outro: 'Wir würden uns freuen, Sie wiederzusehen!'
    }
  };

  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function parse(s) { var p = String(s).split('-'); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function fmtDate(s, t, lang, withDay) {
    if (!s) return '';
    var d = parse(s), day = t.days[d.getDay()], m = t.months[d.getMonth()];
    if (lang === 'hu') return d.getFullYear() + '. ' + m + ' ' + d.getDate() + '.' + (withDay ? ' (' + day + ')' : '');
    if (lang === 'de') return (withDay ? day + ', ' : '') + d.getDate() + '. ' + m + ' ' + d.getFullYear();
    return (withDay ? day + ', ' : '') + d.getDate() + ' ' + m + ' ' + d.getFullYear();
  }
  function money(n, lang) {
    if (n === '' || n == null) return '';
    var s = String(Math.round(+n)).replace(/\B(?=(\d{3})+(?!\d))/g, lang === 'en' ? ',' : (lang === 'de' ? '.' : ' '));
    return s + ' Ft';
  }
  function missing(t) { return '<span style="background:#fff3b0;color:#6b4e00;padding:1px 4px;">[' + t.fill + ']</span>'; }
  function val(v, t) { return v ? esc(v) : missing(t); }

  // ---- építőelemek ----
  function p(html, extra) { return '<p style="margin:0 0 14px 0;font-family:' + SANS + ';font-size:14px;line-height:22px;color:' + INK + ';' + (extra || '') + '">' + html + '</p>'; }
  function h2(text) {
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:26px 0 12px 0;"><tr>' +
      '<td style="border-bottom:1px solid ' + LINE + ';padding:0 0 6px 0;font-family:' + SERIF + ';font-size:19px;line-height:24px;color:' + NAVY + ';font-weight:bold;">' + esc(text) + '</td></tr></table>';
  }
  function bullets(items) {
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + items.map(function (it) {
      return '<tr><td width="18" valign="top" style="padding:0 0 10px 0;font-family:' + SANS + ';font-size:14px;line-height:22px;color:' + GOLD + ';">&#8226;</td>' +
        '<td valign="top" style="padding:0 0 10px 0;font-family:' + SANS + ';font-size:14px;line-height:22px;color:' + INK + ';">' + it + '</td></tr>';
    }).join('') + '</table>';
  }
  function rows(list) {
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid ' + LINE + ';background:#fbf9f4;">' + list.map(function (r, i) {
      var b = i ? 'border-top:1px solid ' + LINE + ';' : '';
      return '<tr><td width="38%" valign="top" style="' + b + 'padding:10px 12px;font-family:' + SANS + ';font-size:13px;line-height:20px;color:' + MUTED + ';">' + r[0] + '</td>' +
        '<td valign="top" style="' + b + 'padding:10px 12px;font-family:' + SANS + ';font-size:14px;line-height:20px;color:' + INK + ';">' + r[1] + '</td></tr>';
    }).join('') + '</table>';
  }
  function note(html) {
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 14px 0;"><tr>' +
      '<td style="border-left:3px solid ' + GOLD + ';background:' + SAND + ';padding:10px 14px;font-family:' + SANS + ';font-size:13px;line-height:20px;color:' + INK + ';">' + html + '</td></tr></table>';
  }
  function button(href, label, bg) {
    bg = bg || NAVY;
    return '<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:6px auto 18px auto;"><tr>' +
      '<td align="center" bgcolor="' + bg + '" style="background:' + bg + ';border-radius:4px;">' +
      '<a href="' + esc(href) + '" target="_blank" style="display:inline-block;padding:13px 26px;font-family:' + SANS + ';font-size:14px;line-height:18px;font-weight:bold;color:#ffffff;text-decoration:none;border-radius:4px;">' + esc(label) + '</a>' +
      '</td></tr></table>';
  }
  function bigCode(label, code, t) {
    return '<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:4px auto 16px auto;"><tr>' +
      '<td align="center" style="border:2px solid ' + NAVY + ';padding:10px 26px;font-family:' + SANS + ';font-size:12px;line-height:16px;color:' + MUTED + ';text-transform:uppercase;letter-spacing:1px;">' + esc(label) +
      '<br><span style="font-family:' + SANS + ';font-size:28px;line-height:38px;font-weight:bold;letter-spacing:6px;color:' + NAVY + ';text-transform:none;">' + val(code, t) + '</span></td></tr></table>';
  }
  function keyTable(t) {
    function r(sw, txt, first) {
      var b = first ? '' : 'border-top:1px solid ' + LINE + ';';
      return '<tr><td width="44" align="center" valign="middle" style="' + b + 'padding:9px 0;">' +
        '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="20" height="20" bgcolor="' + sw + '" style="width:20px;height:20px;background:' + sw + ';border:1px solid #9aa0aa;border-radius:10px;font-size:1px;line-height:1px;">&nbsp;</td></tr></table></td>' +
        '<td valign="middle" style="' + b + 'padding:9px 12px 9px 0;font-family:' + SANS + ';font-size:13px;line-height:20px;color:' + INK + ';">' + txt + '</td></tr>';
    }
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid ' + LINE + ';background:#fbf9f4;margin:0 0 14px 0;">' +
      r('#c9ccd1', t.k1, true) + r('#fde047', t.k2) + r('#4ade80', t.k3) + '</table>';
  }

  function shell(lang, t, d, title, body) {
    var sender = d.sender || 'Takács Martin';
    var sig = '<p style="margin:26px 0 0 0;font-family:' + SANS + ';font-size:14px;line-height:22px;color:' + INK + ';">' + t.sign + '<br><b>' + esc(sender) + '</b><br><span style="color:' + MUTED + ';">Nemere Apartmanház</span></p>';
    var foot =
      '<tr><td style="padding:22px 32px 26px 32px;background:' + SAND + ';border-top:1px solid ' + LINE + ';font-family:' + SANS + ';font-size:12px;line-height:19px;color:' + MUTED + ';">' +
      '<b style="color:' + NAVY + ';font-family:' + SERIF + ';font-size:14px;">Nemere Apartmanház</b><br>' +
      '<a href="' + MAPS + '" style="color:' + MUTED + ';text-decoration:underline;">' + t.addr + '</a><br>' +
      t.rec + ': <a href="tel:' + PHONE_REC.replace(/\s/g, '') + '" style="color:' + GOLD + ';text-decoration:none;">' + PHONE_REC + '</a> &nbsp;·&nbsp; ' +
      t.book + ': <a href="tel:' + PHONE_BOOK.replace(/\s/g, '') + '" style="color:' + GOLD + ';text-decoration:none;">' + PHONE_BOOK + '</a><br>' +
      '<a href="mailto:' + MAIL + '" style="color:' + GOLD + ';text-decoration:none;">' + MAIL + '</a> &nbsp;·&nbsp; ' +
      '<a href="' + SITE + (lang === 'hu' ? '/' : '/' + lang + '/') + '" style="color:' + GOLD + ';text-decoration:none;">www.nemereapartmans.com</a></td></tr>';
    return '<!DOCTYPE html><html lang="' + lang + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="x-apple-disable-message-reformatting"><title>' + esc(title) + '</title></head>' +
      '<body style="margin:0;padding:0;background:' + SAND + ';">' +
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + SAND + '" style="background:' + SAND + ';"><tr><td align="center" style="padding:20px 10px;">' +
      '<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->' +
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;background:#ffffff;border:1px solid ' + LINE + ';">' +
      '<tr><td align="center" bgcolor="' + NAVY + '" style="background:' + NAVY + ';padding:0;">' +
      '<a href="' + SITE + '" target="_blank"><img src="' + LOGO + '" width="200" height="113" alt="Nemere Apartmanház" style="display:block;width:200px;height:auto;border:0;"></a></td></tr>' +
      '<tr><td style="padding:30px 32px 8px 32px;">' +
      '<p style="margin:0 0 16px 0;font-family:' + SERIF + ';font-size:22px;line-height:28px;color:' + NAVY + ';">' + esc(t.hello(d.guest)) + '</p>' +
      body + sig + '</td></tr>' + foot + '</table>' +
      '<!--[if mso]></td></tr></table><![endif]-->' +
      '</td></tr></table></body></html>';
  }

  function nightsBetween(a, b) { return Math.round((parse(b) - parse(a)) / 864e5); }

  function render(type, lang, d) {
    var t = L[lang] || L.hu; d = Object.assign({}, d || {});
    d.from_s = fmtDate(d.from, t, lang, true); d.to_s = fmtDate(d.to, t, lang, true);
    var body = '', subject = '';

    if (type === 'confirm') {
      subject = t.c_subj(d);
      var n = d.from && d.to ? nightsBetween(d.from, d.to) : 0;
      var total = +d.total || 0, dep = d.deposit != null && d.deposit !== '' ? +d.deposit : Math.round(total * 0.2 / 1000) * 1000;
      body += p(t.c_intro);
      body += h2(t.c_head);
      body += rows([
        [t.apt, val(d.apt, t)],
        [t.arr, val(d.from_s, t) + '<br><span style="color:' + MUTED + ';font-size:12px;">' + t.from14 + '</span>'],
        [t.dep, val(d.to_s, t) + '<br><span style="color:' + MUTED + ';font-size:12px;">' + t.to10 + '</span>'],
        [t.len, n ? t.nights(n) : missing(t)],
        [t.ppl, d.adults ? t.guests(+d.adults, +d.kids || 0) : missing(t)],
        [t.total, total ? '<b>' + money(total, lang) + '</b>' : missing(t)]
      ]);
      body += p(t.ifa, 'margin-top:8px;font-size:12px;line-height:18px;color:' + MUTED + ';');
      if (d.note) body += note(esc(d.note).replace(/\n/g, '<br>'));
      if (dep > 0) {
        body += h2(t.dep_head);
        var due = d.depositDue ? fmtDate(d.depositDue, t, lang, false) : '';
        if (lang === 'hu') due = due.replace(/\.$/, '');
        body += p(t.dep_text(money(dep, lang), due || missing(t)));
        var acc = [[t.holder, val(BANK.holder, t)], [t.account, val(BANK.account, t)]];
        if (lang !== 'hu' || BANK.iban) acc.push(['IBAN', val(BANK.iban, t)]);
        if (lang !== 'hu') acc.push(['SWIFT/BIC', val(BANK.swift, t)]);
        acc.push([t.ref, esc((d.guest || '') + ' ' + (d.from || '')).trim()]);
        body += rows(acc);
        body += p(t.final, 'margin-top:12px;');
      }
      body += p(t.rest);
      body += h2(t.canc_head);
      body += p(t.canc);
      body += p(t.terms_pre + ' <a href="' + SITE + '/aszf.html" style="color:' + GOLD + ';">' + t.terms + '</a>', 'font-size:13px;');
      body += p(t.c_outro, 'margin-top:20px;');
    }

    else if (type === 'arrival') {
      subject = t.a_subj(d);
      body += p(t.a_intro(d));
      body += h2(t.a_h1);
      var b1 = [d.early ? t.early(esc(d.early)) : t.std];
      if (d.form) b1.push(t.form);
      b1.push(t.ids);
      body += bullets(b1);
      if (d.gateUrl || d.gateFrom) {
        body += h2(t.a_h2);
        body += p(t.gate);
        body += note('<b>' + t.valid + '</b><br>' + t.vfrom + ': <b>' + val(d.gateFrom, t) + '</b><br>' + t.vto + ': <b>' + val(d.gateTo, t) + '</b><br><i>' + t.gate_note + '</i>');
        body += button(d.gateUrl || '#', t.gate_btn, NAVY);
      } else body += h2(t.a_h2);
      body += p(t.park);
      body += h2(t.a_h3);
      body += p(t.safe(d.safeNo ? esc(d.safeNo) : missing(t)));
      body += bigCode(t.code, d.safeCode, t);
      if (d.videoUrl) body += button(d.videoUrl, '\u25B6 ' + t.video, '#b3261e');
      body += p(t.keys);
      body += keyTable(t);
      if (d.wifiName) body += p('<b>' + t.wifi + ':</b> ' + esc(d.wifiName) + (d.wifiPass ? ' &nbsp;·&nbsp; ' + t.pass + ': <b>' + esc(d.wifiPass) + '</b>' : ''));
      body += h2(t.a_h4);
      body += bullets([t.quiet, t.smoke]);
      body += h2(t.a_h5);
      body += p(t.leave(d));
      body += p(t.guide + ' <a href="' + SITE + t.guide_u + '" style="color:' + GOLD + ';">' + t.guide_l + '</a>', 'margin-top:18px;');
      body += p(t.a_outro, 'margin-top:20px;');
    }

    else if (type === 'thanks') {
      subject = t.t_subj;
      body += p(t.t_text);
      body += p(t.t_rev);
      body += button(REVIEW, '\u2605 ' + t.t_btn, NAVY);
      body += p(t.t_back);
      body += p(t.t_outro, 'margin-top:20px;');
    }

    var html = shell(lang, t, d, subject, body);
    return { subject: subject, html: html };
  }

  var api = { render: render, BANK: BANK, LANGS: ['hu', 'en', 'de'], TYPES: ['confirm', 'arrival', 'thanks'] };
  if (typeof module !== 'undefined') module.exports = api; else root.NemereMail = api;
})(this);
