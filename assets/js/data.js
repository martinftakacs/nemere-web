/* Apartmanok adatai – itt lehet szöveget, képet, jellemzőt módosítani.
 * id = a Channel Manager azonosítója (apt1…apt5), letter = a ház belső jelölése (A…E)
 * price: az árlistából (Google Táblázat) automatikusan töltődik, ha elérhető. */
/* ÁRAK: a priceFrom az apartman legalacsonyabb éjszakai ára forintban („-tól” ár).
   Ezt látják a Google és az MI-rendszerek, ha az élő ártáblázat nem töltődik be.
   Árváltozáskor itt írd át a számot (pl. priceFrom: 62000), majd: python3 tools/build.py */
window.NEMERE_APTS = [
  {
    id: 'apt1', priceFrom: 58000, letter: 'A', priceKey: 'Családi', photos: 10,
    name: { hu: 'Családi apartman', en: 'Family Apartment', de: 'Familien-Apartment' },
    guests: '4 + 2', bedrooms: 2,
    floor: 'ground', entrance: 'own', kitchen: 'own',
    baby: true, dog: true, cat: true,
    text: {
      hu: "Földszinti, saját bejáratú apartman két hálószobával (mindkettőben franciaágy, a nagyobban pedig kétszemélyes pótágy lehetőséggel), teljesen felszerelt privát konyhával és hangulatos étkezősarokkal. Lépcső nélkül, pár lépésre a kerttől, így kisgyerekkel, babával, kisállattal vagy idősebbeknek, mozgáskorlátozottaknak is kényelmes választás.",
      en: "A ground-floor apartment with its own entrance and two bedrooms (both with a double bed, and a double extra bed available in the larger one), a fully equipped private kitchen and a cosy dining nook. No stairs and just a few steps from the garden, so it’s a comfortable choice with little ones, a baby or a pet, and for older guests or guests with reduced mobility.",
      de: "Ein Erdgeschoss-Apartment mit eigenem Eingang und zwei Schlafzimmern (beide mit Doppelbett, im größeren auf Wunsch ein zusätzliches Doppel-Zustellbett), voll ausgestatteter eigener Küche und gemütlicher Essecke. Ohne Treppen und nur wenige Schritte vom Garten, eine bequeme Wahl mit Kleinkindern, Baby oder Haustier sowie für ältere oder mobilitätseingeschränkte Gäste."
    },
    beds: { hu: "2 franciaágy + kihúzható 2 személyes pótágy", en: "2 double beds + pull-out double extra bed", de: "2 Doppelbetten + ausziehbares Doppel-Zustellbett" }
  },
  {
    id: 'apt2', priceFrom: 58000, letter: 'B', priceKey: 'Hajós', photos: 10,
    name: { hu: 'Hajós apartman', en: 'Sailor’s Apartment', de: 'Segler-Apartment' },
    guests: '4 + 1', bedrooms: 2,
    floor: 'ground', entrance: 'own', kitchen: 'own',
    baby: true, dog: true, cat: true,
    text: {
      hu: "Vízparti hangulatú földszinti apartman tágas nappalival, amerikai konyhával és két hálószobával (mindkettőben franciaágy, a nagyobban pedig egyszemélyes pótágy lehetőséggel). A fürdőben mélyített zuhanykabin*, a fedett teraszon saját asztal várja a pihenni vágyókat.",
      en: "A ground-floor apartment with a lakeside feel, a spacious living room, open-plan kitchen and two bedrooms (both with a double bed, and a single extra bed available in the larger one). The bathroom has a deep shower tray*, and your own table awaits on the covered terrace.",
      de: "Ein Erdgeschoss-Apartment im Seeufer-Stil mit großem Wohnzimmer, offener Küche und zwei Schlafzimmern (beide mit Doppelbett, im größeren auf Wunsch ein Einzel-Zustellbett). Im Bad eine Dusche mit tiefer Duschwanne*, auf der überdachten Terrasse wartet ein eigener Tisch zum Entspannen."
    },
    note: { hu: "* kisbaba fürdetésére alkalmas", en: "* suitable for bathing a baby", de: "* geeignet zum Baden eines Babys" },
    beds: { hu: "2 franciaágy + egyszemélyes pótágy", en: "2 double beds + single extra bed", de: "2 Doppelbetten + Einzel-Zustellbett" }
  },
  {
    id: 'apt3', priceFrom: 58000, letter: 'C', priceKey: 'Panoráma', photos: 12,
    name: { hu: 'Panoráma apartman', en: 'Panorama Apartment', de: 'Panorama-Apartment' },
    guests: '6 + 2', bedrooms: 3,
    floor: 'upper', entrance: 'hall', kitchen: 'shared',
    baby: true, dog: false, cat: true,
    text: {
      hu: "Három hálószoba az emeleten, kettőből erkélyről látszik egy kis balatoni panoráma. Nagyobb családoknak, baráti társaságoknak. A szomszédos Baráti apartmannal egybenyitva akár 12 főnek is otthont ad. Minden szobában franciaágy, kettőben egyszemélyes pótágy lehetőséggel. A konyha közös a Baráti apartmannal.",
      en: "Three upstairs bedrooms, two of them with a balcony and a little view of Lake Balaton. Made for larger families and groups of friends. Opened up together with the neighbouring Friends’ Apartment it sleeps up to 12. Every bedroom has a double bed, and two of them can take a single extra bed. The kitchen is shared with the Friends’ Apartment.",
      de: "Drei Schlafzimmer im Obergeschoss, zwei davon mit Balkon und einem kleinen Balaton-Panorama. Für größere Familien und Freundesgruppen. Zusammen mit dem benachbarten Freundes-Apartment bis zu 12 Personen. In jedem Zimmer ein Doppelbett, in zwei Zimmern auf Wunsch ein Einzel-Zustellbett. Die Küche wird mit dem Freundes-Apartment geteilt."
    },
    beds: { hu: '3 franciaágy + 2 pótágy (gyereknek)', en: '3 double beds + 2 extra beds (for children)', de: '3 Doppelbetten + 2 Zustellbetten (für Kinder)' }
  },
  {
    id: 'apt4', priceFrom: 40000, letter: 'D', priceKey: 'Baráti', photos: 7,
    name: { hu: 'Baráti apartman', en: 'Friends’ Apartment', de: 'Freundes-Apartment' },
    guests: '4', bedrooms: 2,
    floor: 'attic', entrance: 'hall', kitchen: 'shared',
    baby: false, dog: false, cat: false,
    text: {
      hu: "Tetőtéri apartman két hálószobával, mindkettőben két különálló ággyal, ideális baráti társaságnak. Fürdőkád* és zuhany is van, a Panoráma apartmannal egybenyitható. A konyha és a folyosó közös a Panoráma apartmannal.",
      en: "An attic apartment with two bedrooms, each with two single beds, ideal for a group of friends. There is a bathtub* and a shower, and it opens up to the Panorama Apartment. The kitchen and hallway are shared with the Panorama Apartment.",
      de: "Ein Dachgeschoss-Apartment mit zwei Schlafzimmern mit je zwei Einzelbetten, ideal für Freunde. Mit Badewanne* und Dusche, verbindbar mit dem Panorama-Apartment. Küche und Flur werden mit dem Panorama-Apartment geteilt."
    },
    note: { hu: "* kizárólag kisgyermek vagy kisbaba fürdetésére alkalmas", en: "* suitable only for bathing small children or babies", de: "* nur zum Baden von Kleinkindern oder Babys geeignet" },
    beds: { hu: "4 egyszemélyes ágy", en: "4 single beds", de: "4 Einzelbetten" }
  },
  {
    id: 'apt5', priceFrom: 40000, letter: 'E', priceKey: 'Kisház', photos: 5,
    name: { hu: 'Kisház apartman', en: 'Cottage Apartment', de: 'Häuschen-Apartment' },
    guests: '4', bedrooms: 2,
    floor: 'attic', entrance: 'own', kitchen: 'tea',
    baby: false, dog: false, cat: true,
    text: {
      hu: "Saját bejáratú tetőtéri szállás a különálló kisházban, saját fürdővel és teakonyhával. Két hálószobával, mindkettőben két különálló ággyal. Egyszerű, barátságos és kedvező árú, fiataloknak, rövid balatoni kiruccanásra.",
      en: "An attic stay with its own entrance in the separate cottage, with a private bathroom and kitchenette. Two bedrooms, each with two single beds. Simple, friendly and good value, perfect for young travellers and short Balaton breaks.",
      de: "Ein Dachgeschoss-Quartier mit eigenem Eingang im separaten Häuschen, mit eigenem Bad und Teeküche. Zwei Schlafzimmer mit je zwei Einzelbetten. Einfach, freundlich und preiswert, ideal für junge Gäste und kurze Balaton-Ausflüge."
    },
    beds: { hu: '4 egyszemélyes ágy', en: '4 single beds', de: '4 Einzelbetten' }
  }
];
