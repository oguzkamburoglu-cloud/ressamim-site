// Ressamım · Hazır Şablonlar araması: dizin ilk dokunuşta yüklenir, aksan ve büyük/küçük harf fark etmez.
(function () {
  var f = document.querySelector('form.ara');
  if (!f) return;
  var girdi = f.querySelector('input'), kutu = document.querySelector('.ara-sonuc'), dizin = null, yukleniyor = null, sonuclar = [], gosterilen = 0, ADIM = 24;
  function sade(s) {
    return s.toLocaleLowerCase().replace(/ı/g, 'i').replace(/İ/g, 'i').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  }
  function yukle() {
    if (!yukleniyor) yukleniyor = fetch(f.dataset.dizin).then(function (c) { return c.json(); }).then(function (d) {
      dizin = d.map(function (o) { return { o: o, ad: sade(o[0]), hepsi: sade(o[0] + ' ' + o[1] + ' ' + o[2]) }; });
    });
    return yukleniyor;
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function kart(o) {
    return '<li><a class="kart" href="' + o[3] + '"><span class="resim"><img src="' + o[4] + '" width="397" height="561" alt="" loading="lazy"></span>' +
      '<h3>' + esc(o[0]) + '</h3><p>' + esc(o[1] + ' · ' + o[2]) + '</p></a></li>';
  }
  function ciz() {
    var ust = '<p class="ara-sayi">' + (sonuclar.length ? esc(f.dataset.sonuc.replace('{n}', sonuclar.length)) : esc(f.dataset.yok)) + '</p>';
    var liste = sonuclar.slice(0, gosterilen).map(kart).join('');
    var daha = sonuclar.length > gosterilen ? '<button type="button" class="dugme ikinci daha">' + esc(f.dataset.daha) + '</button>' : '';
    kutu.innerHTML = ust + (liste ? '<ul class="sayfa-izgara">' + liste + '</ul>' : '') + daha;
  }
  function ara() {
    var q = sade(girdi.value);
    if (!q) { kutu.hidden = true; kutu.innerHTML = ''; return; }
    yukle().then(function () {
      if (sade(girdi.value) !== q) return;
      var kelimeler = q.split(' ');
      sonuclar = [];
      dizin.forEach(function (k) {
        if (!kelimeler.every(function (w) { return k.hepsi.indexOf(w) >= 0; })) return;
        var puan = k.ad.indexOf(q) === 0 ? 0 : (' ' + k.ad).indexOf(' ' + kelimeler[0]) >= 0 ? 1 : k.ad.indexOf(kelimeler[0]) >= 0 ? 2 : 3;
        sonuclar.push([puan, k.o]);
      });
      sonuclar.sort(function (a, b) { return a[0] - b[0]; });
      sonuclar = sonuclar.map(function (x) { return x[1]; });
      gosterilen = ADIM;
      kutu.hidden = false;
      ciz();
    });
  }
  var zaman;
  girdi.addEventListener('focus', yukle, { once: true });
  girdi.addEventListener('input', function () { clearTimeout(zaman); zaman = setTimeout(ara, 120); });
  f.addEventListener('submit', function (o) { o.preventDefault(); clearTimeout(zaman); ara(); girdi.blur(); });
  kutu.addEventListener('click', function (o) {
    if (o.target.closest('.daha')) { gosterilen += ADIM; ciz(); }
  });
  var q0 = new URLSearchParams(location.search).get('q');
  if (q0) { girdi.value = q0; ara(); }
})();
