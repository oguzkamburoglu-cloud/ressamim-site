#!/usr/bin/env python3
"""Değişen sayfaları IndexNow ile Bing, Yandex, Naver, Seznam'a bildirir.

Kullanım: python3 arac/indexnow.py <önceki-commit> <yeni-commit>
GitHub Actions (.github/workflows/indexnow.yml) her main birleşmesinden sonra çalıştırır.
Anahtar kökteki <anahtar>.txt dosyasıdır (herkese açık olması IndexNow'un gereği).
"""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SITE = 'https://ressamim.com/'
UC = 'https://api.indexnow.org/indexnow'


def anahtar() -> str:
    for d in KOK.glob('*.txt'):
        ad = d.stem
        if len(ad) == 32 and all(c in '0123456789abcdef' for c in ad) and d.read_text().strip() == ad:
            return ad
    sys.exit('IndexNow anahtar dosyası yok')


def degisen_adresler(once: str, sonra: str) -> list[str]:
    if not once or set(once) == {'0'}:
        return []
    cikti = subprocess.run(['git', 'diff', '--name-only', '--diff-filter=AM', once, sonra],
                           cwd=KOK, capture_output=True, text=True, check=True).stdout.split()
    adresler = []
    for yol in cikti:
        if yol == 'index.html':
            adresler.append(SITE)
        elif yol.endswith('/index.html') and not yol.startswith(('.', 'arac/')):
            adresler.append(SITE + yol[:-len('index.html')])
    return adresler


def main() -> None:
    once, sonra = sys.argv[1], sys.argv[2]
    adresler = degisen_adresler(once, sonra)
    if not adresler:
        print('Bildirilecek sayfa yok')
        return
    k = anahtar()
    for i in range(0, len(adresler), 10000):
        govde = json.dumps({'host': 'ressamim.com', 'key': k, 'keyLocation': f'{SITE}{k}.txt',
                            'urlList': adresler[i:i + 10000]}).encode()
        istek = urllib.request.Request(UC, data=govde, method='POST',
                                       headers={'Content-Type': 'application/json; charset=utf-8'})
        with urllib.request.urlopen(istek, timeout=60) as yanit:
            print(f'IndexNow: {len(adresler[i:i + 10000])} adres, yanıt {yanit.status}')


if __name__ == '__main__':
    main()
