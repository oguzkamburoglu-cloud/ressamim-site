#!/usr/bin/env python3
"""11 dilli 404 sayfası (404.html). GitHub Pages bulunamayan her adreste bunu gösterir.

Dil, adresin ilk parçasından (/en/, /ar/ ...) ya da tarayıcı dilinden seçilir.
Arama kutusu o dilin Hazır Şablonlar sayfasındaki aramaya (?q=) gider.
Kullanım: python3 arac/sayfa_404.py  (etkinlik.py de sonunda çalıştırır)
"""
import html
import json
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / 'arac'))
import etkinlik_dil as ED  # noqa: E402

# (başlık, açıklama, ara düğmesi, ana sayfa, şablonlar, kutu ipucu)
METIN = {
    'tr': ('Bu sayfayı bulamadık', 'Adres değişmiş ya da yanlış yazılmış olabilir. Aradığın boyama sayfasını buradan bulabilirsin.', 'Ara', 'Ana sayfa', 'Hazır şablonlar', 'kedi, dinozor, mandala…'),
    'en': ("We couldn't find this page", 'The address may have changed or been mistyped. You can find the coloring page you want here.', 'Search', 'Home', 'Printables', 'cat, dinosaur, mandala…'),
    'es': ('No encontramos esta página', 'Puede que la dirección haya cambiado o esté mal escrita. Busca aquí el dibujo que quieres.', 'Buscar', 'Inicio', 'Para imprimir', 'gato, dinosaurio, mandala…'),
    'fr': ('Page introuvable', "L'adresse a peut-être changé ou contient une faute. Cherchez ici le coloriage que vous voulez.", 'Rechercher', 'Accueil', 'À imprimer', 'chat, dinosaure, mandala…'),
    'pt': ('Não encontramos esta página', 'O endereço pode ter mudado ou estar escrito errado. Procure aqui o desenho que você quer.', 'Pesquisar', 'Início', 'Para imprimir', 'gato, dinossauro, mandala…'),
    'ru': ('Страница не найдена', 'Возможно, адрес изменился или в нём опечатка. Найдите нужную раскраску здесь.', 'Найти', 'Главная', 'Для печати', 'кошка, динозавр, мандала…'),
    'zh': ('找不到这个页面', '网址可能已更改或输入有误。可以在这里搜索你想要的涂色页。', '搜索', '首页', '可打印资源', '猫、恐龙、曼陀罗…'),
    'hi': ('यह पेज नहीं मिला', 'पता बदल गया होगा या गलत लिखा गया है। अपना रंग भरने वाला पेज यहाँ खोजें।', 'खोजें', 'मुख्य पेज', 'प्रिंट करने योग्य', 'बिल्ली, डायनासोर, मंडला…'),
    'bn': ('পাতাটি পাওয়া যায়নি', 'ঠিকানা বদলে গেছে বা ভুল লেখা হয়েছে। আপনার রং করার পাতা এখানে খুঁজুন।', 'খুঁজুন', 'মূল পাতা', 'প্রিন্টযোগ্য', 'বিড়াল, ডাইনোসর, মন্ডালা…'),
    'ar': ('لم نجد هذه الصفحة', 'ربما تغيّر العنوان أو كُتب خطأً. ابحث هنا عن صفحة التلوين التي تريدها.', 'ابحث', 'الرئيسية', 'للطباعة', 'قطة، ديناصور، ماندالا…'),
    'ur': ('یہ صفحہ نہیں ملا', 'شاید پتہ بدل گیا ہے یا غلط لکھا گیا ہے۔ اپنا رنگ بھرنے والا صفحہ یہاں تلاش کریں۔', 'تلاش', 'مرکزی صفحہ', 'پرنٹ کے لیے', 'بلی، ڈائنوسار، منڈلا…'),
}


def main() -> None:
    veri = {}
    for d, m in METIN.items():
        ana = '/' if d == 'tr' else f'/{d}/'
        kok = '/boyama-sayfalari/' if d == 'tr' else f'/{d}/{ED.UI[d]["kok"]}/'
        veri[d] = {'m': m, 'ana': ana, 'kok': kok, 'rtl': d in ('ar', 'ur')}
    tr = METIN['tr']
    e = html.escape
    sayfa = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{e(tr[0])} · Ressamım</title>
<link rel="icon" href="/ikon.svg">
<link rel="stylesheet" href="/stil.css">
<style>
.y404 {{ max-width: 640px; margin: 12vh auto 0; padding: 0 24px; text-align: center; }}
.y404 img {{ display: block; margin: 0 auto; width: 72px; height: 72px; }}
.y404 h1 {{ font-size: 2rem; margin: 18px 0 10px; }}
.y404 p {{ color: var(--soluk, #555); }}
.y404 form {{ display: flex; gap: 8px; margin: 26px 0 18px; }}
.y404 input {{ flex: 1; padding: 12px 16px; border-radius: 999px; border: 1px solid #ccc; font: inherit; }}
.y404 .baglar {{ display: flex; gap: 10px; justify-content: center; flex-wrap: wrap; }}
</style>
</head>
<body>
<main class="y404">
<a href="/"><img src="/simge.png" alt=""></a>
<h1 id="b">{e(tr[0])}</h1>
<p id="a">{e(tr[1])}</p>
<form id="f" action="/boyama-sayfalari/" method="get"><input id="q" name="q" type="search" placeholder="{e(tr[5])}"><button class="dugme ana" id="d" type="submit">{e(tr[2])}</button></form>
<div class="baglar"><a class="dugme ikinci" id="h" href="/">{e(tr[3])}</a><a class="dugme ikinci" id="s" href="/boyama-sayfalari/">{e(tr[4])}</a></div>
</main>
<script>
(function () {{
  var V = {json.dumps(veri, ensure_ascii=False)};
  var ilk = location.pathname.split('/')[1];
  var d = V[ilk] ? ilk : ((navigator.language || 'tr').slice(0, 2));
  if (!V[d]) d = 'en';
  var v = V[d], m = v.m;
  document.documentElement.lang = d;
  if (v.rtl) document.documentElement.dir = 'rtl';
  document.title = m[0] + ' · ' + (d === 'tr' ? 'Ressamım' : 'DrawTeach');
  document.getElementById('b').textContent = m[0];
  document.getElementById('a').textContent = m[1];
  document.getElementById('d').textContent = m[2];
  document.getElementById('q').placeholder = m[5];
  document.getElementById('f').action = v.kok;
  var h = document.getElementById('h'); h.textContent = m[3]; h.href = v.ana;
  var s = document.getElementById('s'); s.textContent = m[4]; s.href = v.kok;
}})();
</script>
</body>
</html>
"""
    (KOK / '404.html').write_text(sayfa, encoding='utf-8')
    print('404.html')


if __name__ == '__main__':
    main()
