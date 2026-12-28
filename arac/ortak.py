"""Sitenin bütün sayfalarında ortak üst çubuk ve alt bilgi (ana sayfa, etkinlikler, veliler yazıları).

Tek yerden gelir; böylece her sayfada aynı menü, aynı logo, aynı alt bilgi görünür.
Metinler arac/metin/<dil>.json içinde (menu_etkinlik, indir, menu_ac, alt_uygulama ...).
Bütün bağlantılar köke göre mutlaktır (/...), sayfanın klasörü fark etmez.
"""
import html
import json
import pathlib

KOK = pathlib.Path(__file__).resolve().parent.parent
APP_STORE = 'https://apps.apple.com/app/id6835733111'
PLAY_STORE = 'https://play.google.com/store/apps/details?id=app.cizimogretmenim.app'
DILLER = ['tr', 'en', 'zh', 'hi', 'es', 'ar', 'bn', 'fr', 'ru', 'pt', 'ur']
HTML_DIL = {'zh': 'zh-Hans'}
METIN = {d: json.loads((KOK / 'arac' / 'metin' / f'{d}.json').read_text(encoding='utf-8')) for d in DILLER}

_IKON = {
    'dunya': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
    'ara': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'kapat': '<path d="M6 6l12 12M18 6L6 18"/>',
    'elma': '<path d="M16.4 12.6c0-2 1.6-3 1.7-3.1-1-1.4-2.4-1.6-2.9-1.6-1.2-.1-2.4.7-3 .7-.6 0-1.6-.7-2.6-.7A3.9 3.9 0 0 0 6.3 10c-1.4 2.4-.4 6 1 8 .7 1 1.5 2 2.5 2s1.4-.6 2.6-.6 1.5.6 2.6.6 1.7-1 2.4-2c.8-1.1 1.1-2.2 1.1-2.3 0 0-2.1-.8-2.1-3.1zM14.5 6.4c.5-.7.9-1.6.8-2.5-.8 0-1.8.5-2.3 1.2-.5.6-1 1.5-.8 2.4.9.1 1.8-.4 2.3-1.1z" fill="currentColor" stroke="none"/>',
    'ok': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'kalem': '<path d="M15 4l5 5L9 20H4v-5L15 4zM13 6l5 5"/>',
    'indir': '<path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/>',
    'gplay': '<g stroke="none"><path d="M4 2.6L13.3 12 4 21.4c-.3-.2-.5-.6-.5-1V3.6c0-.4.2-.8.5-1z" fill="#4285F4"/>'
             '<path d="M4 2.6c.4-.3 1-.3 1.5 0l11 6.3-3.2 3.1z" fill="#34A853"/>'
             '<path d="M4 21.4l9.3-9.4 3.2 3.1-11 6.3c-.5.3-1.1.3-1.5 0z" fill="#EA4335"/>'
             '<path d="M16.5 8.9l3.5 2c.8.5.8 1.7 0 2.2l-3.5 2L13.3 12z" fill="#FBBC04"/></g>',
}


def ikon(ad):
    """Simgeler tek dosyada (/ikon.svg, ikon_dosyasi_yaz() yazar): her sayfada yol verisi tekrar etmesin."""
    return f'<svg aria-hidden="true"><use href="/ikon.svg#{ad}"/></svg>'


def ikon_dosyasi_yaz():
    semboller = ''.join(
        f'<symbol id="{ad}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
        f'stroke-linecap="round" stroke-linejoin="round">{yol}</symbol>' for ad, yol in _IKON.items())
    (KOK / 'ikon.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg">{semboller}</svg>\n', encoding='utf-8')


MARKA_TR = 'Ressamım'
MARKA = 'DrawTeach'


def marka(dil):
    """Sitede görünen marka adı: Türkçede Ressamım, diğer dillerde DrawTeach (Oguz, 26 Aralık 2026).
    Alan adı (ressamim.com), adresler ve kodlar değişmez."""
    return MARKA_TR if dil == 'tr' else MARKA


def ana(dil):
    return '/' if dil == 'tr' else f'/{dil}/'


def etkinlik_kok(dil):
    if dil == 'tr':
        return '/boyama-sayfalari/'
    import etkinlik_dil as ED
    return f'/{dil}/{ED.UI[dil]["kok"]}/'


