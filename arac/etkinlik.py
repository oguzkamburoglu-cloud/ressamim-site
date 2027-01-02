#!/usr/bin/env python3
"""Yazdırılabilir çocuk etkinlikleri: /boyama-sayfalari/ altındaki bütün sayfaları üretir.

Çalıştır (depo kökünde): python3 arac/etkinlik.py
  - Her etkinlik için A4 kâğıt (SVG) üretir, node + Playwright ile PDF, PNG ve küçük JPG'ye çevirir
    (arac/etkinlik_ciz.js), her türün bütün sayfalarını tek PDF'te toplar.
  - Ana sayfa (/boyama-sayfalari/), her tür için bir sayfa ve her etkinlik için bir sayfa yazar.
  - Sonunda site haritasını yeniler.
Sayfaları elle düzenlemeyin; metinler aşağıdaki TURLER listesinde, çizimler etkinlik_cizim.py ve
etkinlik_sayfa.py içinde. Bütün çizimler özgündür.
"""
import html
import json
import re
import pathlib
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import etkinlik_sayfa as S  # noqa: E402
import etkinlik_ogretici as OG  # noqa: E402
import etkinlik_ozel as OZ  # noqa: E402
import etkinlik_parti2  # noqa: E402
import etkinlik_parti3  # noqa: E402
import etkinlik_parti4  # noqa: E402
import etkinlik_parti5  # noqa: E402
import etkinlik_parti6  # noqa: E402
import etkinlik_parti7  # noqa: E402
import etkinlik_parti8  # noqa: E402
import etkinlik_parti9  # noqa: E402
import etkinlik_parti10  # noqa: E402
import etkinlik_parti11  # noqa: E402
import etkinlik_parti12  # noqa: E402
import etkinlik_parti13  # noqa: E402
import etkinlik_parti14  # noqa: E402
import etkinlik_parti15  # noqa: E402
import etkinlik_parti16  # noqa: E402
import etkinlik_parti17  # noqa: E402
import etkinlik_parti18  # noqa: E402
import etkinlik_parti19  # noqa: E402
import etkinlik_parti20  # noqa: E402
import etkinlik_parti21  # noqa: E402
import etkinlik_parti22  # noqa: E402
import etkinlik_parti23  # noqa: E402
import etkinlik_parti24  # noqa: E402
import etkinlik_parti25  # noqa: E402
import etkinlik_parti26  # noqa: E402
import etkinlik_parti27  # noqa: E402
import etkinlik_parti28  # noqa: E402
import etkinlik_parti29  # noqa: E402
import etkinlik_parti30  # noqa: E402
import etkinlik_tiklama  # noqa: E402  (tıklama getiren aramalar: kuruyemişler ve yeni biçimler)
import etkinlik_turler_yeni as YT  # noqa: E402
import etkinlik_dil as ED  # noqa: E402
import etkinlik_grup as EG  # noqa: E402
import ortak  # noqa: E402
import tasinan as TS  # noqa: E402
import ozel_gun_veri as OV  # noqa: E402
import sinif_paketi_veri as SPV  # noqa: E402
import sanat_veri as SNV  # noqa: E402

KOK = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://ressamim.com'
KLASOR = 'boyama-sayfalari'
PAKET = 10  # türün ilk kaç sayfası tek PDF pakette toplanır (depo boyutu için hepsi değil)
APP_STORE = 'https://apps.apple.com/app/id6835733111'

