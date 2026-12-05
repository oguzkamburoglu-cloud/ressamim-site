"""Günlük parti 1 (5 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim2  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-05'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


PARTI = {
    'hayvan-boyama': [
        _b('aslan', 'Aslan', 'Aslanı boya. Yelesi turuncu olsun mu?', 'Kocaman yeleli, gülümseyen bir aslan.'),
        _b('ayi', 'Ayı', 'Ayıcığı boya.', 'Oturan, tombul bir ayıcık.'),
        _b('kurbaga', 'Kurbağa', 'Kurbağayı boya. Yeşil mi olsun?', 'İri gözlü, gülen bir kurbağa.'),
        _b('zurafa', 'Zürafa', 'Zürafayı boya. Beneklerini unutma!', 'Uzun boyunlu, benekli bir zürafa.'),
        _b('domuz', 'Domuz', 'Domuzcuğu boya. Pembe olsun mu?', 'Kocaman burunlu bir domuzcuk.'),
        _b('maymun', 'Maymun', 'Maymunu boya.', 'Büyük kulaklı, şakacı bir maymun.'),
        _b('salyangoz', 'Salyangoz', 'Salyangozu boya. Kabuğu ne renk?', 'Sarmal kabuklu, yavaş bir salyangoz.'),
        _b('kus', 'Kuş', 'Kuşu boya. Dalda oturuyor.', 'Dalda oturan tombul bir kuş.'),
        _b('inek', 'İnek', 'İneği boya. Lekeleri var!', 'Lekeli, boynuzlu bir inek.'),
        _b('fare', 'Fare', 'Fareyi boya. Kulakları çok büyük!', 'Kocaman kulaklı, bıyıklı bir fare.'),
    ],
    'kis-boyama': [
        _b('kizak', 'Kızak', 'Kızağı boya. Kara hazır!', 'Karda kaymaya hazır bir kızak.'),
        _b('bere', 'Bere', 'Bereyi boya. Bir desen yap.', 'Ponponlu, desenli bir bere.'),
        _b('sicak-kakao', 'Sıcak kakao', 'Bardağı boya. İçinde sıcak kakao var.', 'Lokumlu, buharı tüten bir kakao bardağı.'),
        _b('kutup-ayisi', 'Kutup ayısı', 'Kutup ayısını boya.', 'Buzda yürüyen bir kutup ayısı.'),
        _b('kar-kuresi', 'Kar küresi', 'Kar küresini boya. İçinde bir ağaç var.', 'İçinde çam ağacı olan bir kar küresi.'),
        _b('hediye', 'Hediye kutusu', 'Hediye kutusunu boya. Fiyonk ne renk?', 'Kurdeleli, fiyonklu bir hediye kutusu.'),
        _b('karli-ev', 'Karlı ev', 'Evi boya. Çatısında kar var.', 'Çatısı karla kaplı, bacası tüten bir ev.'),
        _b('paten', 'Buz pateni', 'Pateni boya.', 'Bağcıklı bir buz pateni.'),
        _b('iglo', 'İglo', 'İgloyu boya. Buzdan bir ev!', 'Buz bloklarından yapılmış bir iglo.'),
        _b('karli-cam', 'Karlı çam', 'Çam ağacını boya. Kar yağıyor.', 'Dallarında kar olan bir çam ağacı.'),
    ],
    'tasit-boyama': [
        _b('bisiklet', 'Bisiklet', 'Bisikleti boya.', 'İki tekerlekli bir bisiklet.'),
        _b('helikopter', 'Helikopter', 'Helikopteri boya. Pervaneleri dönüyor!', 'Büyük camlı bir helikopter.'),
        _b('itfaiye', 'İtfaiye aracı', 'İtfaiye aracını boya. Kırmızı olsun mu?', 'Merdivenli ve hortumlu bir itfaiye aracı.'),
        _b('kamyon', 'Kamyon', 'Kamyonu boya.', 'Kasalı, altı tekerli bir kamyon.'),
        _b('traktor', 'Traktör', 'Traktörü boya. Tarlaya gidiyor.', 'Büyük arka tekerli bir traktör.'),
        _b('motosiklet', 'Motosiklet', 'Motosikleti boya.', 'Farlı, iki tekerli bir motosiklet.'),
        _b('denizalti', 'Denizaltı', 'Denizaltıyı boya. Denizin altında!', 'Yuvarlak pencereli bir denizaltı.'),
        _b('sicak-hava-balonu', 'Sıcak hava balonu', 'Balonu boya. Gökyüzünde uçuyor.', 'Sepetli, çizgili bir sıcak hava balonu.'),
        _b('vapur', 'Vapur', 'Vapuru boya. Denizi de boya.', 'Bacalı, pencereli bir vapur.'),
        _b('kepce', 'Kepçe', 'Kepçeyi boya. Kazmaya hazır!', 'Paletli, kollu bir iş makinesi.'),
    ],
    'meyve-sebze-boyama': [
        _b('muz', 'Muz', 'Muzları boya. Sarı olsun!', 'İki muz.'),
        _b('uzum', 'Üzüm', 'Üzümü boya. Mor mu, yeşil mi?', 'Yapraklı bir salkım üzüm.'),
        _b('ananas', 'Ananas', 'Ananası boya.', 'Yapraklı, desenli bir ananas.'),
        _b('portakal', 'Portakal', 'Portakalı boya. Bir dilim de var.', 'Yapraklı bir portakal ve dilimi.'),
        _b('limon', 'Limon', 'Limonu boya. Sarı ve ekşi!', 'Yapraklı bir limon ve dilimi.'),
        _b('domates', 'Domates', 'Domatesi boya.', 'Saplı, yuvarlak bir domates.'),
        _b('mantar', 'Mantar', 'Mantarı boya. Benekli şapkası var.', 'Benekli şapkalı, gülen bir mantar.'),
        _b('patlican', 'Patlıcan', 'Patlıcanı boya. Mor olsun mu?', 'Saplı bir patlıcan.'),
        _b('misir', 'Mısır', 'Mısırı boya. Taneleri sarı.', 'Yapraklı bir mısır koçanı.'),
        _b('brokoli', 'Brokoli', 'Brokoliyi boya. Küçük bir ağaç gibi!', 'Ağaç gibi görünen bir brokoli.'),
    ],
    'dinozor-boyama': [
        _b('ucan-dinozor', 'Uçan dinozor', 'Uçan dinozoru boya. Kanatları kocaman!', 'Kanatlarını açmış, tepeli bir uçan dinozor.'),
        _b('tepeli-dinozor', 'Tepeli dinozor', 'Tepeli dinozoru boya.', 'Başında uzun bir tepe olan dinozor.'),
        _b('zirhli-dinozor', 'Zırhlı dinozor', 'Zırhlı dinozoru boya. Kuyruğu topuz gibi!', 'Sırtı zırhlı, kuyruğu topuzlu bir dinozor.'),
        _b('deniz-dinozoru', 'Deniz dinozoru', 'Deniz dinozorunu boya. Denizde yüzüyor.', 'Uzun boyunlu, yüzgeçli bir deniz dinozoru.'),
        _b('dinozor-yavrusu', 'Dinozor yavrusu', 'Yavru dinozoru boya.', 'Kocaman gözlü, sevimli bir yavru dinozor.'),
        _b('yanardag', 'Yanardağ', 'Yanardağı boya. Lav turuncu!', 'Dumanı tüten bir yanardağ.'),
        _b('dinozor-yuvasi', 'Dinozor yuvası', 'Yuvayı ve yumurtaları boya.', 'Yuvada üç yumurta ve yeni çıkan bir yavru.'),
        _b('fosil', 'Fosil', 'Fosili boya. Taşın içinde saklanmış!', 'Taşın içinde sarmal bir fosil.'),
        _b('dinozor-ve-palmiye', 'Dinozor ve palmiye', 'Dinozoru ve palmiyeyi boya.', 'Palmiyenin yanında uzun boyunlu bir dinozor.'),
        _b('gulen-dinozor', 'Gülen dinozor', 'Gülen dinozoru boya.', 'Ayakta duran, gülümseyen bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('gul', 'Gül', 'Gülü boya.', 'Yapraklı, saplı bir gül.'),
        _b('nergis', 'Nergis', 'Nergisi boya. Ortası sarı.', 'Altı yapraklı bir nergis.'),
        _b('kardelen', 'Kardelen', 'Kardeleni boya. Karda açan çiçek!', 'Başı eğik iki kardelen.'),
        _b('gelincik', 'Gelincik', 'Gelinciği boya. Kırmızı olsun mu?', 'Dört yapraklı bir gelincik ve tomurcuğu.'),
        _b('nilufer', 'Nilüfer', 'Nilüferi boya. Suyun üstünde!', 'Yaprağının üstünde açmış bir nilüfer.'),
        _b('kaktus', 'Kaktüs', 'Kaktüsü boya. Çiçek açmış!', 'Saksıda çiçekli bir kaktüs.'),
        _b('buket', 'Çiçek buketi', 'Buketi boya.', 'Kurdeleli, üç çiçekli bir buket.'),
        _b('can-cicegi', 'Çan çiçeği', 'Çan çiçeklerini boya.', 'Sapında üç çan çiçeği.'),
        _b('menekse', 'Menekşe', 'Menekşeyi boya. Mor olsun mu?', 'Kalp yapraklı bir menekşe.'),
        _b('cicekli-dal', 'Çiçekli dal', 'Çiçekli dalı boya.', 'Beş çiçekli bir bahar dalı.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 6) % 3],
         ('mandala', (i, 1 if i < 9 else 2 if i < 13 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 9 else 1 if i < 13 else 2])
        for i in range(6, 16)
    ],
    'noktalari-birlestir': [
        ('bere', 'Bere', '1’den 12’ye kadar noktaları birleştir.', ('noktalar_oto', ('bere', 12, [0, 2, 3], [1, 4])), '12 nokta: ponponlu bir bere.'),
        ('hediye', 'Hediye kutusu', '1’den 14’e kadar noktaları birleştir.', ('noktalar_oto', ('hediye', 14, [0, 2, 4], [1, 3])), '14 nokta: fiyonklu bir hediye.'),
        ('mantar', 'Mantar', '1’den 16’ya kadar noktaları birleştir.', ('noktalar_oto', ('mantar', 16, [1, 2], [3, 4])), '16 nokta: benekli bir mantar.'),
        ('domuz', 'Domuzcuk', '1’den 18’e kadar noktaları birleştir.', ('noktalar_oto', ('domuz', 18, [0, 1], [2, 3, 4])), '18 nokta: kulaklı bir domuzcuk.'),
        ('kurbaga', 'Kurbağa', '1’den 18’e kadar noktaları birleştir.', ('noktalar_oto', ('kurbaga', 18, [0, 1, 2, 5], [3, 4, 6])), '18 nokta: iri gözlü bir kurbağa.'),
        ('fare', 'Fare', '1’den 20’ye kadar noktaları birleştir.', ('noktalar_oto', ('fare', 20, [0, 2], [1, 3, 4, 5])), '20 nokta: büyük kulaklı bir fare.'),
        ('ayi', 'Ayıcık', '1’den 22’ye kadar noktaları birleştir.', ('noktalar_oto', ('ayi', 22, [0, 1, 3, 4, 6], [2, 5])), '22 nokta: oturan bir ayıcık.'),
        ('kaktus', 'Kaktüs', '1’den 22’ye kadar noktaları birleştir.', ('noktalar_oto', ('kaktus', 22, [0, 1, 2, 3, 5], [4])), '22 nokta: saksıda bir kaktüs.'),
        ('penguen', 'Penguen', '1’den 24’e kadar noktaları birleştir.', ('noktalar_oto', ('penguen', 24, [0, 1, 3, 5], [2, 4])), '24 nokta: bereli bir penguen.'),
        ('dinozor-yavrusu', 'Dinozor yavrusu', '1’den 25’e kadar noktaları birleştir.', ('noktalar_oto', ('dinozor-yavrusu', 25, [0, 1, 3, 4, 5, 7], [2, 6])), '25 nokta: yavru bir dinozor.'),
    ],
    'sayilarla-boyama': [
        ('domates', 'Domates', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('domates', [1, 4, None, None])), '2 renk: en kolay sayfa.'),
        ('mantar', 'Mantar', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('mantar', [None, 2, 1, None, None])), '2 renk: benekli mantar.'),
        ('hediye', 'Hediye kutusu', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('hediye', [3, 1, 3, 1, 1])), '2 renk: kurdeleli kutu.'),
        ('aslan', 'Aslan', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('aslan', [5, 2, 2, None, None])), '2 renk: yeleli aslan.'),
        ('kurbaga', 'Kurbağa', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('kurbaga', [4, 4, None, None, 8, 4, 2])), '3 renk: gülen kurbağa.'),
        ('ayi', 'Ayıcık', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('ayi', [7, 7, 2, 7, 7, 2, 7])), '2 renk: oturan ayıcık.'),
        ('kaktus', 'Kaktüs', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('kaktus', [8, 4, 4, 4, None, 5])), '3 renk: saksıda kaktüs.'),
        ('sicak-kakao', 'Sıcak kakao', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('sicak-kakao', [None, 1, 1, 7, 8, 8])), '3 renk: kakao bardağı.'),
        ('itfaiye', 'İtfaiye aracı', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('itfaiye', [1, 2, 1, 9, None, 2])), '3 renk: itfaiye aracı.'),
        ('kar-kuresi', 'Kar küresi', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('kar-kuresi', [9, 4, None, None, 6, 2])), '4 renk: kar küresi.'),
    ],
    'labirent': [
        ('maymun-muza', 'Maymun muza', 'Maymunu muza götür.', ('labirent', ('maymun', 'muz', 7, 8, 31)), 'Kolay: 7×8 kare.'),
        ('kurbaga-nilufere', 'Kurbağa nilüfere', 'Kurbağayı nilüfere götür.', ('labirent', ('kurbaga', 'nilufer', 7, 8, 32)), 'Kolay: 7×8 kare.'),
        ('salyangoz-mantara', 'Salyangoz mantara', 'Salyangozu mantara götür.', ('labirent', ('salyangoz', 'mantar', 9, 10, 33)), 'Kolay: 9×10 kare.'),
        ('fare-misira', 'Fare mısıra', 'Fareyi mısıra götür.', ('labirent', ('fare', 'misir', 9, 10, 34)), 'Orta: 9×10 kare.'),
        ('ayi-uzume', 'Ayı üzüme', 'Ayıyı üzüme götür.', ('labirent', ('ayi', 'uzum', 11, 12, 35)), 'Orta: 11×12 kare.'),
        ('bisiklet-eve', 'Bisiklet eve', 'Bisikleti eve götür.', ('labirent', ('bisiklet', 'ev', 11, 12, 36)), 'Orta: 11×12 kare.'),
        ('kutup-ayisi-igloya', 'Kutup ayısı igloya', 'Kutup ayısını igloya götür.', ('labirent', ('kutup-ayisi', 'iglo', 13, 14, 37)), 'Zor: 13×14 kare.'),
        ('itfaiye-eve', 'İtfaiye karlı eve', 'İtfaiye aracını karlı eve götür.', ('labirent', ('itfaiye', 'karli-ev', 14, 15, 38)), 'Zor: 14×15 kare.'),
        ('dinozor-yuvaya', 'Dinozor yuvaya', 'Yavru dinozoru yuvasına götür.', ('labirent', ('dinozor-yavrusu', 'dinozor-yuvasi', 16, 17, 39)), 'En zor: 16×17 kare.'),
        ('denizalti-baliga', 'Denizaltı balığa', 'Denizaltıyı balığa götür.', ('labirent', ('denizalti', 'balik', 18, 19, 40)), 'En zor: 18×19 kare.'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('aslan', 'Aslan', 'Aslanın', 'Yele, kulak ve bıyık.'),
            ('ayi', 'Ayıcık', 'Ayıcığın', 'Kulak, kol ve ayak.'),
            ('kurbaga', 'Kurbağa', 'Kurbağanın', 'Göz ve bacak.'),
            ('domuz', 'Domuzcuk', 'Domuzcuğun', 'Kulak ve burun.'),
            ('maymun', 'Maymun', 'Maymunun', 'Kulak ve yüz.'),
            ('fare', 'Fare', 'Farenin', 'Büyük kulaklar ve bıyık.'),
            ('bere', 'Bere', 'Berenin', 'Desen ve kenar çizgileri.'),
            ('hediye', 'Hediye kutusu', 'Kutunun', 'Kurdele ve fiyonk.'),
            ('sicak-hava-balonu', 'Sıcak hava balonu', 'Balonun', 'Balon ve sepet.'),
            ('mantar', 'Mantar', 'Mantarın', 'Şapka ve benekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('aslan', 'Aslan', '5 adımda aslan.'), ('ayi', 'Ayıcık', '6 adımda ayıcık.'),
            ('kurbaga', 'Kurbağa', '6 adımda kurbağa.'), ('domuz', 'Domuzcuk', '5 adımda domuzcuk.'),
            ('maymun', 'Maymun', '5 adımda maymun.'), ('fare', 'Fare', '5 adımda fare.'),
            ('salyangoz', 'Salyangoz', '5 adımda salyangoz.'), ('dinozor-yavrusu', 'Dinozor yavrusu', '6 adımda yavru dinozor.'),
            ('kaktus', 'Kaktüs', '6 adımda kaktüs.'), ('bisiklet', 'Bisiklet', '5 adımda bisiklet.'),
        ]
    ],
}