def menu_ogeleri(dil):
    """(anahtar, metin, adres) — her sayfada aynı sıra."""
    m = METIN[dil]
    a = ana(dil)
    import veliler_dil as VD
    veliler = '/veliler/' if dil == 'tr' else (VD.hub_yol(dil) if dil in VD.diller_olan() else f'{a}#ebeveyn')
    # Özellikler (Oguz, 26 Ara 2026: "bütün özellikleri tanıtacak videolar ekle"): ayrı sayfa, Nasıl çalışır'ın arkasında.
    import ozellik_veri as OZ
    return _ozel_ekle(dil, [
            ('nasil', m['menu_nasil'], f'{a}#nasil'), ('ozellik', OZ.METIN[dil]['menu'], OZ.hub_yol(dil)),
            ('uyelik', m['menu_uyelik'], f'{a}#uyelik'),
            ('veliler', m['menu_ebeveyn'], veliler), ('etkinlik', m['menu_etkinlik'], etkinlik_kok(dil)),
            ('sss', m['menu_sss'], f'{a}#sss')])


def _ozel_ekle(dil, ogeler):
    """Özel Günler (Oguz, 14 Ara 2026: ayrı sayfa, menüden ulaşılsın): o dilde özel gün sayfası varsa
    Hazır Şablonlar'ın hemen arkasına eklenir."""
    import ozel_gun_veri as OV
    if dil in OV.tum_diller():
        i = next(k for k, o in enumerate(ogeler) if o[0] == 'etkinlik') + 1
        ogeler.insert(i, ('ozel', OV.UI[dil]['menu'], OV.hub_yol(dil)))
    # Sınıf Paketleri (Oguz, 17 Ara 2026: "sınıf paketlerini sen hazırla ve siteye ekle"): bütün dillerde, Özel Günler'in arkasında
    import sinif_paketi_veri as SPV
    i = max(k for k, o in enumerate(ogeler) if o[0] in ('etkinlik', 'ozel')) + 1
    ogeler.insert(i, ('paket', SPV.UI[dil]['menu'], SPV.hub_yol(dil)))
    # Sanat Kütüphanesi (Oguz, 19 Ara 2026: kütüphane planının çizim-resim alanları): o dilde sayfası varsa Hazır Şablonlar'ın arkasında
    import sanat_veri as SV
    if dil in SV.tum_diller():
        i = next(k for k, o in enumerate(ogeler) if o[0] == 'etkinlik') + 1
        ogeler.insert(i, ('sanat', SV.UI[dil]['menu'], SV.hub_yol(dil)))
    return ogeler


_ETK_SAYI = []


def etkinlik_sayisi():
    """Yazdırılabilir sayfa sayısı (bir kez hesaplanır)."""
    if not _ETK_SAYI:
        import etkinlik as ETK
        _ETK_SAYI.append(sum(len(t['ogeler']) for t in ETK.TURLER))
    return _ETK_SAYI[0]


def app_store_dugme(dil, sinif='app-store'):
    m = METIN[dil]
    e = html.escape
    return (f'<a class="{sinif}" href="{APP_STORE}" aria-label="{e(m["as_tam"])}">{ikon("elma")}'
            f'<span><small>{e(m["as_ust"])}</small>App Store</span></a>')


def play_dugme(dil, sinif='app-store google-play'):
    m = METIN[dil]
    e = html.escape
    return (f'<a class="{sinif}" href="{PLAY_STORE}" aria-label="{e(m["gp_tam"])}">{ikon("gplay")}'
            f'<span><small>{e(m["gp_ust"])}</small>Google Play</span></a>')


def magaza_dugmeleri(dil, sinif='magaza-ikili'):
    """İki mağaza düğmesi yan yana (App Store + Google Play): sitenin her yerinde aynı."""
    return f'<div class="{sinif}">{app_store_dugme(dil)}{play_dugme(dil)}</div>'