# Her tür: slug, kısa ad, sayfa başlığı (h1), meta açıklama, giriş, yaş, ipucu, öğeler.
# Öğe: (slug, ad, kâğıttaki yönerge, kâğıdı üreten işlev ve argümanı, kısa açıklama)
TURLER = [
    {
        'slug': 'hayvan-boyama', 'ad': 'Hayvan boyama', 'tekil': 'boyama sayfası',
        'h1': 'Hayvan boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Kedi, köpek, fil, tavşan, baykuş, kaplumbağa ve arı: çocuklar için kalın çizgili, ücretsiz '
                    'hayvan boyama sayfaları. A4 PDF ya da PNG olarak indir, yazdır, boya.',
        'giris': 'Kalın ve sade çizgiler, küçük eller için büyük alanlar. Her sayfa tek A4; siyah beyaz yazıcıda da '
                 'temiz çıkar.',
        'yas': '3–8 yaş', 'ipucu': 'Önce hayvanın adını birlikte söyleyin, sonra "Bu kedi ne renk olsun?" diye sorun. '
                                   'Gerçek renkleri kullanmak zorunda değil; mor bir fil de olur.',
        'ogeler': [
            ('kedi', 'Kedi', 'Kediyi boya. Bıyıklarını unutma!', ('boyama', 'kedi'), 'Oturan, bıyıklı, sevimli bir kedi.'),
            ('kopek', 'Köpek', 'Köpeği boya. Tasması ne renk olsun?', ('boyama', 'kopek'), 'Sarkık kulaklı, tasmalı bir köpek.'),
            ('fil', 'Fil', 'Fili boya. Fil gri mi, mor mu olsun?', ('boyama', 'fil'), 'Uzun hortumlu, büyük kulaklı bir fil.'),
            ('tavsan', 'Tavşan', 'Tavşanı boya. Kulakları çok uzun!', ('boyama', 'tavsan'), 'Uzun kulaklı, yuvarlak karınlı bir tavşan.'),
            ('baykus', 'Baykuş', 'Baykuşu boya. Gözleri kocaman!', ('boyama', 'baykus'), 'Kocaman gözlü, tüylü bir baykuş.'),
            ('kaplumbaga', 'Kaplumbağa', 'Kaplumbağayı boya. Kabuğuna desen yap.', ('boyama', 'kaplumbaga'), 'Desenli kabuğuyla yavaş bir kaplumbağa.'),
            ('ari', 'Arı', 'Arıyı boya. Çizgileri sarı ve siyah.', ('boyama', 'ari'), 'Çizgili gövdeli, kanatlı küçük bir arı.'),
        ],
    },
    {
        'slug': 'kis-boyama', 'ad': 'Kış ve yılbaşı boyama', 'tekil': 'boyama sayfası',
        'h1': 'Kış ve yılbaşı boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Kardan adam, yılbaşı ağacı, eldiven, kar tanesi ve penguen: çocuklar için ücretsiz kış ve yılbaşı '
                    'boyama sayfaları. A4 PDF ya da PNG indir.',
        'giris': 'Kar yağmadan da kış geldi! Kardan adamdan yılbaşı ağacına beş kış sayfası. Hepsi tek A4.',
        'yas': '3–8 yaş', 'ipucu': 'Beyaz kâğıtta kar zor görünür: kar tanesini ve kardan adamı açık mavi ya da gri ile '
                                   'boyamayı önerebilirsiniz.',
        'ogeler': [
            ('kardan-adam', 'Kardan adam', 'Kardan adamı boya. Atkısı ne renk?', ('boyama', 'kardan-adam'), 'Şapkalı, atkılı, havuç burunlu bir kardan adam.'),
            ('yilbasi-agaci', 'Yılbaşı ağacı', 'Ağacı boya. Süslere renk ver.', ('boyama', 'yilbasi-agaci'), 'Süslü, yıldızlı bir yılbaşı ağacı ve hediye kutusu.'),
            ('eldiven', 'Eldiven', 'Eldiveni boya. Bir desen yap.', ('boyama', 'eldiven'), 'Kar desenli, sıcacık bir eldiven.'),
            ('kar-tanesi', 'Kar tanesi', 'Kar tanesini boya.', ('boyama', 'kar-tanesi'), 'Altı kollu, büyük bir kar tanesi.'),
            ('penguen', 'Penguen', 'Pengueni boya. Beresi var!', ('boyama', 'penguen'), 'Bereli, kanatlarını açmış bir penguen.'),
        ],
    },
    {
        'slug': 'tasit-boyama', 'ad': 'Taşıt boyama', 'tekil': 'boyama sayfası',
        'h1': 'Taşıt boyama sayfaları: araba, tren, uçak ve daha fazlası',
        'aciklama': 'Araba, otobüs, tren, uçak, yelkenli ve roket: çocuklar için ücretsiz taşıt boyama sayfaları. '
                    'A4 PDF ya da PNG olarak indir ve çıktı al.',
        'giris': 'Karada, denizde, havada ve uzayda: altı taşıt. Tekerlekler, camlar ve pencereler boyamak için büyük.',
        'yas': '3–8 yaş', 'ipucu': 'Boyarken "Bu araba nereye gidiyor?" diye sorun. Kâğıdın boş yerine yol, deniz ya da '
                                   'bulut çizmek hikâyeyi büyütür.',
        'ogeler': [
            ('araba', 'Araba', 'Arabayı boya. Hangi renk araba?', ('boyama', 'araba'), 'İki kapılı, yuvarlak tekerli bir araba.'),
            ('otobus', 'Otobüs', 'Otobüsü boya. Camlara yüz çiz.', ('boyama', 'otobus'), 'Büyük camlı bir şehir otobüsü.'),
            ('tren', 'Tren', 'Treni boya. Dumanı da boya.', ('boyama', 'tren'), 'Bacasından duman çıkan bir buharlı tren.'),
            ('ucak', 'Uçak', 'Uçağı boya. Nereye uçuyor?', ('boyama', 'ucak'), 'Yuvarlak pencereli bir yolcu uçağı.'),
            ('yelkenli', 'Yelkenli', 'Yelkenliyi boya. Denizi mavi yap.', ('boyama', 'tekne'), 'İki yelkenli, bayraklı bir tekne.'),
            ('roket', 'Roket', 'Roketi boya. Ateşi turuncu!', ('boyama', 'roket'), 'Uzaya giden, pencereli bir roket.'),
        ],
    },
    {
        'slug': 'meyve-sebze-boyama', 'ad': 'Meyve ve sebze boyama', 'tekil': 'boyama sayfası',
        'h1': 'Meyve ve sebze boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Elma, armut, çilek, karpuz, kiraz ve havuç: okul öncesi için ücretsiz meyve ve sebze boyama '
                    'sayfaları. A4 PDF ya da PNG indir.',
        'giris': 'Renkleri öğrenmenin en tatlı yolu. Altı meyve ve sebze, her biri büyük ve sade.',
        'yas': '3–7 yaş', 'ipucu': 'Mutfaktan gerçek bir elma ya da havuç getirin; çocuk önce bakıp sonra boyasın. '
                                   'Rengi bulmak kolaylaşır.',
        'ogeler': [
            ('elma', 'Elma', 'Elmayı boya. Kırmızı mı, yeşil mi?', ('boyama', 'elma'), 'Yapraklı, saplı büyük bir elma.'),
            ('armut', 'Armut', 'Armudu boya.', ('boyama', 'armut'), 'Yapraklı bir armut.'),
            ('cilek', 'Çilek', 'Çileği boya. Çekirdekleri de var!', ('boyama', 'cilek'), 'Çekirdekli, yeşil taçlı bir çilek.'),
            ('karpuz', 'Karpuz', 'Karpuzu boya. İçi kırmızı, kabuğu yeşil.', ('boyama', 'karpuz'), 'Çekirdekli bir karpuz dilimi.'),
            ('kiraz', 'Kiraz', 'Kirazları boya.', ('boyama', 'kiraz'), 'Tek saptan sarkan iki kiraz.'),
            ('havuc', 'Havuç', 'Havucu boya. Yaprakları yeşil.', ('boyama', 'havuc'), 'Yapraklı, uzun bir havuç.'),
        ],
    },
    {
        'slug': 'dinozor-boyama', 'ad': 'Dinozor boyama', 'tekil': 'boyama sayfası',
        'h1': 'Dinozor boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Uzun boyunlu, boynuzlu, sırtı dikenli dinozorlar ve yumurtadan çıkan yavru: çocuklar için ücretsiz '
                    'dinozor boyama sayfaları. A4 PDF ya da PNG indir.',
        'giris': 'Beş sevimli dinozor. Korkutucu değil, gülümseyen dinozorlar; küçükler de rahatça boyar.',
        'yas': '3–9 yaş', 'ipucu': 'Dinozorların gerçek rengini kimse bilmiyor! Bu, çocuğun istediği renkleri seçmesi '
                                   'için harika bir fırsat.',
        'ogeler': [
            ('uzun-boyunlu-dinozor', 'Uzun boyunlu dinozor', 'Uzun boyunlu dinozoru boya.', ('boyama', 'uzun-boyunlu-dinozor'), 'Boynu ağaç kadar uzun, benekli bir dinozor.'),
            ('buyuk-dinozor', 'Büyük dinozor', 'Büyük dinozoru boya. Dişleri var!', ('boyama', 'buyuk-dinozor'), 'Kocaman başlı, kısa kollu bir dinozor.'),
            ('boynuzlu-dinozor', 'Boynuzlu dinozor', 'Boynuzlu dinozoru boya.', ('boyama', 'boynuzlu-dinozor'), 'Üç boynuzlu, yakalı bir dinozor.'),
            ('sirti-dikenli-dinozor', 'Sırtı dikenli dinozor', 'Dinozoru boya. Sırtındaki üçgenler ne renk?', ('boyama', 'sirti-dikenli-dinozor'), 'Sırtında büyük plakalar olan bir dinozor.'),
            ('dinozor-yumurtasi', 'Dinozor yumurtası', 'Yavru dinozoru ve yumurtayı boya.', ('boyama', 'dinozor-yumurtasi'), 'Yumurtadan yeni çıkan bir yavru dinozor.'),
        ],
    },
    {
        'slug': 'cicek-boyama', 'ad': 'Çiçek boyama', 'tekil': 'boyama sayfası',
        'h1': 'Çiçek boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Lale, papatya, ayçiçeği, saksıda çiçek, çiçek bahçesi ve kelebek: çocuklar için ücretsiz çiçek '
                    'boyama sayfaları. A4 PDF ya da PNG indir.',
        'giris': 'Bahar beklemeden çiçek açtıralım. Altı sayfa: tek çiçekten bütün bir bahçeye.',
        'yas': '3–9 yaş', 'ipucu': 'Bir çiçeğin yapraklarını farklı renklere boyamak, renkleri tanımanın kolay bir yolu.',
        'ogeler': [
            ('lale', 'Lale', 'Laleyi boya.', ('boyama', 'lale'), 'Yapraklı, uzun saplı bir lale.'),
            ('papatya', 'Papatya', 'Papatyayı boya. Ortası sarı.', ('boyama', 'papatya'), 'On iki yapraklı bir papatya.'),
            ('aycicegi', 'Ayçiçeği', 'Ayçiçeğini boya.', ('boyama', 'aycicegi'), 'Büyük yapraklı, çekirdekli bir ayçiçeği.'),
            ('saksida-cicek', 'Saksıda çiçek', 'Saksıyı ve çiçekleri boya.', ('boyama', 'saksida-cicek'), 'Saksıda üç farklı çiçek.'),
            ('cicek-bahcesi', 'Çiçek bahçesi', 'Bahçeyi boya. Güneşi unutma!', ('boyama', 'cicek-bahcesi'), 'Güneşli bir bahçede üç çiçek ve çimen.'),
            ('kelebek', 'Kelebek', 'Kelebeği boya. İki kanat aynı olsun.', ('boyama', 'kelebek'), 'Benekli kanatlı bir kelebek.'),
        ],
    },
    {
        'slug': 'mandala-boyama', 'ad': 'Mandala boyama', 'tekil': 'mandala',
        'h1': 'Çocuklar için mandala boyama sayfaları: kolaydan zora',
        'aciklama': 'Çocuklar için ücretsiz mandala boyama sayfaları: çiçek, güneş, kalp, yıldız ve kar tanesi mandala. '
                    'Kolaydan zora beş sayfa, A4 PDF ya da PNG.',
        'giris': 'Mandala, ortadan dışa doğru tekrar eden desenlerdir. Sakinleştirir ve dikkati toplar. İlk sayfa en '
                 'kolay, son sayfa en ayrıntılı.',
        'yas': '5–12 yaş', 'ipucu': 'Her halkayı tek renge boyamak küçükler için kolaydır. Büyükler aynı şekilleri aynı '
                                    'renkle boyayarak desen kurabilir.',
        'ogeler': [
            ('cicek-mandala', 'Çiçek mandala', 'Her halkaya bir renk seç.', ('mandala', 'cicek-mandala'), 'En kolay mandala: büyük yapraklar, az parça.'),
            ('gunes-mandala', 'Güneş mandala', 'Güneşi boya. Işınları sıcak renkler olsun.', ('mandala', 'gunes-mandala'), 'On iki ışınlı bir güneş.'),
            ('kalp-mandala', 'Kalp mandala', 'Kalpleri ve yaprakları boya.', ('mandala', 'kalp-mandala'), 'Sekiz kalpli, yapraklı bir mandala.'),
            ('yildiz-mandala', 'Yıldız mandala', 'Yıldızı ve damlaları boya.', ('mandala', 'yildiz-mandala'), 'Ortasında yıldız olan, damlalı bir mandala.'),
            ('kar-tanesi-mandala', 'Kar tanesi mandala', 'Desenleri boya. Acele etme.', ('mandala', 'kar-tanesi-mandala'), 'En ayrıntılı mandala: büyük çocuklar için.'),
        ],
    },
    {
        'slug': 'noktalari-birlestir', 'ad': 'Noktaları birleştir', 'tekil': 'etkinliği',
        'h1': 'Noktaları birleştir: çocuklar için ücretsiz çıktı al',
        'aciklama': 'Noktaları sırayla birleştir, resmi bul, sonra boya! 1’den 10’a ve 1’den 20’ye sayı çalışması: '
                    'yıldız, ev, roket, balık ve kedi. Ücretsiz A4 PDF.',
        'giris': 'Hem sayma hem çizgi çalışması. Kolaydan zora sıralı: yıldız 10 nokta, kedi 20 nokta. Resim çıkınca '
                 'boyamayı unutmayın.',
        'yas': '4–7 yaş', 'ipucu': 'Kırmızı 1 numaradan başlayın. Sayıları birlikte yüksek sesle okumak hem sayıyı hem '
                                   'sırayı pekiştirir. Son noktayı ilk noktaya bağlamayı hatırlatın.',
        'ogeler': [
            ('yildiz', 'Yıldız', '1’den 10’a kadar noktaları birleştir.', ('noktalar', 'yildiz'), '10 nokta: ilk deneme için.'),
            ('ev', 'Ev', '1’den 15’e kadar noktaları birleştir.', ('noktalar', 'ev'), '15 nokta: bacalı bir ev.'),
            ('roket', 'Roket', '1’den 16’ya kadar noktaları birleştir.', ('noktalar', 'roket'), '16 nokta: uzaya giden roket.'),
            ('balik', 'Balık', '1’den 20’ye kadar noktaları birleştir.', ('noktalar', 'balik'), '20 nokta: kuyruklu bir balık.'),
            ('kedi', 'Kedi', '1’den 20’ye kadar noktaları birleştir.', ('noktalar', 'kedi'), '20 nokta: kulaklı, oturan bir kedi.'),
        ],
    },
    {
        'slug': 'sayilarla-boyama', 'ad': 'Sayılarla boyama', 'tekil': 'etkinliği',
        'h1': 'Sayılarla boyama: çocuklar için ücretsiz çıktı al',
        'aciklama': 'Sayılarla boyama sayfaları: her sayıyı kendi rengine boya, resim ortaya çıksın. Balonlar, ev, '
                    'gökkuşağı, balık ve kelebek. Ücretsiz A4 PDF ya da PNG.',
        'giris': 'Her alanda bir sayı var; alttaki kutu hangi sayının hangi renk olduğunu söylüyor. Sayıları ve renkleri '
                 'aynı anda öğretir.',
        'yas': '4–7 yaş', 'ipucu': 'Renk kutusu renkli yazdırılırsa çocuk rengi eşleştirir; siyah beyaz yazdırdıysanız '
                                   'renk adını birlikte okuyun.',
        'ogeler': [
            ('balonlar', 'Balonlar', 'Her sayıyı kendi rengine boya.', ('sayili', 'balonlar'), '4 renk: en kolay sayfa.'),
            ('ev', 'Ev', 'Her sayıyı kendi rengine boya.', ('sayili', 'ev'), '6 renk: ev, ağaç ve güneş.'),
            ('gokkusagi', 'Gökkuşağı', 'Her sayıyı kendi rengine boya.', ('sayili', 'gokkusagi'), '6 renk: gökkuşağının sırası.'),
            ('balik', 'Balık', 'Her sayıyı kendi rengine boya.', ('sayili', 'balik'), '5 renk: denizde bir balık.'),
            ('kelebek', 'Kelebek ve çiçek', 'Her sayıyı kendi rengine boya.', ('sayili', 'kelebek'), '6 renk: kelebek ve çiçek.'),
        ],
    },
    {
        'slug': 'labirent', 'ad': 'Labirent', 'tekil': 'etkinliği',
        'h1': 'Çocuklar için labirent: ücretsiz çıktı al, kolaydan zora',
        'aciklama': 'Çocuklar için ücretsiz yazdırılabilir labirentler: kolaydan zora beş sayfa. Kediyi balığa, köpeği '
                    'kemiğe, arabayı eve götür. A4 PDF ya da PNG.',
        'giris': 'Yukarıdaki oktan gir, aşağıdaki çıkışı bul. İlk labirent okul öncesi için, sonuncusu büyük çocuklar '
                 'için.',
        'yas': '4–10 yaş', 'ipucu': 'Önce parmakla yolu bulsun, sonra kalemle çizsin. Çıkmaz yola girmek de oyunun parçası.',
        'ogeler': [
            ('kedi-baliga', 'Kedi balığa', 'Kediyi balığa götür.', ('labirent', 'kedi-baliga'), 'En kolay: 6×7 kare.'),
            ('kopek-kemige', 'Köpek kemiğe', 'Köpeği kemiğe götür.', ('labirent', 'kopek-kemige'), 'Kolay: 8×9 kare.'),
            ('araba-eve', 'Araba eve', 'Arabayı eve götür.', ('labirent', 'araba-eve'), 'Orta: 10×11 kare.'),
            ('roket-yildiza', 'Roket yıldıza', 'Roketi yıldıza götür.', ('labirent', 'roket-yildiza'), 'Zor: 13×14 kare.'),
            ('ari-cicege', 'Arı çiçeğe', 'Arıyı çiçeğe götür.', ('labirent', 'ari-cicege'), 'En zor: 16×17 kare.'),
        ],
    },
    {
        'slug': 'simetri-tamamlama', 'ad': 'Simetri tamamlama', 'tekil': 'etkinliği',
        'h1': 'Simetri tamamlama: resmin diğer yarısını çiz',
        'aciklama': 'Simetri çalışma sayfaları: resmin yarısı çizili, diğer yarısını kareleri sayarak sen tamamla. '
                    'Kelebek, ev, robot, roket ve baykuş. Ücretsiz A4 PDF.',
        'giris': 'Kırmızı kesik çizgi bir ayna gibi. Sol taraf hazır; sağ tarafı kareleri sayarak aynısını çiz.',
        'yas': '6–10 yaş', 'ipucu': 'Kareleri saymak işi kolaylaştırır: "Kanat çizgiden 5 kare uzakta" gibi. Önce '
                                    'kurşun kalemle çizip sonra boyamak en iyisi.',
        'ogeler': [
            ('kelebek', 'Kelebek', 'Kelebeğin öbür kanadını çiz.', ('simetri', 'kelebek'), 'Kanatlar ve benekler.'),
            ('ev', 'Ev', 'Evin öbür yarısını çiz.', ('simetri', 'ev-sim'), 'Çatı, pencere ve kapı.'),
            ('robot', 'Robot', 'Robotun öbür yarısını çiz.', ('simetri', 'robot'), 'Kare çizgilerle kolay simetri.'),
            ('roket', 'Roket', 'Roketin öbür yarısını çiz.', ('simetri', 'roket'), 'Kanat ve pencere.'),
            ('baykus', 'Baykuş', 'Baykuşun öbür yarısını çiz.', ('simetri', 'baykus'), 'Göz, kanat ve kulak tüyleri.'),
        ],
    },
    {
        'slug': 'adim-adim-cizim', 'ad': 'Adım adım çizim', 'tekil': 'çizimi',
        'h1': 'Adım adım çizim: çocuklar için kolay çizim sayfaları',
        'aciklama': 'Kedi, köpek, kardan adam, balık ve araba nasıl çizilir? Çocuklar için adım adım kolay çizim '
                    'sayfaları: her adımda yeni çizgi siyah. Ücretsiz A4 PDF.',
        'giris': 'Her kutuda bir adım var. Yeni çizgi siyah, önceki çizgiler gri. Kutuları sırayla izle, sonra alttaki '
                 'büyük alana kendin çiz.',
        'yas': '5–10 yaş', 'ipucu': 'Önce büyük şekiller, sonra ayrıntılar: bu, Ressamım uygulamasındaki derslerin de '
                                    'yöntemidir. Silgi serbest!',
        'ogeler': [
            ('kedi', 'Kedi', 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', 'kedi'), '6 adımda kedi.'),
            ('kopek', 'Köpek', 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', 'kopek'), '6 adımda köpek.'),
            ('kardan-adam', 'Kardan adam', 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', 'kardan-adam'), '6 adımda kardan adam.'),
            ('balik', 'Balık', 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', 'balik'), '6 adımda balık.'),
            ('araba', 'Araba', 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', 'araba'), '5 adımda araba.'),
        ],
    },
]

YT.uygula(TURLER, ED, EG)  # 15 Aralık: uzay, masal, yiyecek ve tatlı, müzik aletleri

PARTILER = [etkinlik_parti2, etkinlik_parti3, etkinlik_parti4, etkinlik_parti5, etkinlik_parti6, etkinlik_parti7, etkinlik_parti8, etkinlik_parti9, etkinlik_parti10, etkinlik_parti11, etkinlik_parti12, etkinlik_parti13, etkinlik_parti14, etkinlik_parti15, etkinlik_parti16, etkinlik_parti17, etkinlik_parti18, etkinlik_parti19, etkinlik_parti20, etkinlik_parti21, etkinlik_parti22, etkinlik_parti23, etkinlik_parti24, etkinlik_parti25, etkinlik_parti26, etkinlik_parti27, etkinlik_parti28, etkinlik_parti29, etkinlik_parti30, etkinlik_tiklama]
for _parti in PARTILER:
    for _tur in TURLER:
        _tur['ogeler'] = _tur['ogeler'] + _parti.PARTI.get(_tur['slug'], [])
YT.bulmaca_ekle(TURLER)


def oge_basligi(tur, oge) -> str:
    """Kâğıttaki ve sayfadaki ana başlık."""
    ad = oge[1]
    s = tur['slug']
    if s == 'mandala-boyama':
        return ad
    if s.endswith('boyama') and s != 'sayilarla-boyama':
        return ad
    return {'noktalari-birlestir': f'Noktaları birleştir: {ad.lower()}',
            'sayilarla-boyama': f'Sayılarla boyama: {ad.lower()}',
            'labirent': f'Labirent: {ad.lower()}',
            'simetri-tamamlama': f'Simetri: {ad.lower()}',
            'adim-adim-cizim': f'{ad} nasıl çizilir?'}[s]


def sayfa_h1(tur, oge) -> str:
    ad = oge[1]
    s = tur['slug']
    if s == 'mandala-boyama':
        return f'{ad} boyama sayfası'
    if s.endswith('boyama') and s != 'sayilarla-boyama':
        return f'{ad} boyama sayfası'
    return {'noktalari-birlestir': f'Noktaları birleştir: {ad.lower()} ({oge[2].split(" kadar")[0].replace(" ’", "’")})',
            'sayilarla-boyama': f'Sayılarla boyama: {ad.lower()}',
            'labirent': f'Labirent: {ad.lower()} ({oge[4].split(":")[0].lower()})',
            'simetri-tamamlama': f'Simetri tamamlama: {ad.lower()}',
            'adim-adim-cizim': f'{ad} nasıl çizilir? Adım adım kolay çizim'}[s]


def dosya_adi(tur, oge) -> str:
    s = tur['slug']
    if s.endswith('boyama') and s != 'sayilarla-boyama':
        return f'{oge[0]}-boyama-sayfasi'
    return f'{oge[0]}-{s}'


UYARILAR = {}


def kagit_uret(tur, oge) -> str:
    islev, arg = oge[3]
    S.UYARILAR.clear()
    icerik = getattr(S, islev)(arg)
    if S.UYARILAR:
        UYARILAR[f'{tur["slug"]}/{oge[0]}'] = list(S.UYARILAR)
    return S.kagit(S.isaret(islev), icerik)


# ---------------- HTML ----------------

STIL = """
.ara { position: relative; max-width: 560px; margin: 22px auto 0; }
.etk-bas:not(.merkez) .ara { margin-inline: 0; }
.ara svg { position: absolute; inset-inline-start: 18px; top: 50%; width: 22px; height: 22px; margin-top: -11px; color: var(--soluk); pointer-events: none; }
.ara input { width: 100%; box-sizing: border-box; font: 600 1.05rem var(--govde); color: var(--metin); background: #fff; border: 2px solid var(--cizgi); border-radius: 999px; padding: 15px 22px; padding-inline-start: 52px; box-shadow: var(--golge-1); outline: none; transition: border-color .15s, box-shadow .15s; -webkit-appearance: none; appearance: none; }
.ara input:focus { border-color: var(--sulu); box-shadow: 0 0 0 4px rgba(110, 155, 197, .2); }
.gizli { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.ara-sonuc { margin: -8px 0 48px; padding-bottom: 36px; border-bottom: 1px solid var(--cizgi); }
.ara-sonuc .ara-sayi { font-weight: 800; color: var(--grafit-2); margin: 0 0 16px; }
.ara-sonuc .sayfa-izgara h3 { font-size: 1.05rem; }
.ara-sonuc .daha { display: block; margin: 26px auto 0; }

/* Ücretsiz etkinlik sayfaları (arac/etkinlik.py üretir). Renkler, yazı tipleri, üst çubuk ve alt bilgi /stil.css'ten gelir. */
.etk { padding: 22px 0 40px; }
.etk section { padding: 0; }
.etk h1 { font-size: clamp(1.9rem, 4.2vw, 2.9rem); margin: 6px 0 12px; }
.etk h2 { font-size: clamp(1.35rem, 2.6vw, 1.75rem); }
.etk .giris-metni { font-size: 1.1rem; }
.ara-baslik { margin: 56px 0 18px; }
.yol { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 8px; font-size: .9rem; font-weight: 600; color: var(--soluk); margin-bottom: 14px; }
.yol a { color: var(--soluk); text-decoration: none; }
.yol a:hover { color: var(--sulu-koyu); text-decoration: underline; }
.yol [aria-current] { color: var(--grafit-2); }
:lang(ar) .yol > span[aria-hidden], :lang(ur) .yol > span[aria-hidden] { display: inline-block; transform: scaleX(-1); }

/* başlık bölümü */
.etk-bas { max-width: 760px; margin-bottom: 30px; }
.etk-bas.merkez { max-width: 820px; margin: 18px auto 40px; text-align: center; }
.etk-bas.merkez .giris-metni { margin-inline: auto; }
.olcu { list-style: none; padding: 0; margin: 18px 0 20px; display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; }
.olcu li { background: var(--kart); border: 1px solid var(--cizgi); border-radius: 999px; padding: 6px 14px; font-weight: 700; font-size: .93rem; color: var(--soluk); box-shadow: var(--golge-1); }
.olcu b { color: var(--grafit); }
.atla { display: flex; flex-wrap: wrap; gap: 6px 18px; justify-content: center; font-weight: 800; }
.atla a { text-decoration: none; }
.atla a:hover { text-decoration: underline; }
.kucuk-not { color: var(--soluk); font-size: .92rem; margin: 6px 0 0; }
.indirme { display: flex; flex-wrap: wrap; gap: 10px; margin: 18px 0 4px; }
.indirme .dugme { padding: 13px 20px; font-size: .97rem; }

/* tür çipleri: türler arasında hızlı geçiş */
.tur-cipler { display: flex; gap: 8px; overflow-x: auto; scrollbar-width: thin; padding: 2px 2px 12px; margin: 0 0 22px; -webkit-mask-image: linear-gradient(90deg, #000 92%, transparent); mask-image: linear-gradient(90deg, #000 92%, transparent); }
:lang(ar) .tur-cipler, :lang(ur) .tur-cipler { -webkit-mask-image: linear-gradient(270deg, #000 92%, transparent); mask-image: linear-gradient(270deg, #000 92%, transparent); }
.tur-cipler a { flex: none; white-space: nowrap; text-decoration: none; color: var(--grafit-2); background: var(--kart); border: 1px solid var(--cizgi); border-radius: 999px; padding: 7px 14px; font-weight: 700; font-size: .92rem; transition: border-color .15s; }
.tur-cipler a:hover { border-color: var(--sulu); }
.tur-cipler a[aria-current] { background: var(--grafit); border-color: var(--grafit); color: #fff; }

/* merkez: tür kartları */
.tur-grup { margin-top: 48px; }
.tur-grup > p { color: var(--soluk); margin-top: -4px; }
.tur-izgara { list-style: none; margin: 18px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 18px; }
.tur-kart { position: relative; display: flex; flex-direction: column; height: 100%; text-decoration: none; color: var(--grafit); background: var(--kart); border: 1px solid var(--cizgi); border-radius: var(--yaricap); overflow: hidden; box-shadow: var(--golge-1); transition: transform .18s, box-shadow .18s; }
.tur-kart:hover { transform: translateY(-3px); box-shadow: var(--golge-2); }
.tur-kart .resim { display: flex; justify-content: center; align-items: center; background: var(--z, var(--kagit-2)); padding: 16px; height: 220px; overflow: hidden; }
.tur-kart img { height: 100%; width: auto; border-radius: 8px; box-shadow: 0 8px 22px -8px rgba(60, 45, 20, .35); transition: transform .3s; }
.tur-kart:hover img { transform: translateY(-4px); }
.tur-kart .yazi { display: grid; gap: 2px; padding: 14px 52px 16px 18px; }
:lang(ar) .tur-kart .yazi, :lang(ur) .tur-kart .yazi { padding: 14px 18px 16px 52px; }
.tur-kart b { font: 800 1.12rem/1.25 var(--baslik); }
.tur-kart small { color: var(--soluk); font-weight: 600; font-size: .9rem; }
.tur-kart > svg { position: absolute; inset-inline-end: 16px; bottom: 22px; width: 22px; height: 22px; color: var(--soluk); transition: transform .18s, color .18s; }
.tur-kart:hover > svg { color: var(--grafit); transform: translateX(3px); }
:lang(ar) .tur-kart > svg, :lang(ur) .tur-kart > svg { transform: scaleX(-1); }
.yas-kart { list-style: none; padding: 0; margin: 16px 0 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.yas-kart li { background: var(--kart); border: 1px solid var(--cizgi); border-top: 4px solid var(--r); border-radius: 18px; padding: 18px 20px; color: var(--soluk); margin: 0; }
.yas-kart b { display: block; color: var(--grafit); font: 800 1.1rem/1.3 var(--baslik); margin-bottom: 4px; }
.sablon-izgara { margin-top: 28px; }

/* büyük görselli kartlar: etkinlik ana sayfasında türler, tür sayfasında gruplar (aynı biçim) */
.buyuk-kart.rehber-kart .resim { padding: 0; height: auto; aspect-ratio: 16 / 9; }
.buyuk-kart.rehber-kart .resim img { display: block; width: 100%; height: 100%; object-fit: cover; }
.buyuk-izgara { list-style: none; margin: 20px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 24px; }
.buyuk-kart { position: relative; margin: 0; display: flex; flex-direction: column; background: var(--kart); border: 1px solid var(--cizgi); border-radius: 26px; overflow: hidden; box-shadow: var(--golge-1); transition: transform .18s, box-shadow .18s; }
.buyuk-kart:hover { transform: translateY(-4px); box-shadow: var(--golge-2); }
.buyuk-kart .kapla { position: absolute; inset: 0; z-index: 1; border-radius: inherit; }
.buyuk-kart .resim { display: flex; justify-content: center; align-items: flex-end; height: 290px; padding: 26px 20px 0; background: var(--z, var(--kagit-2)); overflow: hidden; }
.yelpaze { position: relative; display: block; width: 100%; height: 100%; }
.yelpaze img { position: absolute; bottom: -14px; left: 50%; height: 250px; width: auto; border-radius: 10px; background: #fff; box-shadow: 0 10px 26px -10px rgba(60, 45, 20, .45); transition: transform .3s; }
.yelpaze img:nth-child(1) { transform: translateX(-50%); z-index: 3; }
.yelpaze img:nth-child(2) { transform: translateX(-102%) rotate(-9deg); transform-origin: bottom center; height: 220px; z-index: 2; }
.yelpaze img:nth-child(3) { transform: translateX(2%) rotate(9deg); transform-origin: bottom center; height: 220px; z-index: 1; }
.buyuk-kart:hover .yelpaze img:nth-child(1) { transform: translateX(-50%) translateY(-6px); }
.buyuk-kart .yazi { display: grid; gap: 6px; padding: 20px 24px 22px; }
.buyuk-kart b { font: 800 clamp(1.3rem, 2.4vw, 1.6rem)/1.2 var(--baslik); color: var(--grafit); }
.buyuk-kart small { color: var(--soluk); font-weight: 700; font-size: .95rem; }
.buyuk-kart .acik { color: var(--grafit-2); font-size: 1rem; line-height: 1.5; }
.buyuk-kart .cipler { position: relative; z-index: 2; display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }
.buyuk-kart .cipler a { background: var(--kagit-2); border: 1px solid var(--cizgi); border-radius: 999px; padding: 6px 12px; font-weight: 700; font-size: .88rem; color: var(--grafit); text-decoration: none; }
.buyuk-kart .cipler a:hover { background: var(--grafit); color: #fff; }
.buyuk-kart .ac-dugme { justify-self: start; display: inline-flex; align-items: center; gap: 8px; margin-top: 8px; background: var(--grafit); color: #fff; border-radius: 999px; padding: 10px 18px; font: 800 .98rem/1 var(--baslik); }
.buyuk-kart .ac-dugme svg { width: 18px; height: 18px; }
:lang(ar) .buyuk-kart .ac-dugme svg, :lang(ur) .buyuk-kart .ac-dugme svg { transform: scaleX(-1); }
.grup-izgara { margin-bottom: 20px; }
.grup-izgara .buyuk-kart .resim { height: 240px; }
.grup-izgara .yelpaze img { height: 210px; }
.grup-izgara .yelpaze img:nth-child(n+2) { height: 185px; }
.grup-bolum { margin-top: 56px; scroll-margin-top: 120px; }
.grup-bolum h2 { display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 12px; margin-bottom: 18px; padding-bottom: 12px; border-bottom: 2px solid var(--cizgi); }
.grup-bolum h2 small { font: 700 1rem/1 var(--govde); color: var(--soluk); }

/* tür ve öğe sayfaları: sayfa kartları */
.sayfa-izgara { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 28px 22px; }
.sayfa-izgara li { position: relative; margin: 0; }
.sayfa-izgara .kart { display: block; text-decoration: none; color: inherit; }
.sayfa-izgara .resim { position: relative; display: block; background: #fff; border: 1px solid var(--cizgi); border-radius: 14px; overflow: hidden; box-shadow: var(--golge-1); transition: transform .18s, box-shadow .18s; }
.sayfa-izgara .kart:hover .resim { transform: translateY(-3px); box-shadow: var(--golge-2); }
.sayfa-izgara img { width: 100%; height: auto; }
.sayfa-izgara .no { position: absolute; top: 8px; inset-inline-start: 8px; min-width: 26px; height: 26px; padding: 0 7px; border-radius: 999px; background: rgba(47, 48, 54, .78); color: #fff; font: 800 .78rem/26px var(--govde); text-align: center; }
.sayfa-izgara h3 { font-size: 1.15rem; margin: 12px 0 2px; }
.sayfa-izgara p { margin: 0; font-size: .88rem; line-height: 1.45; color: var(--soluk); }
.sayfa-izgara .pdf { display: inline-block; margin-top: 8px; background: var(--kart); color: var(--grafit); border: 1px solid var(--cizgi); border-radius: 999px; font: 800 .75rem/1 var(--govde); padding: 7px 12px; text-decoration: none; }
.sayfa-izgara .pdf:hover { background: var(--grafit); color: #fff; }
.hepsi { text-align: center; margin: 26px 0 0; }

/* öğe sayfası */
.oge-ust { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); gap: 44px; align-items: start; }
.kagit { width: 100%; height: auto; background: #fff; border: 1px solid var(--cizgi); border-radius: 14px; box-shadow: var(--golge-2); display: block; }
.kagit-kutu { position: sticky; top: 92px; }
.oge-giris { color: var(--soluk); font-size: 1.08rem; }
.oge-ozel { font-size: 1rem; line-height: 1.6; margin: 10px 0 14px; }
.yonerge { background: var(--kart); border: 1px solid var(--cizgi); border-radius: 14px; padding: 12px 16px; }
.veli { margin-top: 28px; padding-top: 22px; border-top: 1px solid var(--cizgi); }
.veli h2 { font-size: 1.2rem; margin-bottom: 8px; }
.veli p { color: var(--soluk); }

/* uygulamaya yönlendirme */
.uyg-bant, .uyg-mini { display: flex; gap: 20px; align-items: center; background: var(--grafit); color: #D9D6CF; border-radius: 26px; box-shadow: var(--golge-2); position: relative; overflow: hidden; }
.uyg-bant { margin: 56px 0 0; padding: clamp(24px, 4vw, 40px); }
.uyg-bant::after { content: ""; position: absolute; width: 320px; height: 320px; border-radius: 50%; background: radial-gradient(circle, rgba(233, 180, 76, .3), transparent 70%); inset-inline-end: -110px; top: -140px; pointer-events: none; }
.uyg-bant img, .uyg-mini img { flex: none; border-radius: 22%; box-shadow: 0 8px 24px rgba(0, 0, 0, .35); }
.uyg-bant img { width: 96px; height: 96px; }
.uyg-bant p, .uyg-mini p { margin: 0 0 14px; }
.uyg-bant p { font-size: 1.08rem; max-width: 40em; }
.uyg-bant b, .uyg-mini b { color: #fff; font-family: var(--baslik); }
.uyg-bant b { display: block; font-size: 1.45rem; margin-bottom: 4px; }
.uyg-bant .eylem, .uyg-mini .eylem { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; position: relative; z-index: 1; }
.uyg-bant .app-store, .uyg-mini .app-store { box-shadow: inset 0 0 0 1px rgba(255, 255, 255, .25); }
.uyg-bant .google-play, .uyg-mini .google-play { box-shadow: inset 0 0 0 1px rgba(255, 255, 255, .28); }
.uyg-mini { margin-top: 22px; padding: 18px 20px; border-radius: 20px; align-items: flex-start; }
.uyg-mini img { width: 56px; height: 56px; }
.uyg-mini p { font-size: .95rem; line-height: 1.5; }
.uyg-mini .app-store { padding: 6px 14px 6px 11px; }
.uyg-mini .app-store span { font-size: 1.1rem; }
.uyg-mini .app-store svg { width: 22px; height: 22px; }

.ipucu { margin-top: 48px; background: var(--kart); border: 1px solid var(--cizgi); border-radius: var(--yaricap); padding: 22px 26px; }
.ipucu h2 { font-size: 1.25rem; margin-bottom: 6px; }
.ipucu p { margin: 0; color: var(--soluk); }

/* sık sorulanlar */
.etk-sss { background: var(--kart); border: 1px solid var(--cizgi); border-radius: var(--yaricap); padding: 4px 24px; }
.etk-sss details { border-bottom: 1px solid var(--cizgi); }
.etk-sss details:last-child { border-bottom: 0; }
.etk-sss summary { cursor: pointer; list-style: none; display: flex; justify-content: space-between; gap: 16px; align-items: center; padding: 16px 0; font: 700 1.05rem/1.4 var(--baslik); color: var(--grafit); }
.etk-sss summary::-webkit-details-marker { display: none; }
.etk-sss summary::after { content: "+"; flex: none; width: 28px; height: 28px; border-radius: 50%; display: grid; place-items: center; background: var(--kagit-2); font: 700 1.2rem/1 var(--govde); transition: transform .2s; }
.etk-sss details[open] summary::after { transform: rotate(45deg); }
.etk-sss details p { color: var(--soluk); margin: 0; padding-bottom: 16px; }
.lisans { margin: 48px 0 0; color: var(--soluk); font-size: .88rem; }

@media (max-width: 860px) {
  .oge-ust { grid-template-columns: 1fr; gap: 22px; }
  .kagit-kutu { position: static; max-width: 460px; }
  .yas-kart { grid-template-columns: 1fr; }
}
@media (max-width: 560px) {
  .tur-izgara { grid-template-columns: 1fr 1fr; gap: 12px; }
  .tur-kart .resim { height: 170px; padding: 12px; }
  .tur-kart .yazi { padding: 10px 12px 12px; }
  .tur-kart b { font-size: 1rem; }
  .tur-kart > svg { display: none; }
  .sayfa-izgara { grid-template-columns: 1fr 1fr; gap: 20px 12px; }
  .buyuk-izgara { grid-template-columns: 1fr; gap: 18px; }
  .buyuk-kart .resim { height: 250px; }
  .yelpaze img { height: 215px; }
  .yelpaze img:nth-child(n+2) { height: 190px; }
  .grup-izgara { grid-template-columns: 1fr 1fr; gap: 12px; }
  .grup-izgara .buyuk-kart { border-radius: 18px; }
  .grup-izgara .buyuk-kart .resim { height: 150px; padding: 14px 8px 0; }
  .grup-izgara .yelpaze img { height: 130px; bottom: -10px; }
  .grup-izgara .yelpaze img:nth-child(n+2) { height: 112px; }
  .grup-izgara .buyuk-kart .yazi { padding: 12px 12px 14px; gap: 2px; }
  .grup-izgara .buyuk-kart b { font-size: 1.02rem; }
  .grup-izgara .buyuk-kart small { display: none; }
  .grup-izgara .ac-dugme { padding: 7px 12px; font-size: .82rem; }
  .uyg-bant { flex-direction: column; align-items: flex-start; }
  .uyg-bant img { width: 72px; height: 72px; }
  .indirme .dugme { flex: 1 1 auto; }
}
@media print {
  @page { size: A4; margin: 0; }
  body { background: #fff; }
  body * { visibility: hidden; }
  .cubuk { position: static; }
  .yazdir, .yazdir * { visibility: visible; }
  .yazdir { position: fixed; left: 0; top: 0; width: 210mm; height: 297mm; border: 0; box-shadow: none; border-radius: 0; }
}
"""


# ---------------- Diller ----------------

DILLER = ['tr'] + ED.DILLER
HREFLANG = {'zh': 'zh-Hans'}
RTL = {'ar', 'ur'}
DIL_ADI = {d: json.loads((KOK / 'arac' / 'metin' / f'{d}.json').read_text(encoding='utf-8'))['ad'] for d in DILLER}
CEVIRI = {d: json.loads((KOK / 'arac' / 'ceviri' / 'etkinlik' / f'{d}.json').read_text(encoding='utf-8'))
          for d in ED.DILLER}
YT.ceviri_ekle(CEVIRI)
APP_DUGME = {d: json.loads((KOK / 'arac' / 'metin' / f'{d}.json').read_text(encoding='utf-8'))['as_tam'] for d in DILLER}
EKSIK = []  # QA: eksik çeviriler

UI_TR = {
    'kok': KLASOR, 'kok_ad': 'Boyama sayfaları',
    'ana_baslik': 'Boyama sayfaları ve çocuk etkinlikleri: ücretsiz çıktı al',
    'ana_aciklama': 'Çocuklar için {n} ücretsiz yazdırılabilir sayfa: hayvan, kış, taşıt, meyve, dinozor ve çiçek boyama, '
                    'mandala, noktaları birleştir, sayılarla boyama, labirent, simetri ve adım adım çizim. A4 PDF.',
    'ana_giris': 'Evde, sınıfta ya da yolculukta: {n} ücretsiz sayfa. Hepsi tek sayfa A4, kalın çizgili ve siyah beyaz '
                 'yazıcıya uygun. Bütün çizimler Ressamım için özgün olarak çizildi.',
    'ana_boyama_h2': 'Boyama sayfaları', 'ana_bulmaca_h2': 'Bulmaca ve çizim etkinlikleri',
    'ana_bulmaca_p': 'Boyamaktan fazlası: sayı, dikkat ve çizim çalışması.',
    'yas_h2': 'Hangi etkinlik hangi yaşa?',
    'yas': ['<b>3–5 yaş:</b> hayvan, meyve ve taşıt boyama, ilk labirentler, kolay noktaları birleştir, balon sayılarla boyama.',
            '<b>5–7 yaş:</b> dinozor ve çiçek boyama, kolay mandalalar, 20’ye kadar noktaları birleştir, adım adım çizim.',
            '<b>7–12 yaş:</b> ayrıntılı mandalalar, zor labirentler, simetri tamamlama.'],
    'sablon_link': 'Çizim şablonları da arıyorsanız: <a href="/boyama-sayfalari/yazdirilabilir-cizim-sayfalari/">haftalık çizim '
                   'planı, çizgi roman sayfası ve 8 şablon daha</a>.',
    'app_p': '<b>Kâğıtta bitti mi? Ekranda devam!</b> Ressamım uygulamasında Çizim Öğretmeni hayvanları, taşıtları, '
             'çiçekleri ve daha fazlasını adım adım, sesli anlatır. 4–12 yaş, reklamsız.',
    'play': 'Google Play çok yakında', 'app_alt': 'Ressamım uygulama simgesi',
    'lisans': 'Bütün çizimler Ressamım için özgün olarak hazırlandı. Evde, sınıfta ve atölyede ücretsiz çoğaltıp '
              'kullanabilirsiniz; satmayın ve başka sitede kendi ürününüz gibi yayımlamayın.',
    'ana_sayfa': 'Ana sayfa', 'hepsi': 'Bütün etkinlikler', 'gizlilik': 'Gizlilik Politikası',
    'pdf': 'PDF indir (A4)', 'png': 'PNG indir', 'yazdir': 'Hemen yazdır',
    'not_oge': 'Ücretsiz, kayıt gerekmez · {yas} · Tek sayfa A4, siyah beyaz yazıcıda da çalışır.',
    'veli_h2': 'Veliler ve öğretmenler için', 'paket_oge': 'Bu serinin {n} sayfasını tek PDF olarak indir',
    'baska_h2': 'Benzer sayfalar', 'diger_h2': 'Diğer etkinlikler',
    'tur_ek': 'Bir sayfaya tıklayın, PDF ya da PNG olarak indirin.', 'tur_paket': 'İlk {n} sayfayı tek PDF olarak indir',
    'not_tur': 'Ücretsiz, kayıt gerekmez · {yas} · A4', 'nasil_h2': 'Nasıl kullanılır?', 'sss_h2': 'Sık sorulanlar',
    'sss': [('Sayfalar ücretsiz mi?', 'Evet. Hepsi ücretsizdir; indirmek için kayıt, e-posta ya da uygulama gerekmez.'),
            ('Nasıl çıktı alırım?', 'Sayfayı açıp "PDF indir"e basın ve yazıcıdan A4 olarak yazdırın. Telefondan da '
                                     'yazdırabilirsiniz: PDF açılınca paylaş menüsünde "Yazdır"ı seçin.'),
            ('Siyah beyaz yazıcıda çalışır mı?', 'Evet. Bütün sayfalar siyah beyaz için hazırlandı. Yalnızca sayılarla '
                                                  'boyamadaki renk kutusu renklidir.'),
            ('Okulda ya da atölyede kullanabilir miyim?', 'Evet, sınıfta ve atölyede çoğaltıp kullanabilirsiniz. Satmayın '
                                                           've başka sitede kendi ürününüz gibi yayımlamayın.'),
            ('Çizimler nereden geliyor?', 'Hepsi Ressamım için özgün olarak çizildi. Çizgi film ya da marka karakteri yoktur.')],
    'aciklama_oge': '{h1}: ücretsiz çıktı al. {kisa} {yas_b} için tek sayfa A4; PDF ya da PNG olarak indir, yazdır.',
    'onizleme': '{x} önizlemesi', 'alt_kagit': '{h1}: yazdırılabilir A4 sayfa', 'sayfa_n': '{n} sayfa',
    'bu_sayfada': 'Ne yapacaksın?',
}


def ui(dil):
    return UI_TR if dil == 'tr' else ED.UI[dil]


def _slug(metin):
    import unicodedata
    m = unicodedata.normalize('NFKD', metin.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', m).strip('-')


SEVIYELER = ['En kolay', 'En zor', 'Kolay', 'Orta', 'Zor']  # uzun olan önce


def _seviye(kisa):
    for s in SEVIYELER:
        if kisa.startswith(s):
            return s
    return None


def tur_metni(dil, tur):
    """(ad, h1, yaş, açıklama, giriş, ipucu)"""
    if dil == 'tr':
        return tur['ad'], tur['h1'], tur['yas'], tur['aciklama'], tur['giris'], tur['ipucu']
    return ED.TURLER[dil][tur['slug']]


def oge_metni(dil, tur, oge):
    """Bir öğenin seçilen dildeki adı, kısa açıklaması, başlığı, h1'i, yönergesi ve adres parçası."""
    s = tur['slug']
    islev, arg = oge[3]
    n = None
    if islev.startswith('noktalar'):
        n = int(re.search(r'(\d+)’', oge[2].split('den')[-1]).group(1))
    if dil == 'tr':
        return {'ad': oge[1], 'kisa': oge[4], 'baslik': oge_basligi(tur, oge), 'h1': sayfa_h1(tur, oge),
                'yonerge': oge[2], 'slug': oge[0]}
    c = CEVIRI[dil]
    U = ED.UI[dil]
    sb = c['sablon']
    m = re.fullmatch(r'Mandala (\d+)', oge[1])
    if m:
        ad = sb['mandala'].format(n=m.group(1))
    else:
        ad = c['ad'].get(oge[1])
        if ad is None:
            EKSIK.append(f'{dil}: ad yok: {oge[1]}')
            ad = CEVIRI['en']['ad'].get(oge[1], oge[1])
    nokta = sb['adim'][-1]
    if s == 'noktalari-birlestir':
        kisa = sb['nokta'].format(n=n)
    elif s == 'sayilarla-boyama':
        kisa = sb['sayili'].format(n=int(re.match(r'(\d+)', oge[4]).group(1)))
    elif s == 'labirent':
        w, h = re.search(r'(\d+)×(\d+)', oge[4]).groups()
        kisa = sb['labirent'].format(seviye=sb['seviye'][_seviye(oge[4])], w=w, h=h)
    elif s == 'adim-adim-cizim':
        kisa = sb['adim'].format(n=int(re.match(r'(\d+)', oge[4]).group(1)))
    elif m:
        kisa = sb['seviye'][_seviye(oge[4])] + nokta
    else:
        kisa = c['kisa'].get(f'{s}/{oge[0]}')
        if kisa is None:
            EKSIK.append(f'{dil}: kısa açıklama yok: {s}/{oge[0]}')
            kisa = ''
    adk = ad[0].lower() + ad[1:] if dil in ED.KUCUK_HARF else ad
    a = ''
    if dil == 'en':
        a = 'an ' if adk[0] in 'aeiou' else 'a '
        if adk.endswith('s') and adk not in ('cactus', 'bus'):
            a = ''
    deg = {'ad': ad, 'adk': adk, 'n': n, 'a': a}
    if s == 'mandala-boyama':
        baslik, h1 = ad, U['t_boyama'].format(**deg)
    elif s.endswith('boyama') and s != 'sayilarla-boyama':
        baslik = h1 = U['t_boyama'].format(**deg)
    elif s == 'noktalari-birlestir':
        baslik, h1 = U['t_nokta'].format(**deg), U['h_nokta'].format(**deg)
    elif s == 'sayilarla-boyama':
        baslik = h1 = U['t_sayili'].format(**deg)
    elif s == 'labirent':
        baslik = U['t_labirent'].format(**deg)
        h1 = U['h_labirent'].format(seviye=sb['seviye'][_seviye(oge[4])], **deg)
    elif s == 'simetri-tamamlama':
        baslik, h1 = U['t_simetri'].format(**deg), U['h_simetri'].format(**deg)
    else:
        baslik, h1 = U['t_adim'].format(**deg), U['h_adim'].format(**deg)
    yon = {'boyama': 'yon_boyama', 'mandala': 'yon_mandala', 'labirent': 'yon_labirent', 'simetri': 'yon_simetri',
           'adim_adim': 'yon_adim'}.get(islev) or ('yon_nokta' if islev.startswith('noktalar') else 'yon_sayili')
    return {'ad': ad, 'kisa': kisa, 'baslik': baslik, 'h1': h1, 'yonerge': U[yon].format(n=n),
            'slug': _slug(CEVIRI['en']['ad'].get(oge[1], oge[1]) if not m else oge[1])}


def kok_yol(tur=None, oge=None, dil='tr'):
    """Sayfanın sitedeki yolu (/.../). Türkçe: /boyama-sayfalari/<tür>/<öğe>/, diğer diller: /<dil>/<kök>/<tür>/<öğe>/."""
    if dil == 'tr':
        y = f'/{KLASOR}/'
        if tur:
            y += f'{tur["slug"]}/'
        if oge:
            y += f'{oge[0]}/'
        return y
    y = f'/{dil}/{ED.UI[dil]["kok"]}/'
    if tur:
        y += f'{ED.TUR_SLUG[tur["slug"]]}/'
    if oge:
        y += f'{oge_metni(dil, tur, oge)["slug"]}/'
    return y


def dosya_yolu(tur, oge, uzanti):
    """İndirilen dosyalar dilsizdir; hepsi Türkçe klasörde durur."""
    return f'/{KLASOR}/{tur["slug"]}/{oge[0]}/{dosya_adi(tur, oge)}{uzanti}'


# Öğe sayfası <title> eki: arama sonucunda "ücretsiz, yazdırılabilir" olduğu görünsün (GSC 21 Ara: ilk 10'da olup tıklanmayan sayfalar).
BASLIK_EK = {
    'tr': ' – ücretsiz yazdır (PDF)', 'en': ' – free printable PDF', 'es': ' – gratis para imprimir (PDF)',
    'fr': ' – gratuit à imprimer (PDF)', 'pt': ' – grátis para imprimir (PDF)', 'ru': ' — распечатать бесплатно (PDF)',
    'zh': '（免费打印 PDF）', 'hi': ' – मुफ़्त प्रिंट करें (PDF)', 'bn': ' – বিনামূল্যে প্রিন্ট করুন (PDF)',
    'ar': ' – للطباعة مجانًا (PDF)', 'ur': ' – مفت پرنٹ کریں (PDF)',
}


def bas(dil, baslik, aciklama, yol_fn, resim, jsonld, tur='website', ek=''):
    e = html.escape
    adres = SITE + yol_fn(dil)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    alt = ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE + yol_fn(d)}">' for d in DILLER)
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE + yol_fn("en")}">'
    yon = ' dir="rtl"' if dil in RTL else ''
    return f"""<!doctype html>
<html lang="{HREFLANG.get(dil, dil)}"{yon}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik + ek)} · {ortak.marka(dil)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="theme-color" content="#FAF6EE">
<link rel="canonical" href="{adres}">
{alt}
<link rel="icon" href="/simge.png">
<meta property="og:type" content="{tur}"><meta property="og:site_name" content="{ortak.marka(dil)}"><meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(aciklama)}"><meta property="og:url" content="{adres}"><meta property="og:image" content="{resim}"><meta property="og:locale" content="{HREFLANG.get(dil, dil).replace('-', '_')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/stil.css">
<link rel="stylesheet" href="/{KLASOR}/etkinlik.css">
{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body class="etk-sayfa">
{ortak.ust_cubuk(dil, 'etkinlik', yol_fn)}
<main class="etk kap">
"""


def yol_izi(parcalar):
    """[(ad, adres|None)] → görünür yol izi ve BreadcrumbList."""
    gor = '<span aria-hidden="true">›</span>'.join(
        f'<a href="{a}">{html.escape(ad)}</a>' if a else f'<span aria-current="page">{html.escape(ad)}</span>'
        for ad, a in parcalar)
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': ad, **({'item': SITE + a} if a else {})}
        for i, (ad, a) in enumerate(parcalar)]}
    return f'<nav class="yol" aria-label="breadcrumb">{gor}</nav>', ld


def ana_adres(dil):
    return '/' if dil == 'tr' else f'/{dil}/'


def uygulama(dil, mini=False):
    """Uygulamaya yönlendiren kart: tür ve ana sayfalarda geniş bant, öğe sayfasında indirme düğmelerinin altında küçük kart."""
    U = ui(dil)
    sinif = 'uyg-mini' if mini else 'uyg-bant'
    return (f'<aside class="{sinif}"><img src="/simge.png" alt="{html.escape(U["app_alt"])}" width="72" height="72" '
            f'loading="lazy"><div class="metin"><p>{U["app_p"]}</p><div class="eylem">{ortak.app_store_dugme(dil)}'
            f'{ortak.play_dugme(dil)}</div></div></aside>')


def tur_baglantilari(dil):
    return [(tur_metni(dil, t)[0], kok_yol(t, dil=dil)) for t in TURLER]


def tur_cipleri(dil, secili=None):
    """Bütün türler yan yana: bir türden ötekine tek dokunuşla geçiş."""
    e = html.escape
    return '<nav class="tur-cipler">' + ''.join(
        f'<a href="{kok_yol(t, dil=dil)}"{" aria-current=\"page\"" if t is secili else ""}>{e(tur_metni(dil, t)[0])}</a>'
        for t in TURLER) + '</nav>'


# Arama kutusu: hub ve tür sayfalarında; dizin /boyama-sayfalari/ara/<dil>.json, betik /boyama-sayfalari/ara.js
ARA_METIN = {
    'tr': ('Sayfalarda ara', 'Ara: kedi, dinozor, kar, mandala…', '{n} sonuç', 'Sonuç bulunamadı. Başka bir kelime deneyin.', 'Daha fazla göster'),
    'en': ('Search the pages', 'Search: cat, dinosaur, snow, mandala…', '{n} results', 'No results. Try another word.', 'Show more'),
    'es': ('Buscar en las páginas', 'Buscar: gato, dinosaurio, nieve, mandala…', '{n} resultados', 'Sin resultados. Prueba otra palabra.', 'Ver más'),
    'fr': ('Rechercher', 'Rechercher : chat, dinosaure, neige, mandala…', '{n} résultats', 'Aucun résultat. Essayez un autre mot.', 'Voir plus'),
    'pt': ('Pesquisar nas páginas', 'Pesquisar: gato, dinossauro, neve, mandala…', '{n} resultados', 'Nenhum resultado. Tente outra palavra.', 'Ver mais'),
    'ru': ('Поиск по страницам', 'Поиск: кошка, динозавр, снег, мандала…', 'Найдено: {n}', 'Ничего не найдено. Попробуйте другое слово.', 'Показать ещё'),
    'zh': ('搜索页面', '搜索：猫、恐龙、雪、曼陀罗…', '{n} 个结果', '没有结果。换个词试试。', '显示更多'),
    'hi': ('पेज खोजें', 'खोजें: बिल्ली, डायनासोर, बर्फ, मंडला…', '{n} परिणाम', 'कोई परिणाम नहीं। कोई और शब्द आज़माएँ।', 'और दिखाएँ'),
    'bn': ('পাতা খুঁজুন', 'খুঁজুন: বিড়াল, ডাইনোসর, বরফ, মন্ডালা…', '{n}টি ফলাফল', 'কোনো ফলাফল নেই। অন্য শব্দ দিয়ে চেষ্টা করুন।', 'আরও দেখুন'),
    'ar': ('ابحث في الصفحات', 'ابحث: قطة، ديناصور، ثلج، ماندالا…', '{n} نتيجة', 'لا توجد نتائج. جرّب كلمة أخرى.', 'عرض المزيد'),
    'ur': ('صفحات میں تلاش کریں', 'تلاش: بلی، ڈائنوسار، برف، منڈلا…', '{n} نتائج', 'کوئی نتیجہ نہیں۔ کوئی اور لفظ آزمائیں۔', 'مزید دکھائیں'),
}


def ara_kutusu(dil):
    """Bütün etkinlik sayfalarında (11 dilde ayrı dizin) arama. JS yoksa form hub sayfasına ?q= ile gider."""
    e = html.escape
    etiket, ipucu, sonuc, yok, daha = ARA_METIN[dil]
    return (f'<form class="ara" role="search" action="{kok_yol(dil=dil)}" data-dizin="/{KLASOR}/ara/{dil}.json" '
            f'data-sonuc="{e(sonuc)}" data-yok="{e(yok)}" data-daha="{e(daha)}">'
            f'<label class="gizli" for="ara-q">{e(etiket)}</label>{ortak.ikon("ara")}'
            f'<input id="ara-q" type="search" name="q" placeholder="{e(ipucu)}" autocomplete="off" enterkeyhint="search">'
            f'</form>')


ARA_SONUC = '<div class="ara-sonuc" aria-live="polite" hidden></div>'


def ara_dizini(dil):
    """[ad, tür, grup, adres, küçük resim] — istemcide aranır."""
    out = []
    for t in TURLER:
        tad = tur_metni(dil, t)[0]
        for g, og in EG.gruplar(t, TURLER):
            gad = EG.ad(g, dil)
            for o in og:
                out.append([oge_metni(dil, t, o)['ad'], tad, gad, kok_yol(t, o, dil), dosya_yolu(t, o, '-kucuk.jpg')])
    return out


def son(dil, yol_fn):
    U = ui(dil)
    e = html.escape
    sablon = (' · <a href="/boyama-sayfalari/yazdirilabilir-cizim-sayfalari/">Yazdırılabilir çizim sayfaları</a>'
              if dil == 'tr' else '')
    return f"""<p class="lisans">{e(U['lisans'])}{sablon}</p>
</main>
{ortak.alt_bilgi(dil, tur_baglantilari(dil), yol_fn, dil_satiri=False)}
<script src="/site.js" defer></script>
<script src="/{KLASOR}/ara.js" defer></script>
</body>
</html>
"""


def kart(dil, tur, o, href, no=None):
    e = html.escape
    U = ui(dil)
    m = oge_metni(dil, tur, o)
    bas_ = f'<span class="no">{no}</span>' if no else ''
    return (f'<a class="kart" href="{href}"><span class="resim"><img src="{dosya_yolu(tur, o, "-kucuk.jpg")}" width="397" height="561" '
            f'alt="{e(U["onizleme"].format(x=m["h1"]))}" loading="lazy">{bas_}</span><h3>{e(m["ad"])}</h3>'
            f'<p>{e(m["kisa"])}</p></a>')


def yelpaze(tur, ogeler, resimler=None):
    """Büyük kartlardaki üç kâğıtlık yelpaze (ilk, ortadaki, son öğe) ya da verilen resimler."""
    if resimler is None:
        sec = [ogeler[0]] + ([ogeler[len(ogeler) // 2]] if len(ogeler) > 2 else []) + ([ogeler[-1]] if len(ogeler) > 1 else [])
        resimler = [dosya_yolu(tur, o, "-kucuk.jpg") for o in sec]
    return '<span class="yelpaze">' + ''.join(
        f'<img src="{r}" width="397" height="561" alt="" loading="lazy">' for r in resimler) + '</span>'


# "Hangi etkinlik hangi yaşa?" kartları: (tür, grup ya da None); sıra metindeki listeyle aynı.
YAS_TURLER = [
    [('hayvan-boyama', None), ('meyve-sebze-boyama', None), ('tasit-boyama', None), ('kis-boyama', None),
     ('yiyecek-boyama', None), ('labirent', 'kolay'), ('noktalari-birlestir', None), ('sayilarla-boyama', None)],
    [('dinozor-boyama', None), ('cicek-boyama', None), ('masal-boyama', None), ('uzay-boyama', None),
     ('muzik-aletleri-boyama', None), ('mandala-boyama', 'kolay'), ('noktalari-birlestir', None), ('adim-adim-cizim', None)],
    [('mandala-boyama', 'zor'), ('labirent', 'zor'), ('simetri-tamamlama', None)],
]

# Çizim şablonları (yalnız Türkçe). Sayfa Hazır Şablonlar'da (arac/tasinan.py), PDF/JPG dosyaları eski klasörde.
SABLON_YOL = '/boyama-sayfalari/yazdirilabilir-cizim-sayfalari/'
SABLON_DOSYA = '/veliler/yazdirilabilir-cizim-sayfalari/'
SABLONLAR = [('01-haftalik-cizim-plani', 'Haftalık çizim planı', 'Her gün için küçük bir çizim fikri.'),
             ('02-bugun-ne-cizdim', 'Bugün ne çizdim?', 'Günün resmi ve tarihi için bir sayfa.'),
             ('03-sekli-tamamla', 'Şekli tamamla', 'Yarım şekilleri hayal gücüyle bitir.'),
             ('04-cizgi-isinmasi', 'Çizgi ısınması', 'Düz, eğri ve zikzak çizgi alıştırması.'),
             ('05-yuz-ifadeleri', 'Yüz ifadeleri', 'Mutlu, üzgün, şaşkın yüzler çiz.'),
             ('06-cizgi-roman-sayfasi', 'Kendi çizgi romanın', 'Kutulara kendi hikâyeni çiz.'),
             ('07-doga-gozlem-sayfasi', 'Doğa gözlem sayfası', 'Dışarıda gördüğünü çiz ve not al.'),
             ('08-sergi-etiketleri', 'Sergi etiketleri', 'Evde resim sergisi için etiketler.'),
             ('09-renk-karistirma-tablosu', 'Renk karıştırma tablosu', 'İki renk karışınca ne olur?'),
             ('10-kis-cizim-kartlari', 'Kış çizim kartları', 'Kesip çek, kartta ne çıkarsa çiz.')]


def _sablon_resim(k):
    return f'{SABLON_DOSYA}{k}.jpg'


def sablon_karti(renk=4):
    resim = _sablon_resim
    return buyuk_kart('tr', None, [], SABLON_YOL, 'Çizim defteri sayfaları', '4–12 yaş',
                       'Plan, çizgi roman, renk tablosu: çizime başlamak için hazır sayfalar.',
                       f'<a href="{SABLON_DOSYA}ressamim-10-cizim-sayfasi.pdf">Hepsi tek PDF</a>'
                       f'<a href="#sablon">10 sayfayı gör</a>', renk,
                       [resim(SABLONLAR[0][0]), resim(SABLONLAR[5][0]), resim(SABLONLAR[8][0])], len(SABLONLAR))


def sablon_bolumu():
    e = html.escape
    resim = _sablon_resim
    kartlar = ''.join(
        f'<li><a class="kart" href="{SABLON_DOSYA}{k}.pdf"><span class="resim"><img src="{resim(k)}" width="397" height="561" '
        f'alt="{e(ad)} yazdırılabilir sayfa önizlemesi" loading="lazy"><span class="no">{i}</span></span>'
        f'<h3>{e(ad)}</h3><p>{e(kisa)}</p></a><a class="pdf" href="{SABLON_DOSYA}{k}.pdf" download>PDF</a></li>'
        for i, (k, ad, kisa) in enumerate(SABLONLAR, 1))
    return (f'<section id="sablon" class="tur-grup"><h2>Çizim defteri sayfaları</h2>\n'
            f'<p>Plan, çizgi roman, renk tablosu: çizime başlamak için 10 hazır sayfa. '
            f'<a href="{SABLON_YOL}">Nasıl kullanılır?</a></p>\n'
            f'<ul class="sayfa-izgara sablon-izgara">{kartlar}</ul></section>\n')


RENKLER = ['#F6E2B3', '#DCE8F4', '#F8D9DC', '#DDEBD9', '#E9E0F3', '#FBE3CF']


def buyuk_kart(dil, tur, ogeler, href, baslik, alt_satir, aciklama='', cipler='', renk=0, resimler=None, n=None):
    """Etkinlik ana sayfasında tür, tür sayfasında grup için aynı biçimde büyük görselli kart."""
    e = html.escape
    U = ui(dil)
    cip = f'<span class="cipler">{cipler}</span>' if cipler else ''
    ac = f'<span class="acik">{e(aciklama)}</span>' if aciklama else ''
    return (f'<li class="buyuk-kart" style="--z: {RENKLER[renk % len(RENKLER)]}">'
            f'<a class="kapla" href="{href}" aria-label="{e(baslik)}"></a>'
            f'<span class="resim">{yelpaze(tur, ogeler, resimler)}</span>'
            f'<span class="yazi"><b>{e(baslik)}</b>{f"<small>{e(alt_satir)}</small>" if alt_satir else ""}{ac}{cip}'
            f'<span class="ac-dugme">{e(U["sayfa_n"].format(n=len(ogeler) if n is None else n))}{ortak.ikon("ok")}</span></span></li>')


KOMSU = 8  # öğe sayfasında gösterilen benzer sayfa sayısı (tür 500 sayfaya çıkınca HTML küçük kalsın)


def oge_sayfasi(dil, tur, oge) -> str:
    e = html.escape
    U = ui(dil)
    yol_fn = lambda d: kok_yol(tur, oge, d)  # noqa: E731
    m = oge_metni(dil, tur, oge)
    tad, _, tyas, _, tgiris, tipucu = tur_metni(dil, tur)
    h1 = m['h1']
    yas_b = tyas[0].upper() + tyas[1:]
    aciklama = U['aciklama_oge'].format(h1=h1, kisa=m['kisa'], yas=tyas, yas_b=yas_b)
    yi, yld = yol_izi([(ortak.marka(dil), ana_adres(dil)), (U['kok_ad'], kok_yol(dil=dil)), (tad, kok_yol(tur, dil=dil)),
                       (m['ad'], None)])
    png, pdf = SITE + dosya_yolu(tur, oge, '.png'), dosya_yolu(tur, oge, '.pdf')
    ld = {'@context': 'https://schema.org', '@type': 'ImageObject', 'name': h1, 'description': aciklama,
          'contentUrl': png, 'thumbnailUrl': SITE + dosya_yolu(tur, oge, '-kucuk.jpg'), 'inLanguage': HREFLANG.get(dil, dil),
          'isAccessibleForFree': True, 'creator': {'@type': 'Organization', 'name': ortak.marka(dil), 'url': SITE + '/'},
          'copyrightNotice': ortak.marka(dil), 'license': SITE + kok_yol(dil=dil), 'acquireLicensePage': SITE + kok_yol(dil=dil)}
    ogeler = tur['ogeler']
    i = next(k for k, o in enumerate(ogeler) if o[0] == oge[0])
    digerleri = [ogeler[(i + k) % len(ogeler)] for k in range(1, min(KOMSU, len(ogeler) - 1) + 1)]
    kartlar = ''.join(f'<li>{kart(dil, tur, o, kok_yol(tur, o, dil))}</li>' for o in digerleri)
    giris = tgiris.split('.')[0] if dil == 'tr' else ''
    old = OG.ld(dil, oge, h1, SITE + kok_yol(tur, oge, dil), png, tyas, HREFLANG.get(dil, dil))
    oz = OZ.metin(dil, tur['slug'], oge[0])
    ozel = f'<p class="oge-ozel">{e(oz)}</p>\n' if oz else ''
    return (bas(dil, h1, aciklama, yol_fn, png, [yld, ld, old], 'article', BASLIK_EK.get(dil, '')) + yi + f"""
<div class="oge-ust">
<div class="kagit-kutu"><img class="kagit yazdir" src="{dosya_yolu(tur, oge, '.png')}" width="1240" height="1754" alt="{e(U['alt_kagit'].format(h1=h1))}"></div>
<div class="oge-yan">
<h1>{e(h1)}</h1>
<p class="oge-giris">{e(m['kisa'])}{(' ' + e(giris) + '.') if giris else ''}</p>
{ozel}<p class="yonerge"><b>{e(U['bu_sayfada'])}</b> {e(m['yonerge'])}</p>
<div class="indirme"><a class="dugme ana" href="{pdf}" download>{e(U['pdf'])}</a><a class="dugme ikinci" href="{dosya_yolu(tur, oge, '.png')}" download>{e(U['png'])}</a><button class="dugme ikinci" type="button" onclick="window.print()">{e(U['yazdir'])}</button></div>
<p class="kucuk-not">{e(U['not_oge'].format(yas=tyas))}</p>
{uygulama(dil, mini=True)}
<div class="veli">
<h2>{e(U['veli_h2'])}</h2>
<p>{e(tipucu)}</p>
<p><a href="/{KLASOR}/{tur['slug']}/{tur['slug']}-paket.pdf" download>{e(U['paket_oge'].format(n=min(PAKET, len(ogeler))))}</a></p>
</div>
{OG.html_blok(dil, oge)}
</div>
</div>
<h2 class="ara-baslik">{e(U['baska_h2'])}</h2>
<ul class="sayfa-izgara">{kartlar}</ul>
<p class="hepsi"><a class="dugme ikinci" href="{kok_yol(tur, dil=dil)}">{e(tad)} · {e(U['sayfa_n'].format(n=len(ogeler)))}</a></p>
<h2 class="ara-baslik">{e(U['diger_h2'])}</h2>
{tur_cipleri(dil, tur)}
""" + son(dil, yol_fn))


def sss_html_ld(dil):
    S = ui(dil)['sss']
    h = '<div class="etk-sss">' + ''.join(
        f'<details><summary>{html.escape(s)}</summary><p>{html.escape(c)}</p></details>' for s, c in S) + '</div>'
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': s, 'acceptedAnswer': {'@type': 'Answer', 'text': c}} for s, c in S]}
    return h, ld


def tur_sayfasi(dil, tur) -> str:
    e = html.escape
    U = ui(dil)
    yol_fn = lambda d: kok_yol(tur, dil=d)  # noqa: E731
    adres = SITE + yol_fn(dil)
    tad, th1, tyas, tacik, tgiris, tipucu = tur_metni(dil, tur)
    ilk = tur['ogeler'][0]
    yi, yld = yol_izi([(ortak.marka(dil), ana_adres(dil)), (U['kok_ad'], kok_yol(dil=dil)), (tad, None)])
    sh, sld = sss_html_ld(dil)
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': th1, 'description': tacik,
          'url': adres, 'inLanguage': HREFLANG.get(dil, dil), 'hasPart': [
              {'@type': 'ImageObject', 'name': oge_metni(dil, tur, o)['h1'], 'url': SITE + kok_yol(tur, o, dil),
               'contentUrl': SITE + dosya_yolu(tur, o, '.png')} for o in tur['ogeler']]}
    no = {o[0]: i for i, o in enumerate(tur['ogeler'], 1)}
    gruplar = EG.gruplar(tur, TURLER)
    grup_kartlari = ''.join(
        buyuk_kart(dil, tur, og, f'#g-{g}', EG.ad(g, dil), U['sayfa_n'].format(n=len(og)), renk=i)
        for i, (g, og) in enumerate(gruplar))
    bolumler = ''.join(
        f'<section class="grup-bolum" id="g-{g}"><h2>{e(EG.ad(g, dil))} <small>{e(U["sayfa_n"].format(n=len(og)))}</small></h2>'
        '<ul class="sayfa-izgara">' + ''.join(
            f'<li>{kart(dil, tur, o, kok_yol(tur, o, dil), no[o[0]])}'
            f'<a class="pdf" href="{dosya_yolu(tur, o, ".pdf")}" download>PDF</a></li>' for o in og) + '</ul></section>'
        for g, og in gruplar)
    n = min(PAKET, len(tur['ogeler']))
    return (bas(dil, th1, tacik, yol_fn, SITE + dosya_yolu(tur, ilk, '.png'), [yld, ld, sld])
            + yi + f"""
{tur_cipleri(dil, tur)}
<header class="etk-bas">
<h1>{e(th1)}</h1>
<p class="giris-metni">{e(tgiris)} {e(U['tur_ek'])}</p>
<div class="indirme"><a class="dugme ana" href="/{KLASOR}/{tur['slug']}/{tur['slug']}-paket.pdf" download>{e(U['tur_paket'].format(n=n))}</a></div>
<p class="kucuk-not">{e(U['not_tur'].format(yas=tyas))} · {e(U['sayfa_n'].format(n=len(tur['ogeler'])))}</p>
{ara_kutusu(dil)}
</header>
{ARA_SONUC}
<ul class="buyuk-izgara grup-izgara">{grup_kartlari}</ul>
{bolumler}
{TS.bolum(dil, TS.tur_icin(tur['slug']))}<section class="ipucu"><h2>{e(U['nasil_h2'])}</h2><p>{e(tipucu)}</p></section>
{uygulama(dil)}
<h2 class="ara-baslik">{e(U['sss_h2'])}</h2>
{sh}
""" + son(dil, yol_fn))


def ana_sayfa(dil) -> str:
    e = html.escape
    U = ui(dil)
    M = ortak.METIN[dil]
    yol_fn = lambda d: kok_yol(dil=d)  # noqa: E731
    adres = SITE + yol_fn(dil)
    toplam = sum(len(t['ogeler']) for t in TURLER)
    baslik = U['ana_baslik']
    aciklama = U['ana_aciklama'].format(n=toplam)
    yi, yld = yol_izi([(ortak.marka(dil), ana_adres(dil)), (U['kok_ad'], None)])
    sh, sld = sss_html_ld(dil)
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': baslik, 'description': aciklama,
          'url': adres, 'inLanguage': HREFLANG.get(dil, dil),
          'hasPart': [{'@type': 'CollectionPage', 'name': tur_metni(dil, t)[1], 'url': SITE + kok_yol(t, dil=dil)}
                      for t in TURLER]}
    tur_bul = {t['slug']: t for t in TURLER}

    def tkart(i, t, g=None):
        tad, _, tyas, _, tgiris, _ = tur_metni(dil, t)
        giris = re.split(r'(?<=[.!?。।۔])\s*', tgiris.strip())[0]
        if g:
            ogs = dict(EG.gruplar(t, TURLER))[g]
            return buyuk_kart(dil, t, ogs, f'{kok_yol(t, dil=dil)}#g-{g}', f'{tad} · {EG.ad(g, dil)}', tyas, giris, '', i)
        cipler = ''.join(f'<a href="{kok_yol(t, dil=dil)}#g-{k}">{e(EG.ad(k, dil))}</a>' for k, _ in EG.gruplar(t, TURLER))
        return buyuk_kart(dil, t, t['ogeler'], kok_yol(t, dil=dil), tad, tyas, giris, cipler, i)

    def yas_metni(metin):
        m_ = re.match(r'<b>(.*?)</b>\s*(.*)', metin, re.S)
        yb = re.sub(r'\s*[:：]\s*$', '', m_.group(1)) if m_ else ''
        acik = html.unescape(m_.group(2) if m_ else re.sub('<[^>]+>', '', metin)).strip()
        return yb, acik[:1].upper() + acik[1:]

    def ykart(i, metin, liste):
        yb, yacik = yas_metni(metin)
        resimler, cipler, n = [], '', 0
        for slug, g in liste:
            t = tur_bul[slug]
            ogs = dict(EG.gruplar(t, TURLER))[g] if g else t['ogeler']
            ad_ = tur_metni(dil, t)[0] + (f' · {EG.ad(g, dil)}' if g else '')
            cipler += f'<a href="{kok_yol(t, dil=dil)}{f"#g-{g}" if g else ""}">{e(ad_)}</a>'
            n += len(ogs)
            if len(resimler) < 3:
                resimler.append(dosya_yolu(t, ogs[len(ogs) // 3], '-kucuk.jpg'))
        return buyuk_kart(dil, None, [], f'#yas-{i + 1}', yb, '', yacik, cipler, i, resimler, n)

    tr = dil == 'tr'
    yas_kartlari = ''.join(ykart(i, y, YAS_TURLER[i]) for i, y in enumerate(U['yas'][:3]))
    bolumler = ''
    for i, metin in enumerate(U['yas'][:3]):
        yb, yacik = yas_metni(metin)
        kartlar = ''.join(tkart(j, tur_bul[sl], g) for j, (sl, g) in enumerate(YAS_TURLER[i]))
        if tr:
            kartlar += sablon_karti(len(YAS_TURLER[i]))
        bolumler += (f'<section id="yas-{i + 1}" class="tur-grup yas-bolum"><h2>{e(yb)}</h2><p>{e(yacik)}</p>\n'
                     f'<ul class="buyuk-izgara">{kartlar}</ul></section>\n')
    sablon = sablon_bolumu() if tr else ''
    return (bas(dil, baslik, aciklama, yol_fn, SITE + f'/{KLASOR}/hayvan-boyama/kedi/kedi-boyama-sayfasi.png', [yld, ld, sld])
            + yi + f"""
<header class="etk-bas merkez">
<h1>{e(baslik)}</h1>
<p class="giris-metni">{e(U['ana_giris'].format(n=toplam))}</p>
<ul class="olcu"><li><b>{e(U['sayfa_n'].format(n=toplam))}</b></li><li><b>A4 · PDF</b></li><li>{e(M['etk_ust'])}</li></ul>
{ara_kutusu(dil)}
</header>
{ARA_SONUC}
<section id="yas" class="tur-grup"><h2>{e(U['yas_h2'])}</h2>
<ul class="buyuk-izgara">{yas_kartlari}</ul>
{tur_cipleri(dil)}</section>
{SPV.bant(sys.modules[__name__], dil)}{SNV.bant(dil)}{OV.bant(dil)}{bolumler}{sablon}{TS.bolum(dil, TS.tur_icin(None))}{uygulama(dil)}
<h2 class="ara-baslik">{e(U['sss_h2'])}</h2>
{sh}
""" + son(dil, yol_fn))


def kucult(pngler):
    """PNG'leri az renkli palete çevirir (çizgi çizim; boyut ~4 kat küçülür)."""
    from PIL import Image
    for yol in pngler:
        im = Image.open(yol).convert('RGB')
        im.quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)


def pdf_kucult(pdfler):
    """Chromium PDF'lerindeki 8-9 haneli sayıları 2 haneye yuvarlar (0,01 mm; dosya ~%25 küçülür)."""
    import re
    from pypdf import PdfReader, PdfWriter
    sayi = re.compile(rb'-?\d*\.\d+')

    def yuvarla(m):
        return (('%.2f' % float(m.group())).rstrip('0').rstrip('.') or '0').encode()
    for yol in pdfler:
        w = PdfWriter(clone_from=PdfReader(str(yol)))
        for sayfa in w.pages:
            icerik = sayfa['/Contents'].get_object()
            icerik.set_data(sayi.sub(yuvarla, icerik.get_data()))
        w.write(str(yol))


def diller_yaz(dil):
    """Bir dilin bütün sayfalarını /<dil>/<kök>/ altına yazar; artık olmayan klasörleri siler."""
    kok = KOK / dil / ED.UI[dil]['kok']
    yazilan = set()

    def yaz(yol, icerik):
        d = KOK / yol.strip('/')
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(icerik, encoding='utf-8')
        yazilan.add(d)
    yaz(kok_yol(dil=dil), ana_sayfa(dil))
    for tur in TURLER:
        yaz(kok_yol(tur, dil=dil), tur_sayfasi(dil, tur))
        for oge in tur['ogeler']:
            yaz(kok_yol(tur, oge, dil), oge_sayfasi(dil, tur, oge))
    for adres, icerik in TS.sayfalar(dil):
        yaz(adres, icerik)
    for d in sorted(kok.rglob('*'), reverse=True):
        if d.is_dir() and d not in yazilan and not any(y.is_relative_to(d) for y in yazilan):
            shutil.rmtree(d)


URETIM = KOK / 'arac' / 'etkinlik_uretim.json'  # kâğıt özetleri: değişmeyen dosya yeniden çizilmez (git geçmişi şişmesin)


def main():
    import hashlib
    hedef = KOK / KLASOR
    hedef.mkdir(exist_ok=True)
    ozet = json.loads(URETIM.read_text()) if URETIM.exists() else {}
    yeni_ozet = {}
    gecici = pathlib.Path(tempfile.mkdtemp(prefix='etkinlik-'))
    isler, toplu, gecerli = [], [], set()
    for tur in TURLER:
        tk = hedef / tur['slug']
        svgler, paket_ozet = [], []
        gecerli.add(tk)
        gecerli.update(KOK / TS.yol('tr', y).strip('/') for y in TS.tur_icin(tur['slug']))  # taşınan yazılar
        for oge in tur['ogeler']:
            ok = tk / oge[0]
            gecerli.add(ok)
            ok.mkdir(parents=True, exist_ok=True)
            da = dosya_adi(tur, oge)
            icerik = kagit_uret(tur, oge)
            h = hashlib.sha1(icerik.encode()).hexdigest()[:16]
            anahtar = f'{tur["slug"]}/{oge[0]}/{da}'
            yeni_ozet[anahtar] = h
            svg = gecici / f'{tur["slug"]}-{oge[0]}.svg'
            svg.write_text(icerik, encoding='utf-8')
            if len(svgler) < PAKET:
                svgler.append(str(svg))
                paket_ozet.append(h)
            dosyalar = [ok / f'{da}.pdf', ok / f'{da}.png', ok / f'{da}-kucuk.jpg']
            if ozet.get(anahtar) != h or not all(d.exists() for d in dosyalar):
                isler.append({'svg': str(svg), 'pdf': str(dosyalar[0]), 'png': str(dosyalar[1]), 'jpg': str(dosyalar[2])})
            for eski in ok.iterdir():
                if eski.is_file() and eski.name != 'index.html' and eski not in dosyalar:
                    eski.unlink()
            (ok / 'index.html').write_text(oge_sayfasi('tr', tur, oge), encoding='utf-8')
        pk = f'{tur["slug"]}/paket'
        yeni_ozet[pk] = hashlib.sha1(''.join(paket_ozet).encode()).hexdigest()[:16]
        paket = tk / f'{tur["slug"]}-paket.pdf'
        if ozet.get(pk) != yeni_ozet[pk] or not paket.exists():
            toplu.append({'svgler': svgler, 'pdf': str(paket)})
        for eski in tk.iterdir():
            if eski.is_dir() and eski not in gecerli:
                shutil.rmtree(eski)
            elif eski.is_file() and eski.name not in ('index.html', paket.name):
                eski.unlink()
        (tk / 'index.html').write_text(tur_sayfasi('tr', tur), encoding='utf-8')
    for adres, icerik in TS.sayfalar('tr'):  # Ebeveynler'den taşınan yazılar (arac/tasinan.py)
        d = KOK / adres.strip('/')
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(icerik, encoding='utf-8')
        gecerli.add(d)
    for eski in hedef.iterdir():
        if eski.is_dir() and eski not in gecerli and eski.name != 'ara':
            shutil.rmtree(eski)
    (hedef / 'index.html').write_text(ana_sayfa('tr'), encoding='utf-8')
    for dil in ED.DILLER:
        diller_yaz(dil)
    (hedef / 'etkinlik.css').write_text(STIL.strip() + '\n', encoding='utf-8')
    (hedef / 'ara').mkdir(exist_ok=True)
    for dil in DILLER:
        (hedef / 'ara' / f'{dil}.json').write_text(json.dumps(ara_dizini(dil), ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    if isler or toplu:
        liste = gecici / 'isler.json'
        liste.write_text(json.dumps({'yazi': str(KOK / 'yazi'), 'isler': isler, 'toplu': toplu}), encoding='utf-8')
        subprocess.run(['node', str(KOK / 'arac' / 'etkinlik_ciz.js'), str(liste)], check=True)
        kucult([pathlib.Path(i['png']) for i in isler])
        pdf_kucult([pathlib.Path(i['pdf']) for i in isler] + [pathlib.Path(t['pdf']) for t in toplu])
    shutil.rmtree(gecici)
    URETIM.write_text(json.dumps(yeni_ozet, indent=0, sort_keys=True) + '\n', encoding='utf-8')
    # Özel günler bölümü de ortak üst çubuğu ve tür listesini kullanır: o da yenilenir.
    subprocess.run([sys.executable, str(KOK / 'arac' / 'ozel_gun.py')], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(KOK / 'arac' / 'sinif_paketi.py')], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(KOK / 'arac' / 'sanat.py')], check=True, stdout=subprocess.DEVNULL)
    # Ana sayfa ve veliler yazıları da sayfa sayısını ve tür listesini gösterir: onlar da yenilenir (site haritasını da yazarlar).
    subprocess.run([sys.executable, str(KOK / 'arac' / 'uret.py')], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(KOK / 'arac' / 'veliler.py')], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(KOK / 'arac' / 'sayfa_404.py')], check=True, stdout=subprocess.DEVNULL)
    print(f'{sum(len(t["ogeler"]) for t in TURLER)} etkinlik, {len(TURLER)} tür; {len(isler)} kâğıt yeniden çizildi')
    import etkinlik_qa
    EKSIK.extend(OG.eksikler())
    sys.exit(etkinlik_qa.denetle(TURLER, UYARILAR, dosya_adi, kok_yol, DILLER, EKSIK))


if __name__ == '__main__':
    main()
