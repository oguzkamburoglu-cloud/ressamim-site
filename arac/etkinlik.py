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
import pathlib
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import etkinlik_sayfa as S  # noqa: E402
import etkinlik_parti2  # noqa: E402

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


PARTILER = [etkinlik_parti2]
for _parti in PARTILER:
    for _tur in TURLER:
        _tur['ogeler'] = _tur['ogeler'] + _parti.PARTI.get(_tur['slug'], [])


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
    return S.kagit(oge_basligi(tur, oge), oge[2], icerik, tur['yas'])


# ---------------- HTML ----------------

STIL = """
  :root { --kagit:#FAF6EE; --metin:#3A3936; --soluk:#7C7A76; --cizgi:#E3DCCF; --vurgu:#6E9BC5; --sicak:#C8553D; }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--kagit); color:var(--metin); font:17px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  main { max-width: 860px; margin: 0 auto; padding: 28px 16px 64px; }
  h1 { font-size: 1.8rem; line-height:1.25; margin: 10px 0 8px; }
  h2 { font-size: 1.25rem; margin: 34px 0 10px; }
  h3 { font-size: 1.02rem; margin: 8px 0 2px; }
  p, li { margin: 0 0 10px; }
  a { color: var(--vurgu); }
  .yol { font-size:.9rem; color:var(--soluk); }
  .yol a { color:var(--soluk); }
  .yol a:first-child { font-weight:700; color:var(--sicak); text-decoration:none; }
  .dugme { display:inline-block; background:var(--sicak); color:#fff; font-weight:700; text-decoration:none; padding:11px 20px; border-radius:999px; margin:6px 8px 4px 0; border:0; font-size:1rem; cursor:pointer; font-family:inherit; }
  .dugme.ikinci { background:#fff; color:var(--sicak); box-shadow: inset 0 0 0 2px var(--sicak); }
  .dugme.ince { padding:7px 14px; font-size:.9rem; }
  .not { color:var(--soluk); font-size:.92rem; }
  .ust { display:grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap:28px; align-items:start; }
  .kagit { width:100%; height:auto; background:#fff; border:1px solid var(--cizgi); border-radius:10px; box-shadow:0 6px 24px rgba(60,50,30,.08); display:block; }
  .izgara { display:grid; grid-template-columns: repeat(auto-fill, minmax(170px,1fr)); gap:18px; padding:0; list-style:none; margin:0; }
  .izgara li { margin:0; }
  .izgara a.kart { display:block; text-decoration:none; color:inherit; }
  .izgara img { width:100%; height:auto; background:#fff; border:1px solid var(--cizgi); border-radius:8px; display:block; }
  .izgara h3 { margin:8px 0 0; font-size:.98rem; }
  .izgara p { margin:0; font-size:.88rem; color:var(--soluk); }
  .uygulama { background:#fff; border:1px solid var(--cizgi); border-radius:14px; padding:18px 20px; margin:34px 0 0; display:flex; gap:16px; align-items:center; }
  .uygulama img { width:72px; height:72px; border-radius:16px; flex:none; }
  .uygulama p { margin:0 0 6px; }
  .etiket { display:inline-block; background:#fff; border:1px solid var(--cizgi); border-radius:999px; padding:2px 10px; font-size:.85rem; margin:0 6px 6px 0; color:var(--metin); text-decoration:none; }
  hr { border:0; border-top:1px solid var(--cizgi); margin:40px 0 20px; }
  @media (max-width: 640px) { .ust { grid-template-columns: 1fr; } .uygulama { flex-direction:column; align-items:flex-start; } }
  @media print {
    @page { size: A4; margin: 0; }
    body { background:#fff; }
    body * { visibility:hidden; }
    .yazdir, .yazdir * { visibility:visible; }
    .yazdir { position:fixed; left:0; top:0; width:210mm; height:297mm; border:0; box-shadow:none; border-radius:0; }
  }
"""