def ust_cubuk(dil, aktif=None, dil_adresi=None, serit=True):
    """Üst çubuk. aktif: menu_ogeleri anahtarı. dil_adresi(d): o dilde aynı sayfanın adresi (yoksa ana sayfa)."""
    e = html.escape
    m = METIN[dil]
    dil_adresi = dil_adresi or ana

    def baglanti(k, metin, adres):
        cur = ' aria-current="page"' if k == aktif else ''
        return f'<a href="{adres}"{cur}>{e(metin)}</a>'
    menu = ''.join(baglanti(*o) for o in menu_ogeleri(dil))
    diller = ''.join(
        f'<li><a href="{dil_adresi(d)}" lang="{HTML_DIL.get(d, d)}"'
        f'{" aria-current=\"page\"" if d == dil else ""}>{e(METIN[d]["ad"])}<small>{d.upper()}</small></a></li>'
        for d in DILLER)
    # Sitenin ana teması uygulama (Oguz, 12 Ara): Hazır Şablonlar menüde sıradan bir bağlantı, üstte şerit yok.
    serit = ''
    return f'''<header class="cubuk">
  <div class="kap">
    <a class="marka" href="{ana(dil)}"><img src="/simge.png" alt="" width="38" height="38">{marka(dil)}</a>
    <nav class="menu" aria-label="{e(m["menu_ac"])}">{menu}</nav>
    <details class="dil">
      <summary aria-label="{e(m["dil_etiket"])}">{ikon("dunya")}{dil.upper()}</summary>
      <ul>{diller}</ul>
    </details>
    <a class="indir" href="{APP_STORE}" data-play="{PLAY_STORE}">{ikon("indir")}<span>{e(m["indir"])}</span></a>
    <details class="mobil-menu">
      <summary aria-label="{e(m["menu_ac"])}"><span class="ac">{ikon("menu")}</span><span class="kapa">{ikon("kapat")}</span></summary>
      <nav class="panel" aria-label="{e(m["menu_ac"])}">{menu}{magaza_dugmeleri(dil)}</nav>
    </details>
  </div>
</header>'''


def alt_bilgi(dil, turler, dil_adresi=None, dil_satiri=True):
    """Alt bilgi. turler: [(ad, adres)] etkinlik türleri (etkinlik.py verir)."""
    e = html.escape
    m = METIN[dil]
    dil_adresi = dil_adresi or ana
    a = ana(dil)
    gizlilik = '/gizlilik/' + m['gizlilik_capa']
    etk = ''.join(f'<li><a href="{h}">{e(ad)}</a></li>' for ad, h in turler)
    uyg = [(m['menu_nasil'], f'{a}#nasil'), (m['menu_ucretsiz'], f'{a}#ucretsiz'), (m['menu_uyelik'], f'{a}#uyelik'),
           (m['menu_sss'], f'{a}#sss')]
    if dil == 'tr':
        uyg.append(('Veliler için yazılar', '/veliler/'))
    uyg = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in uyg)
    diller = ' '.join(
        f'<a href="{dil_adresi(d)}" lang="{HTML_DIL.get(d, d)}"{" aria-current=\"page\"" if d == dil else ""}>{e(METIN[d]["ad"])}</a>'
        for d in DILLER)
    return f'''<footer class="alt">
  <div class="kap">
    <div class="sutunlar">
      <div class="tanit">
        <a class="marka" href="{a}"><img src="/simge.png" alt="" width="38" height="38" loading="lazy">{marka(dil)}</a>
        <p>{e(m["og_aciklama"])}</p>
        {magaza_dugmeleri(dil)}
      </div>
      <nav class="etk-sutun" aria-label="{e(m["menu_etkinlik"])}"><h2><a href="{etkinlik_kok(dil)}">{e(m["menu_etkinlik"])}</a></h2><ul class="iki">{etk}</ul></nav>
      <nav aria-label="{e(m["alt_uygulama"])}"><h2>{e(m["alt_uygulama"])}</h2><ul>{uyg}</ul></nav>
      <nav aria-label="{e(m["alt_destek"])}"><h2>{e(m["alt_destek"])}</h2><ul><li><a href="mailto:destek@ressamim.com">destek@ressamim.com</a></li><li><a href="{gizlilik}">{e(m["alt_gizlilik"])}</a></li></ul></nav>
    </div>
    <div class="taban">
      <span>© 2026 {marka(dil)}</span>
      {f'<nav class="diller" aria-label="{e(m["dil_etiket"])}">{diller}</nav>' if dil_satiri else ''}
    </div>
  </div>
</footer>'''
