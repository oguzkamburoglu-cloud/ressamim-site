#!/usr/bin/env python3
"""sitemap.xml (dizin), dile göre sitemap-<dil>.xml ve robots.txt üretir.

Sitedeki bütün index.html sayfalarını tarar (noindex olanlar hariç).
Dil sayfaları (kök + /<dil>/) birbirine hreflang ile bağlanır.
Son değişiklik tarihi git geçmişinden alınır.

Kullanım: python3 arac/site_haritasi.py  (uret.py de sonunda çağırır)
"""
import re
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

KOK = Path(__file__).resolve().parent.parent
SITE = 'https://ressamim.com/'
DILLER = ['tr', 'en', 'zh', 'hi', 'es', 'ar', 'bn', 'fr', 'ru', 'pt', 'ur']
HREFLANG = {'zh': 'zh-Hans'}


def dil_adresi(d: str) -> str:
    return SITE if d == 'tr' else f'{SITE}{d}/'


def son_degisiklik(dosya: Path) -> str | None:
    try:
        cikti = subprocess.run(
            ['git', 'log', '-1', '--format=%cs', '--', str(dosya.relative_to(KOK))],
            cwd=KOK, capture_output=True, text=True, check=False).stdout.strip()
    except OSError:
        return None
    return cikti or None


def sayfalar() -> list[tuple[str, Path]]:
    sonuc = []
    for dosya in sorted(KOK.rglob('index.html')):
        goreli = dosya.relative_to(KOK)
        if goreli.parts[0].startswith('.'):
            continue
        metin = dosya.read_text(encoding='utf-8', errors='ignore')
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', metin) or 'http-equiv="refresh"' in metin:
            continue  # dizine girmeyen ya da başka adrese yönlendiren sayfa
        yol = '' if len(goreli.parts) == 1 else '/'.join(goreli.parts[:-1]) + '/'
        sonuc.append((SITE + yol, dosya))
    return sonuc


def adres_dili(adres: str) -> str:
    ilk = adres[len(SITE):].split('/', 1)[0]
    return ilk if ilk in DILLER and ilk != 'tr' else 'tr'


def harita(adresler: list[tuple[str, Path]]) -> str:
    dil_sayfalari = {dil_adresi(d) for d in DILLER}
    satirlar = ['<?xml version="1.0" encoding="UTF-8"?>',
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
                '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for adres, dosya in adresler:
        satirlar.append('  <url>')
        satirlar.append(f'    <loc>{escape(adres)}</loc>')
        tarih = son_degisiklik(dosya)
        if tarih:
            satirlar.append(f'    <lastmod>{tarih}</lastmod>')
        if adres in dil_sayfalari:
            for d in DILLER:
                satirlar.append(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG.get(d, d)}" '
                                f'href="{dil_adresi(d)}"/>')
            satirlar.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{dil_adresi("en")}"/>')
        satirlar.append('  </url>')
    satirlar.append('</urlset>')
    return '\n'.join(satirlar) + '\n'


def dizin(adlar: list[str]) -> str:
    satirlar = ['<?xml version="1.0" encoding="UTF-8"?>',
                '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    satirlar += [f'  <sitemap><loc>{SITE}{ad}</loc></sitemap>' for ad in adlar]
    satirlar.append('</sitemapindex>')
    return '\n'.join(satirlar) + '\n'


def main() -> None:
    # Dile göre ayrı site haritaları + sitemap.xml dizini. Tek dosya 50.000 adreste dolardı;
    # dile göre bölmek Search Console'da her dilin dizine girme oranını ayrı gösterir.
    gruplar: dict[str, list] = {d: [] for d in DILLER}
    for adres, dosya in sayfalar():
        gruplar[adres_dili(adres)].append((adres, dosya))
    adlar = []
    for d in DILLER:
        if gruplar[d]:
            ad = f'sitemap-{d}.xml'
            (KOK / ad).write_text(harita(gruplar[d]), encoding='utf-8')
            adlar.append(ad)
    (KOK / 'sitemap.xml').write_text(dizin(adlar), encoding='utf-8')
    (KOK / 'robots.txt').write_text(
        f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n', encoding='utf-8')
    print('sitemap.xml (dizin) + ' + ', '.join(adlar) + ', robots.txt')


if __name__ == '__main__':
    main()
