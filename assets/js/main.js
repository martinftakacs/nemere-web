(function () {
  'use strict';
  var APTS = window.NEMERE_APTS, I18N = window.NEMERE_I18N;
  var LANGS = ['hu', 'en', 'de'];
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var lang = 'hu', prices = {};

  /* ---------------- Nyelv ---------------- */
  // A nyelvet az oldal címe dönti el (/ = magyar, /en/, /de/): így a Google mindhárom nyelvet külön látja.
  function pickLang() {
    var l = (document.documentElement.lang || 'hu').slice(0, 2);
    return I18N[l] ? l : 'hu';
  }
  function t(k) { return (I18N[lang] && I18N[lang][k]) || I18N.hu[k] || ''; }

  function applyLang(l, initial) {
    lang = l;
    if (!initial) {   // a szövegek már a HTML-ben vannak a megfelelő nyelven
    document.documentElement.lang = l;
    document.title = t('meta_title');
    document.querySelectorAll('[data-i18n]').forEach(function (el) { el.textContent = t(el.getAttribute('data-i18n')); });
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) { el.innerHTML = t(el.getAttribute('data-i18n-html')); });
    }
    renderCards();
    var gm = document.getElementById('grpMail');
    if (gm) gm.href = 'mailto:kenese@nemereapartmans.hu?subject=' + encodeURIComponent(t('grp_mail_subject')) + '&body=' + encodeURIComponent(t('grp_mail_body'));
    renderReviews();
    var k = document.getElementById('nemere-kereso');
    if (k) k.setAttribute('data-lang', l);
  }

  /* ---------------- Kártyák ---------------- */
  function photo(a, i, size) { return '/assets/img/' + a.letter.toLowerCase() + '-' + (i < 9 ? '0' : '') + (i + 1) + '-' + size + '.webp'; }

  function specsHtml(a) {
    return '<dl class="specs">' +
      '<div><dt>' + t('spec_floor') + '</dt><dd>' + t('floor_' + a.floor) + '</dd></div>' +
      '<div><dt>' + t('spec_entrance') + '</dt><dd>' + t('entrance_' + a.entrance) + '</dd></div>' +
      '<div><dt>' + t('spec_kitchen') + '</dt><dd>' + t('kitchen_' + a.kitchen) + '</dd></div></dl>';
  }

  var APTS_PAGE = { hu: '/apartmanok/', en: '/en/apartments/', de: '/de/apartments/' };
  function renderCards() {
    var box = document.getElementById('cards');
    if (!box) return;
    box.innerHTML = APTS.map(function (a) {
      return '<a class="card" href="' + APTS_PAGE[lang] + '#' + a.id + '">' +
        '<div class="card-photo"><img src="' + photo(a, 0, 's') + '" alt="' + a.name[lang] + '" loading="lazy"></div>' +
        '<div class="card-body"><h3>' + a.name[lang] + '</h3><span class="card-guests">' + a.guests + ' ' + t('guests') + '</span>' +
        specsHtml(a) + '<span class="card-more">' + t('card_more') + '</span></div></a>';
    }).join('');
  }

  /* ---------------- Árak a táblázatból („-tól” ár) ---------------- */
  function loadPrices() {
    if (!window.NEMERE_PRICES || !window.fetch) return;
    fetch(window.NEMERE_PRICES).then(function (r) { return r.text(); }).then(function (txt) {
      txt.split(/\r?\n/).slice(1).forEach(function (line) {
        var c = line.split(','), name = (c[0] || '').trim();
        var vals = c.slice(3, 8).map(function (v) { return parseInt(String(v).replace(/\D/g, ''), 10) || 0; }).filter(Boolean);
        if (name && vals.length) prices[name] = Math.min.apply(null, vals);
      });
      document.querySelectorAll('[data-price]').forEach(function (el) {   // „-tól” ár az apartmanok oldalán
        var v = prices[el.getAttribute('data-price')];
        if (v) { el.textContent = v.toLocaleString(lang === 'hu' ? 'hu-HU' : lang === 'de' ? 'de-DE' : 'en-GB') + ' Ft ' + t('per_night'); el.closest('[hidden]') && el.closest('[hidden]').removeAttribute('hidden'); }
      });
    }).catch(function () {});
  }

  /* ---------------- Vélemények (carousel) ---------------- */
  var reviews = [], revIdx = 0, revTimer = null, revPaused = false;
  var revSec = document.getElementById('velemenyek'), revStage = document.getElementById('revStage'), revDots = document.getElementById('revDots');

  function loadReviews() {
    var demo = window.NEMERE_DEMO && window.NEMERE_DEMO.reviews;
    var p = demo ? Promise.resolve({ reviews: demo }) :
      (window.NEMERE_ENDPOINT && window.fetch ? fetch(window.NEMERE_ENDPOINT + '?format=reviews').then(function (r) { return r.json(); }) : Promise.reject());
    p.then(function (d) { reviews = (d && d.reviews) || []; renderReviews(); }).catch(function () {});
  }
  function esc(x) { return String(x || '').replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function scoreTxt(r) {
    if (!r.score) return '';
    var n = parseFloat(String(r.score).replace(',', '.'));
    return isNaN(n) ? r.score : r.score + ' / ' + (n <= 5 ? 5 : 10);
  }
  function orderedReviews() {   // az aktuális nyelvű vélemények előre
    return reviews.slice().sort(function (a, b) { return (b.lang === lang) - (a.lang === lang); });
  }
  function renderReviews() {
    if (!revSec) return;
    if (!reviews.length) { revSec.hidden = true; return; }
    revSec.hidden = false;
    var list = orderedReviews();
    revStage.innerHTML = list.map(function (r, i) {
      var meta = [r.source, scoreTxt(r), r.date].filter(Boolean).join(' · ');
      return '<figure class="rev-item' + (i === 0 ? ' on' : '') + '"><span class="rev-mark" aria-hidden="true">“</span>' +
        '<blockquote class="rev-text' + (r.text.length > 220 ? ' long' : '') + '">' + esc(r.text) + '</blockquote>' +
        '<figcaption><div class="rev-who">' + esc(r.name) + (r.from ? ', ' + esc(r.from) : '') + '</div>' +
        (meta ? '<div class="rev-meta">' + esc(meta) + '</div>' : '') + '</figcaption></figure>';
    }).join('');
    revDots.innerHTML = list.map(function (_, i) { return '<button type="button" aria-label="' + (i + 1) + '"' + (i === 0 ? ' aria-current="true"' : '') + ' data-i="' + i + '"></button>'; }).join('');
    revDots.querySelectorAll('button').forEach(function (b) { b.onclick = function () { showReview(Number(b.getAttribute('data-i'))); restartRev(); }; });
    document.querySelector('.rev-controls').style.display = list.length > 1 ? '' : 'none';
    revIdx = 0; restartRev();
  }
  function showReview(i) {
    var items = revStage.querySelectorAll('.rev-item'), n = items.length;
    if (!n) return;
    i = (i + n) % n;
    items.forEach(function (el, j) { el.classList.toggle('out', j === revIdx && j !== i); el.classList.toggle('on', j === i); });
    revDots.querySelectorAll('button').forEach(function (b, j) { b.setAttribute('aria-current', String(j === i)); });
    revIdx = i;
  }
  function restartRev() {
    clearInterval(revTimer);
    if (reduce || reviews.length < 2) return;
    revTimer = setInterval(function () { if (!revPaused && !document.hidden) showReview(revIdx + 1); }, 7000);
  }
  if (revSec) {
    document.querySelectorAll('[data-rev]').forEach(function (b) { b.onclick = function () { showReview(revIdx + Number(b.getAttribute('data-rev'))); restartRev(); }; });
    revSec.addEventListener('mouseenter', function () { revPaused = true; });
    revSec.addEventListener('mouseleave', function () { revPaused = false; });
    revSec.addEventListener('focusin', function () { revPaused = true; });
    revSec.addEventListener('focusout', function () { revPaused = false; });
    var tx = null;
    revStage.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; revPaused = true; }, { passive: true });
    revStage.addEventListener('touchend', function (e) {
      var dx = e.changedTouches[0].clientX - tx; revPaused = false;
      if (Math.abs(dx) > 40) { showReview(revIdx + (dx < 0 ? 1 : -1)); restartRev(); }
    }, { passive: true });
  }


  /* ---------------- Képnagyító (lightbox) ---------------- */
  var lb = document.getElementById('lb'), lbImg = document.getElementById('lbImg'), lbCount = document.getElementById('lbCount');
  var lbList = [], lbI = 0;
  function lbShow(i) {
    var n = lbList.length; if (!n) return;
    lbI = (i + n) % n;
    lbImg.src = lbList[lbI].src; lbImg.alt = lbList[lbI].alt || '';
    lbCount.textContent = n > 1 ? (lbI + 1) + ' / ' + n : '';
    lb.querySelector('.lb-prev').style.display = lb.querySelector('.lb-next').style.display = n > 1 ? '' : 'none';
    [lbI + 1, lbI - 1].forEach(function (j) { var x = lbList[(j + n) % n]; if (x) { var im = new Image(); im.src = x.src; } });
  }
  function openLightbox(list, i) {
    lbList = list; lbShow(i || 0);
    if (lb.showModal) lb.showModal(); else lb.setAttribute('open', '');
    document.body.style.overflow = 'hidden';
  }
  function closeLb() { if (lb.close) lb.close(); else lb.removeAttribute('open'); }
  lb.addEventListener('close', function () { document.body.style.overflow = ''; lbImg.removeAttribute('src'); });
  lb.querySelector('.lb-close').onclick = closeLb;
  lb.querySelector('.lb-prev').onclick = function () { lbShow(lbI - 1); };
  lb.querySelector('.lb-next').onclick = function () { lbShow(lbI + 1); };
  lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb-img')) closeLb(); });
  lb.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') { e.preventDefault(); lbShow(lbI - 1); }
    if (e.key === 'ArrowRight') { e.preventDefault(); lbShow(lbI + 1); }
  });
  var lbx = null;
  lb.addEventListener('touchstart', function (e) { lbx = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  lb.addEventListener('touchend', function (e) {
    if (lbx === null) return; var dx = e.changedTouches[0].clientX - lbx; lbx = null;
    if (Math.abs(dx) > 45) lbShow(lbI + (dx < 0 ? 1 : -1));
  }, { passive: true });
  document.querySelectorAll('.gallery').forEach(function (g) {
    var btns = [].slice.call(g.querySelectorAll('button[data-full]'));
    var list = btns.map(function (b) { return { src: b.getAttribute('data-full'), alt: b.querySelector('img').alt }; });
    btns.forEach(function (b, i) { b.addEventListener('click', function () { openLightbox(list, i); }); });
  });

  /* ---------------- Fejléc, menü ---------------- */
  var top = document.getElementById('top'), burger = document.querySelector('.burger'), nav = document.getElementById('nav');
  function onScrollHeader() { top.classList.toggle('solid', window.scrollY > 40); }
  burger.addEventListener('click', function () {
    var open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  });
  nav.addEventListener('click', function (e) {
    if (e.target.tagName === 'A') { burger.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); document.body.style.overflow = ''; }
  });
  document.querySelectorAll('.lang a').forEach(function (a) {   // nyelvváltáskor maradjon ugyanazon a részen
    a.addEventListener('click', function () { if (location.hash) a.href = a.getAttribute('href') + location.hash; });
  });

  /* ---------------- Panoráma: görgetésre jobbról balra ---------------- */
  var cue = document.getElementById('panoCue');
  if (cue) cue.addEventListener('click', function () {
    window.scrollBy({ top: Math.round(window.innerHeight * 0.9), behavior: 'smooth' });
  });
  var pano = document.getElementById('pano'), panoScroll = null;
  if (pano) {
  var track = document.getElementById('panoTrack'),
    pimg = document.getElementById('panoImg'), bar = document.getElementById('panoBar');
  var pan = 0, run = 0, lastW = 0, stableH = 0;

  // A mobil böngészők címsora görgetéskor eltűnik/megjelenik, ami átméretezést okoz.
  // Csak szélességváltozásra számolunk újra, a magasságot pedig a "kis" (svh) képernyőmagasságból vesszük.
  function viewportH() {
    var probe = document.getElementById('vhProbe');
    if (!probe) {
      probe = document.createElement('div'); probe.id = 'vhProbe';
      probe.style.cssText = 'position:fixed;top:0;height:100svh;width:0;visibility:hidden;pointer-events:none';
      document.body.appendChild(probe);
    }
    return probe.offsetHeight || window.innerHeight;
  }

  function layoutPano(force) {
    if (!pimg.naturalWidth) return;
    var vw = document.documentElement.clientWidth;
    if (!force && vw === lastW && stableH) return;      // csak magasság változott (címsor) → nem nyúlunk hozzá
    lastW = vw; stableH = viewportH();
    var vh = stableH, ratio = pimg.naturalWidth / pimg.naturalHeight;
    var h = Math.max(vh, (vw * 1.4) / ratio);          // legalább 40%-kal szélesebb legyen a képernyőnél
    var w = h * ratio;
    pimg.style.height = h + 'px'; pimg.style.width = w + 'px';
    pimg.style.marginTop = ((vh - h) / 2) + 'px';
    pan = w - vw;
    run = Math.max(pan * 1.15, vh * 1.4);                // ennyi görgetés alatt fordul végig
    pano.style.height = reduce ? '' : (vh + run) + 'px';
    if (reduce) { track.style.overflowX = 'auto'; }
    onScrollPano();
  }
  function onScrollPano() {
    if (reduce || !pan) return;
    var r = pano.getBoundingClientRect();
    var p = Math.min(1, Math.max(0, -r.top / run));
    track.style.transform = 'translate3d(' + (-pan * (1 - p)) + 'px,0,0)';   // jobb széléről indul, balra fordul
    bar.style.width = (p * 100) + '%';
    pano.classList.toggle('moving', p > 0.04 && p < 0.97);
  }

  window.addEventListener('resize', function () { layoutPano(false); });
  window.addEventListener('orientationchange', function () { setTimeout(function () { layoutPano(true); }, 300); });
  if (pimg.complete) layoutPano(true); else pimg.addEventListener('load', function () { layoutPano(true); });

    panoScroll = onScrollPano;
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () { onScrollHeader(); if (panoScroll) panoScroll(); ticking = false; });
  }, { passive: true });

  /* ---------------- SZÉP-kártya: becsúszik az apartmanoknál, továbbgörgetve vagy elpöccintve kiúszik ---------------- */
  function initSzep() {
    var box = document.getElementById('szep');
    var zones = [].slice.call(document.querySelectorAll('#apartmanok, .apt-full'));
    if (!box || !zones.length || !('IntersectionObserver' in window)) return;
    var off = false; try { off = sessionStorage.getItem('nemere_szep_off') === '1'; } catch (e) {}
    if (off) return;
    var seen = new Set(), shown = false, hideT = null, scrolled = false;
    function show() {
      if (off || shown || !scrolled) return;
      shown = true; clearTimeout(hideT);
      box.hidden = false; box.classList.remove('out-l', 'out-r');
      requestAnimationFrame(function () { requestAnimationFrame(function () { box.classList.add('in'); }); });
    }
    function hide(cls) {
      if (!shown) return;
      shown = false; box.classList.remove('in', 'drag'); box.style.transform = '';
      if (cls) box.classList.add(cls);
      clearTimeout(hideT); hideT = setTimeout(function () { if (!shown) box.hidden = true; }, 750);
    }
    function dismiss(dir) {
      off = true; try { sessionStorage.setItem('nemere_szep_off', '1'); } catch (e) {}
      hide(dir === 'r' ? 'out-r' : 'out-l'); io.disconnect();
    }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) seen.add(e.target); else seen.delete(e.target); });
      if (seen.size) show(); else hide();
    }, { rootMargin: '-30% 0px -30% 0px' });
    zones.forEach(function (z) { io.observe(z); });
    window.addEventListener('scroll', function () { if (!scrolled) { scrolled = true; if (seen.size) show(); } }, { passive: true, once: true });
    box.querySelector('.szep-x').addEventListener('click', function () { dismiss('l'); });
    // elpöccintés (egér vagy ujj): vízszintes húzás 70 px felett kidobja
    var x0 = null, y0 = 0, dx = 0;
    box.addEventListener('pointerdown', function (e) {
      if (e.target.closest('.szep-x')) return;
      x0 = e.clientX; y0 = e.clientY; dx = 0; box.classList.add('drag');
      try { box.setPointerCapture(e.pointerId); } catch (er) {}
    });
    box.addEventListener('pointermove', function (e) {
      if (x0 === null) return;
      dx = e.clientX - x0;
      if (Math.abs(dx) < Math.abs(e.clientY - y0)) return;
      box.style.transform = 'translateX(' + dx + 'px) rotate(' + (dx / 30) + 'deg)';
      box.style.opacity = String(Math.max(.2, 1 - Math.abs(dx) / 300));
    });
    function end() {
      if (x0 === null) return;
      x0 = null; box.style.opacity = '';
      if (Math.abs(dx) > 70) { box.style.transform = ''; dismiss(dx > 0 ? 'r' : 'l'); }
      else { box.classList.remove('drag'); box.style.transform = ''; }
    }
    box.addEventListener('pointerup', end); box.addEventListener('pointercancel', end);
  }

  /* ---------------- Indítás ---------------- */
  document.getElementById('year').textContent = new Date().getFullYear();
  applyLang(pickLang(), true);
  onScrollHeader();
  initSzep();

  // A Google-ről érkező adatokat (árak, vélemények, foglaltság) csak akkor töltjük be,
  // amikor a látogató a megfelelő rész közelébe görget – addig a böngésző nem kapcsolódik a Google-höz.
  function whenNear(el, fn) {
    if (!el) return;
    if (!('IntersectionObserver' in window)) { fn(); return; }
    var io = new IntersectionObserver(function (es) {
      if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); fn(); }
    }, { rootMargin: '600px 0px' });
    io.observe(el);
  }
  var pricesLoaded = false, reviewsLoaded = false, keresoLoaded = false;
  function needPrices() { if (!pricesLoaded) { pricesLoaded = true; loadPrices(); } }
  window.addEventListener('scroll', needPrices, { once: true, passive: true });
  whenNear(document.getElementById('csoportok'), function () { if (!reviewsLoaded) { reviewsLoaded = true; loadReviews(); } });
  whenNear(document.getElementById('foglalas'), function () {
    var k = document.getElementById('nemere-kereso');
    if (!keresoLoaded && k && window.NemereKereso) { keresoLoaded = true; window.NemereKereso.mount(k); }
  });
})();