def bas(baslik, aciklama, adres, resim, jsonld, tur='website'):
    e = html.escape
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)} · Ressamım</title>
<meta name="description" content="{e(aciklama)}">
<link rel="canonical" href="{adres}">
<link rel="icon" href="/simge.png">
<meta property="og:type" content="{tur}"><meta property="og:site_name" content="Ressamım"><meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(aciklama)}"><meta property="og:url" content="{adres}"><meta property="og:image" content="{resim}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/{KLASOR}/etkinlik.css">
{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body>
<main>
"""


def yol_izi(parcalar):
    """[(ad, adres|None)] → görünür yol izi ve BreadcrumbList."""
    gor = ' › '.join(f'<a href="{a}">{html.escape(ad)}</a>' if a else html.escape(ad) for ad, a in parcalar)
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': ad, **({'item': SITE + a} if a else {})}
        for i, (ad, a) in enumerate(parcalar)]}
    return f'<p class="yol">{gor}</p>', ld


UYGULAMA = f"""<aside class="uygulama"><img src="/simge.png" alt="Ressamım uygulama simgesi" width="72" height="72" loading="lazy"><div>
<p><b>Kâğıtta bitti mi? Ekranda devam!</b> Ressamım uygulamasında Çizim Öğretmeni hayvanları, taşıtları, çiçekleri ve daha fazlasını adım adım, sesli anlatır. 4–12 yaş, reklamsız.</p>
<a class="dugme ince" href="{APP_STORE}">App Store'dan indir</a> <span class="not">Google Play çok yakında</span>
</div></aside>"""

SON = """<hr>
<p class="not">Bütün çizimler Ressamım için özgün olarak hazırlandı. Evde, sınıfta ve atölyede ücretsiz çoğaltıp kullanabilirsiniz; satmayın ve başka sitede kendi ürününüz gibi yayımlamayın. · <a href="/">Ana sayfa</a> · <a href="/boyama-sayfalari/">Bütün etkinlikler</a> · <a href="/veliler/yazdirilabilir-cizim-sayfalari/">Yazdırılabilir çizim sayfaları</a> · <a href="/gizlilik/">Gizlilik Politikası</a></p>
</main>
</body>
</html>
"""


def kok_yol(tur=None, oge=None):
    y = f'/{KLASOR}/'
    if tur:
        y += f'{tur["slug"]}/'
    if oge:
        y += f'{oge[0]}/'
    return y


def oge_sayfasi(tur, oge) -> str:
    e = html.escape
    adres = SITE + kok_yol(tur, oge)
    da = dosya_adi(tur, oge)
    h1 = sayfa_h1(tur, oge)
    aciklama = (f'{h1}: ücretsiz çıktı al. {oge[4]} {tur["yas"].capitalize()} için tek sayfa A4; PDF ya da PNG olarak '
                f'indir, yazdır.')
    yi, yld = yol_izi([('Ressamım', '/'), ('Boyama sayfaları', kok_yol()), (tur['ad'], kok_yol(tur)), (oge[1], None)])
    ld = {'@context': 'https://schema.org', '@type': 'ImageObject', 'name': h1, 'description': aciklama,
          'contentUrl': f'{adres}{da}.png', 'thumbnailUrl': f'{adres}{da}-kucuk.jpg', 'inLanguage': 'tr',
          'isAccessibleForFree': True, 'creator': {'@type': 'Organization', 'name': 'Ressamım', 'url': SITE + '/'},
          'copyrightNotice': 'Ressamım', 'license': SITE + kok_yol(), 'acquireLicensePage': SITE + kok_yol()}
    digerleri = [o for o in tur['ogeler'] if o[0] != oge[0]]
    kartlar = ''.join(
        f'<li><a class="kart" href="../{o[0]}/"><img src="../{o[0]}/{dosya_adi(tur, o)}-kucuk.jpg" width="397" height="561" '
        f'alt="{e(sayfa_h1(tur, o))} önizlemesi" loading="lazy"><h3>{e(o[1])}</h3><p>{e(o[4])}</p></a></li>'
        for o in digerleri)
    turler = ''.join(f'<a class="etiket" href="{kok_yol(t)}">{e(t["ad"])}</a>' for t in TURLER if t is not tur)
    return (bas(h1, aciklama, adres, f'{adres}{da}.png', [yld, ld], 'article') + yi + f"""
<div class="ust">
<div><img class="kagit yazdir" src="{da}.png" width="1240" height="1754" alt="{e(h1)}: yazdırılabilir A4 sayfa"></div>
<div>
<h1>{e(h1)}</h1>
<p>{e(oge[4])} {e(tur['giris'].split('.')[0])}.</p>
<p><a class="dugme" href="{da}.pdf" download>PDF indir (A4)</a><a class="dugme ikinci" href="{da}.png" download>PNG indir</a></p>
<p><button class="dugme ikinci ince" type="button" onclick="window.print()">Hemen yazdır</button></p>
<p class="not">Ücretsiz, kayıt gerekmez · {e(tur['yas'])} · Tek sayfa A4, siyah beyaz yazıcıda da çalışır.</p>
<h2 style="margin-top:22px">Veliler ve öğretmenler için</h2>
<p>{e(tur['ipucu'])}</p>
<p><a href="{kok_yol(tur)}{tur['slug']}-paket.pdf" download>{min(PAKET, len(tur['ogeler']))} {e(tur['ad'].lower())} sayfasını tek PDF olarak indir</a></p>
</div>
</div>
{UYGULAMA}
<h2>Başka {e(tur['ad'].lower())} sayfaları</h2>
<ul class="izgara">{kartlar}</ul>
<h2>Diğer etkinlikler</h2>
<p>{turler}</p>
""" + SON)


SSS = [
    ('Sayfalar ücretsiz mi?', 'Evet. Hepsi ücretsizdir; indirmek için kayıt, e-posta ya da uygulama gerekmez.'),
    ('Nasıl çıktı alırım?', 'Sayfayı açıp "PDF indir"e basın ve yazıcıdan A4 olarak yazdırın. Telefondan da '
                             'yazdırabilirsiniz: PDF açılınca paylaş menüsünde "Yazdır"ı seçin.'),
    ('Siyah beyaz yazıcıda çalışır mı?', 'Evet. Bütün sayfalar siyah beyaz için hazırlandı. Yalnızca sayılarla '
                                          'boyamadaki renk kutusu renklidir; siyah beyaz yazdırırsanız renk adları altında yazar.'),
    ('Okulda ya da atölyede kullanabilir miyim?', 'Evet, sınıfta ve atölyede çoğaltıp kullanabilirsiniz. Satmayın ve '
                                                   'başka sitede kendi ürününüz gibi yayımlamayın.'),
    ('Çizimler nereden geliyor?', 'Hepsi Ressamım için özgün olarak çizildi. Çizgi film ya da marka karakteri yoktur.'),
]


def sss_html_ld():
    h = ''.join(f'<p><b>{html.escape(s)}</b><br>{html.escape(c)}</p>' for s, c in SSS)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': s, 'acceptedAnswer': {'@type': 'Answer', 'text': c}} for s, c in SSS]}
    return h, ld


def tur_sayfasi(tur) -> str:
    e = html.escape
    adres = SITE + kok_yol(tur)
    ilk = tur['ogeler'][0]
    yi, yld = yol_izi([('Ressamım', '/'), ('Boyama sayfaları', kok_yol()), (tur['ad'], None)])
    sh, sld = sss_html_ld()
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': tur['h1'], 'description': tur['aciklama'],
          'url': adres, 'inLanguage': 'tr', 'hasPart': [
              {'@type': 'ImageObject', 'name': sayfa_h1(tur, o), 'url': adres + f'{o[0]}/',
               'contentUrl': adres + f'{o[0]}/{dosya_adi(tur, o)}.png'} for o in tur['ogeler']]}
    kartlar = ''.join(
        f'<li><a class="kart" href="{o[0]}/"><img src="{o[0]}/{dosya_adi(tur, o)}-kucuk.jpg" width="397" height="561" '
        f'alt="{e(sayfa_h1(tur, o))} önizlemesi" loading="lazy"><h3>{i}. {e(o[1])}</h3><p>{e(o[4])}</p></a>'
        f'<a class="dugme ince" href="{o[0]}/{dosya_adi(tur, o)}.pdf" download>PDF</a></li>'
        for i, o in enumerate(tur['ogeler'], 1))
    turler = ''.join(f'<a class="etiket" href="{kok_yol(t)}">{e(t["ad"])}</a>' for t in TURLER if t is not tur)
    return (bas(tur['h1'], tur['aciklama'], adres, adres + f'{ilk[0]}/{dosya_adi(tur, ilk)}.png', [yld, ld, sld])
            + yi + f"""
<h1>{e(tur['h1'])}</h1>
<p>{e(tur['giris'])} Bir sayfaya tıklayın, PDF ya da PNG olarak indirin.</p>
<p><a class="dugme" href="{tur['slug']}-paket.pdf" download>İlk {min(PAKET, len(tur['ogeler']))} sayfayı tek PDF olarak indir</a></p>
<p class="not">Ücretsiz, kayıt gerekmez · {e(tur['yas'])} · A4</p>
<ul class="izgara">{kartlar}</ul>
<h2>Nasıl kullanılır?</h2>
<p>{e(tur['ipucu'])}</p>
{UYGULAMA}
<h2>Diğer etkinlikler</h2>
<p>{turler}</p>
<h2>Sık sorulanlar</h2>
{sh}
""" + SON)


def ana_sayfa() -> str:
    e = html.escape
    adres = SITE + kok_yol()
    baslik = 'Boyama sayfaları ve çocuk etkinlikleri: ücretsiz çıktı al'
    toplam = sum(len(t['ogeler']) for t in TURLER)
    aciklama = (f'Çocuklar için {toplam} ücretsiz yazdırılabilir sayfa: hayvan, kış, taşıt, meyve, dinozor ve çiçek '
                'boyama, mandala, noktaları birleştir, sayılarla boyama, labirent, simetri ve adım adım çizim. A4 PDF.')
    yi, yld = yol_izi([('Ressamım', '/'), ('Boyama sayfaları', None)])
    sh, sld = sss_html_ld()
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': baslik, 'description': aciklama,
          'url': adres, 'inLanguage': 'tr',
          'hasPart': [{'@type': 'CollectionPage', 'name': t['h1'], 'url': SITE + kok_yol(t)} for t in TURLER]}
    boyama = [t for t in TURLER if t['slug'].endswith('boyama') and t['slug'] != 'sayilarla-boyama']
    bulmaca = [t for t in TURLER if t not in boyama]

    def kart(t):
        o = t['ogeler'][0]
        return (f'<li><a class="kart" href="{t["slug"]}/"><img src="{t["slug"]}/{o[0]}/{dosya_adi(t, o)}-kucuk.jpg" '
                f'width="397" height="561" alt="{e(t["ad"])} sayfaları önizlemesi" loading="lazy">'
                f'<h3>{e(t["ad"])}</h3><p>{len(t["ogeler"])} sayfa · {e(t["yas"])}</p></a></li>')
    return (bas(baslik, aciklama, adres, adres + 'hayvan-boyama/kedi/kedi-boyama-sayfasi.png', [yld, ld, sld])
            + yi + f"""
<h1>{e(baslik)}</h1>
<p>Evde, sınıfta ya da yolculukta: {toplam} ücretsiz sayfa. Hepsi tek sayfa A4, kalın çizgili ve siyah beyaz yazıcıya uygun. Bütün çizimler Ressamım için özgün olarak çizildi.</p>
<h2>Boyama sayfaları</h2>
<ul class="izgara">{''.join(kart(t) for t in boyama)}</ul>
<h2>Bulmaca ve çizim etkinlikleri</h2>
<p>Boyamaktan fazlası: sayı, dikkat ve çizim çalışması.</p>
<ul class="izgara">{''.join(kart(t) for t in bulmaca)}</ul>
<h2>Hangi etkinlik hangi yaşa?</h2>
<ul>
<li><b>3–5 yaş:</b> hayvan, meyve ve taşıt boyama, ilk iki labirent, yıldız ve ev noktaları, balon sayılarla boyama.</li>
<li><b>5–7 yaş:</b> dinozor ve çiçek boyama, kolay mandalalar, 20’ye kadar noktaları birleştir, adım adım çizim.</li>
<li><b>7–12 yaş:</b> ayrıntılı mandalalar, zor labirentler, simetri tamamlama.</li>
</ul>
<p>Çizim şablonları da arıyorsanız: <a href="/veliler/yazdirilabilir-cizim-sayfalari/">haftalık çizim planı, çizgi roman sayfası ve 8 şablon daha</a>.</p>
{UYGULAMA}
<h2>Sık sorulanlar</h2>
{sh}
""" + SON)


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
            (ok / 'index.html').write_text(oge_sayfasi(tur, oge), encoding='utf-8')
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
        (tk / 'index.html').write_text(tur_sayfasi(tur), encoding='utf-8')
    for eski in hedef.iterdir():
        if eski.is_dir() and eski not in gecerli:
            shutil.rmtree(eski)
    (hedef / 'index.html').write_text(ana_sayfa(), encoding='utf-8')
    (hedef / 'etkinlik.css').write_text(STIL.strip() + '\n', encoding='utf-8')
    if isler or toplu:
        liste = gecici / 'isler.json'
        liste.write_text(json.dumps({'yazi': str(KOK / 'yazi'), 'isler': isler, 'toplu': toplu}), encoding='utf-8')
        subprocess.run(['node', str(KOK / 'arac' / 'etkinlik_ciz.js'), str(liste)], check=True)
        kucult([pathlib.Path(i['png']) for i in isler])
        pdf_kucult([pathlib.Path(i['pdf']) for i in isler] + [pathlib.Path(t['pdf']) for t in toplu])
    shutil.rmtree(gecici)
    URETIM.write_text(json.dumps(yeni_ozet, indent=0, sort_keys=True) + '\n', encoding='utf-8')
    subprocess.run([sys.executable, str(KOK / 'arac' / 'site_haritasi.py')], check=True)
    print(f'{sum(len(t["ogeler"]) for t in TURLER)} etkinlik, {len(TURLER)} tür; {len(isler)} kâğıt yeniden çizildi')
    import etkinlik_qa
    sys.exit(etkinlik_qa.denetle(TURLER, UYARILAR, dosya_adi, kok_yol))


if __name__ == '__main__':
    main()
