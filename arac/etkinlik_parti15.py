"""Günlük parti 14 (18 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim15  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-18'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


MANDALA_TOHUM = {138: 1138}

PARTI = {
    'hayvan-boyama': [
        _b('koc', 'Koç', 'Koçu boya. Boynuzları kıvrık!', 'Kıvrık boynuzlu, yünlü bir koç.'),
        _b('kelaynak', 'Kelaynak', 'Kelaynağı boya. Gagası kıvrık!', 'Kayada duran, kıvrık gagalı bir kelaynak.'),
        _b('balikcil', 'Balıkçıl', 'Balıkçılı boya. Tek ayak üstünde!', 'Suda tek ayak üstünde duran bir balıkçıl.'),
        _b('orangutan', 'Orangutan', 'Orangutanı boya. Daldan sarkıyor!', 'Uzun kollarıyla daldan sarkan bir orangutan.'),
        _b('ari-kusu', 'Arıkuşu', 'Arıkuşunu boya. Gagasında arı var!', 'Dalda, gagasında arıyla uzun kuyruklu bir kuş.'),
        _b('jaguar', 'Jaguar', 'Jaguarı boya. Benekleri var!', 'Benekli, uzun kuyruklu bir jaguar.'),
        _b('buzagi', 'Buzağı', 'Buzağıyı boya. Boynunda çan var!', 'Lekeli, boynunda çanı olan bir buzağı.'),
        _b('tay', 'Tay', 'Tayı boya. Bacakları upuzun!', 'Uzun bacaklı, yeleli bir tay.'),
        _b('kus-yuvasi', 'Kuş yuvası', 'Yuvayı boya. İçinde yumurtalar var!', 'Dalda yumurtalı bir yuva ve anne kuş.'),
        _b('kopek-yavrusu', 'Köpek yavrusu', 'Köpek yavrusunu boya. Topu yanında!', 'Topunun yanında yatan, sarkık kulaklı bir yavru köpek.'),
    ],
    'kis-boyama': [
        _b('penguen-yavrusu', 'Penguen yavrusu', 'Penguen yavrusunu boya. Tüyleri kabarık!', 'Buzda oturan, kabarık tüylü bir penguen yavrusu.'),
        _b('karda-cadir', 'Karda çadır', 'Çadırı boya. Kapısında fener var!', 'Karlı zeminde, fenerli bir kamp çadırı.'),
        _b('buz-heykeli', 'Buz heykeli', 'Buz heykelini boya. Bir kuğu!', 'Kaide üstünde kuğu biçiminde bir buz heykeli.'),
        _b('kayakci-cocuk', 'Kayakçı çocuk', 'Çocuğu boya. Yokuştan kayıyor!', 'Bereli, atkılı, yokuştan kayan bir çocuk.'),
        _b('atkili-zurafa', 'Atkılı zürafa', 'Zürafayı boya. Atkısı upuzun!', 'Kar yağarken atkı takmış bir zürafa.'),
        _b('karli-ambar', 'Karlı ambar', 'Ambarı boya. Çatısı karlı!', 'Çatısı karla kaplı bir çiftlik ambarı.'),
        _b('karli-salincak', 'Karlı salıncak', 'Salıncağı boya. Üstünde kar var!', 'Oturağında kar biriken bir salıncak.'),
        _b('teldeki-kuslar', 'Teldeki kuşlar', 'Kuşları boya. Telde yan yana!', 'Karlı telde yan yana oturan üç kuş.'),
        _b('kizakli-kedi', 'Kızaklı kedi', 'Kediyi boya. Atkısı uçuşuyor!', 'Kızakla kayan, atkılı bir kedi.'),
        _b('kardan-kirpi', 'Kardan kirpi', 'Kardan kirpiyi boya. Dikenleri var!', 'Kardan yapılmış, dikenli bir kirpi.'),
    ],
    'tasit-boyama': [
        _b('sut-kamyonu', 'Süt kamyonu', 'Kamyonu boya. Tankı inek desenli!', 'İnek desenli tankıyla bir süt kamyonu.'),
        _b('bisiklet-taksi', 'Bisiklet taksi', 'Bisiklet taksiyi boya. Tentesi var!', 'Arkasında tenteli koltuğu olan bir bisiklet taksi.'),
        _b('deniz-otobusu', 'Deniz otobüsü', 'Deniz otobüsünü boya. Penceresi çok!', 'Sıra sıra pencereli bir deniz otobüsü.'),
        _b('greyder', 'Greyder', 'Greyderi boya. Yolu düzeltiyor!', 'Ortasında bıçağı olan bir yol greyderi.'),
        _b('buharli-lokomotif', 'Buharlı lokomotif', 'Lokomotifi boya. Bacası duman çıkarıyor!', 'Bacasından duman çıkan buharlı bir lokomotif.'),
        _b('vincli-kamyon', 'Vinçli kamyon', 'Kamyonu boya. Vinci sandık kaldırıyor!', 'Vinciyle sandık kaldıran bir kamyon.'),
        _b('dondurma-teknesi', 'Dondurma teknesi', 'Tekneyi boya. Dondurma satıyor!', 'Çizgili tenteli, dondurma satan bir tekne.'),
        _b('posta-bisikleti', 'Posta bisikleti', 'Bisikleti boya. Mektup taşıyor!', 'Sepeti mektup dolu bir posta bisikleti.'),
        _b('romorklu-traktor', 'Römorklu traktör', 'Traktörü boya. Saman taşıyor!', 'Römorkunda saman balyaları olan bir traktör.'),
        _b('cam-tabanli-tekne', 'Cam tabanlı tekne', 'Tekneyi boya. Altında balıklar var!', 'Cam tabanından balıklar görünen bir tekne.'),
    ],
    'meyve-sebze-boyama': [
        _b('zeytin-agaci', 'Zeytin ağacı', 'Zeytin ağacını boya. Gövdesi kıvrık!', 'Kıvrık gövdeli, zeytinli bir ağaç.'),
        _b('dut-agaci', 'Dut ağacı', 'Dut ağacını boya. Dutlar olgun!', 'Dutları sarkan bir ağaç ve kasası.'),
        _b('kurtlu-elma', 'Kurtlu elma', 'Elmayı boya. İçinden kurt bakıyor!', 'Deliğinden şapkalı bir kurt bakan elma.'),
        _b('bostan-korkulugu', 'Bostan korkuluğu', 'Korkuluğu boya. Şapkası var!', 'Şapkalı, yamalı gömlekli bir bostan korkuluğu.'),
        _b('karpuz-tarlasi', 'Karpuz tarlası', 'Karpuzları boya. Çizgileri var!', 'Asmalarıyla çizgili karpuzlar.'),
        _b('patates-cuvali', 'Patates çuvalı', 'Çuvalı boya. Patatesler dökülmüş!', 'Etiketli bir çuval ve yanına dökülen patatesler.'),
        _b('portakal-dilimleri', 'Portakal dilimleri', 'Portakalları boya. Dilimleri sulu!', 'Tabakta bütün ve kesilmiş portakallar.'),
        _b('muz-agaci', 'Muz ağacı', 'Muz ağacını boya. Yaprakları kocaman!', 'Kocaman yapraklı, salkımlı bir muz ağacı.'),
        _b('havuc-demeti', 'Havuç demeti', 'Havuçları boya. Kurdeleyle bağlı!', 'Kurdeleyle bağlanmış üç havuç.'),
        _b('mantar-sepeti', 'Mantar sepeti', 'Sepeti boya. Mantar dolu!', 'Benekli mantarlarla dolu bir sepet.'),
    ],
    'dinozor-boyama': [
        _b('madenci-dinozor', 'Madenci dinozor', 'Dinozoru boya. Kazması var!', 'Fenerli baretiyle tünelde bir madenci dinozor.'),
        _b('pinpongcu-dinozor', 'Masa tenisçi dinozor', 'Dinozoru boya. Raketi var!', 'Masa başında raketli bir dinozor.'),
        _b('bowlingci-dinozor', 'Bowlingci dinozor', 'Dinozoru boya. Labutları devirecek!', 'Elinde bowling topuyla bir dinozor.'),
        _b('kunduraci-dinozor', 'Kunduracı dinozor', 'Dinozoru boya. Ayakkabı yapıyor!', 'Tezgâhta çekiçle ayakkabı yapan bir dinozor.'),
        _b('flutcu-dinozor', 'Flütçü dinozor', 'Dinozoru boya. Flüt çalıyor!', 'Sahnede flüt çalan bir dinozor.'),
        _b('orkestra-sefi-dinozor', 'Orkestra şefi dinozor', 'Dinozoru boya. Baton sallıyor!', 'Papyonlu, batonlu bir orkestra şefi dinozor.'),
        _b('rehber-dinozor', 'Rehber dinozor', 'Dinozoru boya. Bayrağı havada!', 'Saat kulesinin önünde bayraklı bir rehber dinozor.'),
        _b('cambaz-dinozor', 'Cambaz dinozor', 'Dinozoru boya. İpte yürüyor!', 'İpte denge sopasıyla yürüyen bir dinozor.'),
        _b('muhabir-dinozor', 'Muhabir dinozor', 'Dinozoru boya. Mikrofonu var!', 'Kameranın karşısında mikrofonlu bir dinozor.'),
        _b('cilingir-dinozor', 'Çilingir dinozor', 'Dinozoru boya. Kocaman anahtarı var!', 'Kapının önünde kocaman anahtarlı bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('siklamen', 'Siklamen', 'Siklameni boya. Yaprakları kalp gibi!', 'Saksıda kalp yapraklı bir siklamen.'),
        _b('orman-gulu', 'Orman gülü', 'Orman gülünü boya. Çiçekleri küme küme!', 'Küme küme çiçekli bir orman gülü çalısı.'),
        _b('amarilis', 'Amarilis', 'Amarilisi boya. Sapı upuzun!', 'Uzun saplı, boru çiçekli bir amarilis.'),
        _b('cicekli-kapi', 'Çiçekli kapı', 'Kapıyı boya. Çiçekli çelengi var!', 'Çiçek çelenkli kemerli bir kapı.'),
        _b('cicekli-cesme', 'Çiçekli çeşme', 'Çeşmeyi boya. Etrafı çiçekli!', 'Çiçeklerle çevrili bir süs havuzu.'),
        _b('cicekli-bank', 'Çiçekli bank', 'Bankı boya. Yanında çiçekler var!', 'Saksı çiçekleri ve lambalı bir park bankı.'),
        _b('cicek-perisi', 'Çiçek perisi', 'Periyi boya. Eteği yapraktan!', 'Çiçek taçlı, değnekli bir çiçek perisi.'),
        _b('cicek-dukkani', 'Çiçek dükkânı', 'Dükkânı boya. Kovalar çiçek dolu!', 'Tenteli, kovaları çiçek dolu bir dükkân.'),
        _b('cicekli-yel-degirmeni', 'Çiçekli yel değirmeni', 'Değirmeni boya. Önünde laleler var!', 'Lale tarlasında bir yel değirmeni.'),
        _b('cicekli-kuyu', 'Çiçekli kuyu', 'Kuyuyu boya. Kovası var!', 'Çatılı, kovalı, çiçekli bir taş kuyu.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 136) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 139 else 2 if i < 143 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 139 else 1 if i < 143 else 2])
        for i in range(136, 146)
    ],
    'noktalari-birlestir': [
        _n('buzagi', 'Buzağı', 14, 'e', [3], [1, 2, 4, 5, 6, 7], 'bir buzağı.'),
        _n('kurtlu-elma', 'Kurtlu elma', 14, 'e', [0], [1, 2, 3, 4, 5, 6], 'kurtlu bir elma.'),
        _n('penguen-yavrusu', 'Penguen yavrusu', 16, 'ya', [2], [0, 1, 3, 4, 5], 'bir penguen yavrusu.'),
        _n('orangutan', 'Orangutan', 16, 'ya', [3], [0, 1, 2, 4, 5, 6, 7], 'bir orangutan.'),
        _n('portakal-dilimleri', 'Portakal dilimleri', 18, 'e', [1], [0, 2, 3, 4, 5, 6], 'portakal dilimleri.'),
        _n('siklamen', 'Siklamen', 18, 'e', [0], [1, 2, 3, 4], 'bir siklamen.'),
        _n('sut-kamyonu', 'Süt kamyonu', 20, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir süt kamyonu.'),
        _n('karli-ambar', 'Karlı ambar', 20, 'ye', [1], [0, 2, 3, 4, 5, 6], 'karlı bir ambar.'),
        _n('buz-heykeli', 'Buz heykeli', 22, 'ye', [1], [0, 2, 3, 4, 5], 'bir buz heykeli.'),
        _n('kopek-yavrusu', 'Köpek yavrusu', 22, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir köpek yavrusu.'),
    ],
    'sayilarla-boyama': [
        _s('sut-kamyonu', 'Süt kamyonu', [None, 6, None, 2, None, None, 3], 'süt kamyonu.'),
        _s('deniz-otobusu', 'Deniz otobüsü', [5, 1, 7, None, 2, None, None], 'deniz otobüsü.'),
        _s('dondurma-teknesi', 'Dondurma teknesi', [5, 2, 3, 1, 8, None, 4], 'dondurma teknesi.'),
        _s('romorklu-traktor', 'Römorklu traktör', [None, 7, 4, None, 2, None, None], 'römorklu traktör.'),
        _s('cicek-dukkani', 'Çiçek dükkânı', [3, 1, 7, None, 5, None, 4], 'çiçek dükkânı.'),
        _s('cicekli-kuyu', 'Çiçekli kuyu', [None, 9, None, 1, 7, None, None], 'çiçekli kuyu.'),
        _s('buz-heykeli', 'Buz heykeli', [7, 5, None, None, 6, None], 'buz heykeli.'),
        _s('karli-ambar', 'Karlı ambar', [None, 1, None, 7, None, None, None], 'karlı ambar.'),
        _s('cicekli-cesme', 'Çiçekli çeşme', [None, 5, 7, 4, None, None, None], 'çiçekli çeşme.'),
        _s('amarilis', 'Amarilis', [7, None, None, None, 1, None], 'amarilis.'),
    ],
    'labirent': [
        _l('buzagi-inege', 'Buzağı ineğe', 'Buzağıyı annesi ineğe götür.', 'buzagi', 'inek', 7, 8, 161, 'Kolay'),
        _l('kopek-yavrusu-kopege', 'Köpek yavrusu anneye', 'Köpek yavrusunu annesine götür.', 'kopek-yavrusu', 'kopek', 7, 8, 162, 'Kolay'),
        _l('tay-ata', 'Tay ata', 'Tayı annesi ata götür.', 'tay', 'at', 9, 10, 163, 'Kolay'),
        _l('kelaynak-kus-yuvasina', 'Kelaynak yuvaya', 'Kelaynağı kuş yuvasına götür.', 'kelaynak', 'kus-yuvasi', 9, 10, 164, 'Orta'),
        _l('penguen-yavrusu-penguene', 'Penguen yavrusu anneye', 'Penguen yavrusunu annesine götür.', 'penguen-yavrusu', 'penguen', 11, 12, 165, 'Orta'),
        _l('kizakli-kedi-karli-ambara', 'Kızaklı kedi ambara', 'Kızaklı kediyi karlı ambara götür.', 'kizakli-kedi', 'karli-ambar', 11, 12, 166, 'Orta'),
        _l('sut-kamyonu-inege', 'Süt kamyonu ineğe', 'Süt kamyonunu ineğe götür.', 'sut-kamyonu', 'inek', 13, 14, 167, 'Zor'),
        _l('dondurma-teknesi-deniz-fenerine', 'Dondurma teknesi fenere', 'Dondurma teknesini deniz fenerine götür.', 'dondurma-teknesi', 'karli-deniz-feneri', 14, 15, 168, 'Zor'),
        _l('madenci-dinozor-fosile', 'Madenci dinozor fosile', 'Madenci dinozoru fosile götür.', 'madenci-dinozor', 'fosil', 16, 17, 169, 'En zor'),
        _l('rehber-dinozor-dinozor-ailesine', 'Rehber dinozor aileye', 'Rehber dinozoru dinozor ailesine götür.', 'rehber-dinozor', 'dinozor-ailesi', 18, 19, 170, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('karda-cadir', 'Karda çadır', 'Çadırın', 'Çadır, direkler ve fener.'),
            ('karli-ambar', 'Karlı ambar', 'Ambarın', 'Çatı, kapı ve pencereler.'),
            ('bostan-korkulugu', 'Bostan korkuluğu', 'Korkuluğun', 'Şapka, kollar ve kabaklar.'),
            ('patates-cuvali', 'Patates çuvalı', 'Çuvalın', 'Çuval, etiket ve patatesler.'),
            ('mantar-sepeti', 'Mantar sepeti', 'Sepetin', 'Kulp, mantarlar ve örgü.'),
            ('amarilis', 'Amarilis', 'Amarilisin', 'Saksı, yapraklar ve çiçekler.'),
            ('cicekli-kapi', 'Çiçekli kapı', 'Kapının', 'Kemer, çelenk ve saksılar.'),
            ('cicekli-cesme', 'Çiçekli çeşme', 'Çeşmenin', 'Havuz, fıskiye ve çiçekler.'),
            ('cicek-dukkani', 'Çiçek dükkânı', 'Dükkânın', 'Tente, vitrin ve kovalar.'),
            ('cicekli-kuyu', 'Çiçekli kuyu', 'Kuyunun', 'Çatı, kova ve çiçekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('koc', 'Koç', 'koç'), ('buzagi', 'Buzağı', 'buzağı'), ('tay', 'Tay', 'tay'), ('jaguar', 'Jaguar', 'jaguar'),
            ('kopek-yavrusu', 'Köpek yavrusu', 'köpek yavrusu'), ('penguen-yavrusu', 'Penguen yavrusu', 'penguen yavrusu'),
            ('orangutan', 'Orangutan', 'orangutan'), ('buharli-lokomotif', 'Buharlı lokomotif', 'buharlı lokomotif'),
            ('kurtlu-elma', 'Kurtlu elma', 'kurtlu elma'), ('siklamen', 'Siklamen', 'siklamen'),
        ]
    ],
}
