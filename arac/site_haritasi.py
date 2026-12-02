#!/usr/bin/env python3
"""sitemap.xml ve robots.txt üretir.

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
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', metin):
            continue
        yol = '' if len(goreli.parts) == 1 else '/'.join(goreli.parts[:-1]) + '/'
        sonuc.append((SITE + yol, dosya))
    return sonuc


def harita() -> str:
    dil_sayfalari = {dil_adresi(d) for d in DILLER}
    satirlar = ['<?xml version="1.0" encoding="UTF-8"?>',
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
                '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for adres, dosya in sayfalar():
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


def main() -> None:
    (KOK / 'sitemap.xml').write_text(harita(), encoding='utf-8')
    (KOK / 'robots.txt').write_text(
        f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n', encoding='utf-8')
    print('sitemap.xml, robots.txt')


if __name__ == '__main__':
    main()
