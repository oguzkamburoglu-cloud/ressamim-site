// Ressamım · küçük etkileşimler: sessiz otomatik oynatma, ses düğmeleri, vitrin sekmeleri, beliren bölümler.
(function () {
  var d = document, kok = d.documentElement;
  kok.classList.remove('js-yok');
  var azHareket = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gozcu = 'IntersectionObserver' in window;

  // Üst çubuk: kaydırınca alt çizgi.
  var cubuk = d.querySelector('.cubuk');
  var kaydir = function () { if (cubuk) cubuk.classList.toggle('kaydi', window.scrollY > 8); };
  window.addEventListener('scroll', kaydir, { passive: true }); kaydir();

  // Google Play bağlantılarına kaynak etiketi: Play Console'da "Edinme raporu"nda site trafiği ayrı görünür.
  // Örn. utm_source=ressamim.com, utm_medium=site, utm_campaign=<sayfanın ilk klasörü>.
  var bolum = (location.pathname.split('/').filter(Boolean)[0] || 'ana');
  var etiket = 'utm_source%3Dressamim.com%26utm_medium%3Dsite%26utm_campaign%3D' + encodeURIComponent(encodeURIComponent(bolum));
  function etiketle(u) { return (u && u.indexOf('play.google.com/store/apps/details') > -1 && u.indexOf('referrer=') < 0) ? u + '&referrer=' + etiket : u; }
  d.querySelectorAll('a[href*="play.google.com/store/apps/details"]').forEach(function (a) { a.href = etiketle(a.getAttribute('href')); });
  d.querySelectorAll('a[data-play]').forEach(function (a) { a.setAttribute('data-play', etiketle(a.getAttribute('data-play'))); });

  // Üstteki "İndir": Android'de Google Play'e, diğer cihazlarda App Store'a gider.
  if (/android/i.test(navigator.userAgent)) {
    d.querySelectorAll('a.indir[data-play]').forEach(function (a) { a.href = a.getAttribute('data-play'); });
  }

  // Alt mağaza şeridi (Oguz, 29 Ara: "hem Play hem App Store öne çıkar sitede"): sayfa kaydırılınca ya da
  // PDF/PNG indirilince ya da yazdırılınca altta iki mağaza düğmesi belirir. Android'de Google Play, iPhone'da
  // App Store önde. Altbilgi görününce gizlenir; kapatılırsa o oturumda bir daha çıkmaz. Hiçbir veri gönderilmez.
  // Play bağlantısında utm_medium=serit: Play Console'da şeritten gelenler ayrı görünür.
  (function () {
    var kaynak = d.querySelector('.alt .magaza-ikili') || d.querySelector('.magaza-ikili');
    var KEY = 'ressamim-serit-kapali';
    try { if (sessionStorage.getItem(KEY)) return; } catch (e) {}
    if (!kaynak) return;
    var dil = (kok.getAttribute('lang') || 'tr').slice(0, 2).toLowerCase();
    var Y = {
      tr: ['Ressamım: sesli çizim öğretmeni, 4–12 yaş', 'Kapat'],
      en: ['Ressamım: a drawing teacher that talks, ages 4–12', 'Close'],
      es: ['Ressamım: un profe de dibujo que habla, de 4 a 12 años', 'Cerrar'],
      pt: ['Ressamım: um professor de desenho que fala, 4 a 12 anos', 'Fechar'],
      fr: ['Ressamım : un prof de dessin qui parle, 4 à 12 ans', 'Fermer'],
      ru: ['Ressamım: говорящий учитель рисования, 4–12 лет', 'Закрыть'],
      ar: ['Ressamım: معلّم رسم يتكلم، من 4 إلى 12 سنة', 'إغلاق'],
      ur: ['Ressamım: بولنے والا ڈرائنگ استاد، 4 سے 12 سال', 'بند کریں'],
      hi: ['Ressamım: बोलकर सिखाने वाला ड्रॉइंग टीचर, 4–12 साल', 'बंद करें'],
      bn: ['Ressamım: কথা বলা আঁকার শিক্ষক, ৪–১২ বছর', 'বন্ধ করুন'],
      zh: ['Ressamım：会说话的绘画老师，4–12 岁', '关闭']
    }[dil] || null;
    if (!Y) Y = ['Ressamım', 'Close'];
    var serit = d.createElement('aside');
    serit.className = 'magaza-serit';
    serit.setAttribute('aria-label', Y[0]);
    var ic = d.createElement('div'); ic.className = 'ic';
    var simge = d.createElement('img'); simge.src = '/simge.png'; simge.alt = ''; simge.width = 44; simge.height = 44;
    var yazi = d.createElement('p'); yazi.textContent = Y[0];
    var dugmeler = kaynak.cloneNode(true);
    dugmeler.querySelectorAll('a[href*="play.google.com"]').forEach(function (a) {
      a.href = a.href.replace('utm_medium%3Dsite', 'utm_medium%3Dserit');
    });
    var android = /android/i.test(navigator.userAgent);
    var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (/macintosh/i.test(navigator.userAgent) && 'ontouchend' in d);
    if (android) serit.classList.add('android');
    if (ios) serit.classList.add('ios');
    var kapat = d.createElement('button'); kapat.type = 'button'; kapat.className = 'kapat'; kapat.setAttribute('aria-label', Y[1]); kapat.textContent = '×';
    ic.appendChild(simge); ic.appendChild(yazi); ic.appendChild(dugmeler); ic.appendChild(kapat);
    serit.appendChild(ic);
    d.body.appendChild(serit);
    var istendi = false, altGorunur = false;
    function guncelle() {
      var ac = (istendi || window.scrollY > 500) && !altGorunur;
      serit.classList.toggle('acik', ac);
      kok.classList.toggle('serit-acik', ac);
    }
    window.addEventListener('scroll', guncelle, { passive: true });
    // Sayfadaki öteki mağaza düğmeleri (giriş, uygulama kutusu, altbilgi) görünürken şerit çekilir: aynı düğme iki kez görünmesin.
    var gorunen = 0, izlenen = d.querySelectorAll('footer.alt, .magaza-ikili:not(.magaza-serit *), .uyg-mini');
    if (gozcu) {
      var gz = new IntersectionObserver(function (g) {
        g.forEach(function (e) { gorunen += e.isIntersecting ? 1 : (e.target._gorundu ? -1 : 0); e.target._gorundu = e.isIntersecting; });
        altGorunur = gorunen > 0; guncelle();
      });
      izlenen.forEach(function (x) { if (!serit.contains(x)) gz.observe(x); });
    }
    d.querySelectorAll('.indirme a, .indirme button, a[download]').forEach(function (a) {
      a.addEventListener('click', function () {
        istendi = true; guncelle();
        serit.classList.remove('vurgu'); void serit.offsetWidth; serit.classList.add('vurgu');
      });
    });
    kapat.addEventListener('click', function () {
      serit.remove(); kok.classList.remove('serit-acik');
      try { sessionStorage.setItem(KEY, '1'); } catch (e) {}
    });
    guncelle();
  })();

  // Dar ekran menüsü ve dil listesi: bir bağlantıya basınca ya da dışarı tıklayınca kapanır.
  d.querySelectorAll('.mobil-menu a, .dil a').forEach(function (a) {
    a.addEventListener('click', function () { var m = a.closest('details'); if (m) m.open = false; });
  });
  d.addEventListener('click', function (o) {
    d.querySelectorAll('.mobil-menu[open], .dil[open]').forEach(function (m) { if (!m.contains(o.target)) m.open = false; });
  });

  // Videolar: görünürken sessiz oynar.
  function oynat(v) { if (!v.hidden && !azHareket) { var p = v.play(); if (p) p.catch(function () { v.controls = true; }); } }
  var videolar = d.querySelectorAll('video[data-oto]');
  videolar.forEach(function (v) {
    v.muted = true;
    if (azHareket) { v.controls = true; return; }
    if (gozcu) {
      new IntersectionObserver(function (g) { g.forEach(function (e) { e.isIntersecting ? oynat(v) : v.pause(); }); }, { threshold: 0.35 }).observe(v);
    } else { oynat(v); }
  });

  // Giriş: telefonda 5 dersin videosu sırayla döner; noktalarla elle de seçilir.
  var hero = d.querySelector('video[data-liste]');
  if (hero) {
    var noktalar = Array.prototype.slice.call(d.querySelectorAll('.nokta'));
    var heroAd = d.querySelector('.hero-ad');
    var sira = 0;
    var gecis = function (i) {
      sira = (i + noktalar.length) % noktalar.length;
      var n = noktalar[sira];
      noktalar.forEach(function (x) { x === n ? x.setAttribute('aria-current', 'true') : x.removeAttribute('aria-current'); });
      hero.classList.add('degisiyor'); if (heroAd) heroAd.classList.add('degisiyor');
      setTimeout(function () {
        hero.poster = n.getAttribute('data-poster');
        hero.src = n.getAttribute('data-src');
        hero.load();
        if (heroAd) { heroAd.textContent = n.getAttribute('data-ad'); heroAd.classList.remove('degisiyor'); }
        hero.classList.remove('degisiyor');
        if (!azHareket) { var p = hero.play(); if (p) p.catch(function () {}); }
      }, 250);
    };
    hero.addEventListener('ended', function () { gecis(sira + 1); });
    noktalar.forEach(function (n, i) { n.addEventListener('click', function () { gecis(i); }); });
  }

  // Ses düğmeleri: girişteki telefon (öğretmenin sesi) ve vitrindeki telefon (seçili sekmenin videosu).
  // Tarayıcılar sesli videoyu kendiliğinden başlatmaz; ses ancak ziyaretçi düğmeye basınca açılır.
  // Bir yerde ses açılınca öbüründeki kapanır: iki ses üst üste binmesin.
  var sesDugmeleri = Array.prototype.slice.call(d.querySelectorAll('[data-ses]'));
  function sesHedefi(b) {
    var k = b.getAttribute('data-ses');
    return k === 'vitrin' ? d.querySelector('.vitrin video:not([hidden])') : d.getElementById(k);
  }
  function sesDurumu(b, acik) {
    b.querySelector('.yazi').textContent = b.getAttribute(acik ? 'data-kapali' : 'data-acik');
    b.setAttribute('aria-pressed', acik ? 'true' : 'false');
  }
  sesDugmeleri.forEach(function (b) {
    b.addEventListener('click', function () {
      var ac = b.getAttribute('aria-pressed') !== 'true';
      d.querySelectorAll('video').forEach(function (v) { v.muted = true; });
      sesDugmeleri.forEach(function (x) { sesDurumu(x, false); });
      if (ac) {
        var v = sesHedefi(b);
        if (v) { v.muted = false; v.currentTime = 0; var p = v.play(); if (p) p.catch(function () {}); }
        sesDurumu(b, true);
      }
    });
  });
  var vitrinSesi = d.querySelector('[data-ses="vitrin"]');

  // Vitrin: sekme seçilince yanındaki telefonda o bölümün videosu oynar.
  var sekmeler = Array.prototype.slice.call(d.querySelectorAll('.sekme'));
  function sec(s, odak) {
    sekmeler.forEach(function (x) {
      var secili = x === s;
      x.setAttribute('aria-selected', secili ? 'true' : 'false');
      x.parentNode.classList.toggle('secili', secili);
      x.tabIndex = secili ? 0 : -1;
      var v = d.getElementById(x.getAttribute('aria-controls'));
      v.hidden = !secili;
      // Vitrinin sesi açıksa yeni sekmenin videosu da sesli başlar.
      v.muted = !(secili && vitrinSesi && vitrinSesi.getAttribute('aria-pressed') === 'true');
      if (secili) { v.currentTime = 0; oynat(v); } else { v.pause(); }
    });
    if (odak) s.focus();
  }
  sekmeler.forEach(function (s, i) {
    s.addEventListener('click', function () { sec(s); });
    s.addEventListener('keydown', function (e) {
      var k = e.key, n = sekmeler.length, j = -1;
      if (k === 'ArrowDown' || k === 'ArrowRight') j = (i + 1) % n;
      if (k === 'ArrowUp' || k === 'ArrowLeft') j = (i - 1 + n) % n;
      if (k === 'Home') j = 0;
      if (k === 'End') j = n - 1;
      if (j >= 0) { e.preventDefault(); sec(sekmeler[j], true); }
    });
  });

  // Bölümler kaydırdıkça belirir.
  var belirler = d.querySelectorAll('.belir');
  if (gozcu && !azHareket) {
    var g = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('goster'); g.unobserve(e.target); } });
    }, { threshold: 0.12 });
    belirler.forEach(function (b) { g.observe(b); });
  } else { belirler.forEach(function (b) { b.classList.add('goster'); }); }

  // Dil menüsü: dışarı tıklayınca kapanır.
  var dil = d.querySelector('.dil');
  d.addEventListener('click', function (e) { if (dil && dil.open && !dil.contains(e.target)) dil.open = false; });
})();

// Yılbaşı teması: /yilbasi.js 8 Ocak 2027'de kendiliğinden kapanır. Kaldırırken bu satırı sil.
(function () { var s = document.createElement('script'); s.src = '/yilbasi.js'; s.defer = true; document.head.appendChild(s); })();
