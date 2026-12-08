"""Günlük parti 4 (8 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim5  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-08'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


PARTI = {
    'hayvan-boyama': [
        _b('at', 'At', 'Atı boya. Yelesi uçuşuyor!', 'Yeleli, uzun kuyruklu bir at.'),
        _b('horoz', 'Horoz', 'Horozu boya. Sabah oldu!', 'İbikli, kuyruğu kabarık bir horoz.'),
        _b('kartal', 'Kartal', 'Kartalı boya. Kanatları açık!', 'Kanatlarını açmış bir kartal.'),
        _b('su-aygiri', 'Su aygırı', 'Su aygırını boya. Ağzı kocaman!', 'Tombul, kısa bacaklı bir su aygırı.'),
        _b('gergedan', 'Gergedan', 'Gergedanı boya. Boynuzunu say!', 'İki boynuzlu bir gergedan.'),
        _b('kaplan', 'Kaplan', 'Kaplanı boya. Çizgileri var!', 'Çizgili yüzlü bir kaplan.'),
        _b('kopek-baligi', 'Köpek balığı', 'Köpek balığını boya. Denizde yüzüyor!', 'Yüzgeçli, gülen bir köpek balığı.'),
        _b('denizanasi', 'Denizanası', 'Denizanasını boya. Kolları uzun!', 'Benekli, uzun kollu bir denizanası.'),
        _b('kunduz', 'Kunduz', 'Kunduzu boya. Kütük taşıyor!', 'Kütük tutan, yassı kuyruklu bir kunduz.'),
        _b('lama', 'Lama', 'Lamayı boya. Battaniyesi var!', 'Battaniyeli, uzun boyunlu bir lama.'),
    ],
    'kis-boyama': [
        _b('termos', 'Termos', 'Termosu boya. İçi sıcak!', 'Kar taneli, buharı tüten bir termos.'),
        _b('mont', 'Mont', 'Montu boya. Cepleri var!', 'Kapüşonlu, cepli bir mont.'),
        _b('penguen-ailesi', 'Penguen ailesi', 'Penguenleri boya. Anne ve yavru!', 'Bir anne penguen ve yavrusu.'),
        _b('karli-pencere', 'Karlı pencere', 'Pencereyi boya. Dışarıda kar var!', 'Kar yağan bir pencere.'),
        _b('ren-geyigi', 'Ren geyiği', 'Ren geyiğini boya. Boynuzları dallı!', 'Dallı boynuzlu bir ren geyiği.'),
        _b('karda-kus', 'Karda kuş', 'Kuşu boya. Dal karlı!', 'Karlı bir dalda oturan kuş.'),
        _b('soba', 'Soba', 'Sobayı boya. İçinde ateş yanıyor!', 'Borulu, ateşi yanan bir soba.'),
        _b('karli-dag', 'Karlı dağ', 'Dağları boya. Tepeleri karlı!', 'Karlı tepeler ve çam ağaçları.'),
        _b('kar-baykusu', 'Kar baykuşu', 'Baykuşu boya. Gözleri kocaman!', 'Dalda oturan bir kar baykuşu.'),
        _b('mors', 'Mors', 'Morsu boya. Dişleri uzun!', 'Buzda yatan, uzun dişli bir mors.'),
    ],
    'tasit-boyama': [
        _b('taksi', 'Taksi', 'Taksiyi boya. Sarı mı olsun?', 'Damalı şeritli bir taksi.'),
        _b('buldozer', 'Buldozer', 'Buldozeri boya. Toprağı itiyor!', 'Paletli, bıçaklı bir buldozer.'),
        _b('silindir', 'Yol silindiri', 'Silindiri boya. Yolu düzlüyor!', 'Yolu düzleyen bir silindir.'),
        _b('metro', 'Metro', 'Metroyu boya. Rayda gidiyor!', 'Önden bakınca bir metro treni.'),
        _b('deniz-ucagi', 'Deniz uçağı', 'Uçağı boya. Suya iniyor!', 'Şamandıralı bir deniz uçağı.'),
        _b('dondurma-arabasi', 'Dondurma arabası', 'Arabayı boya. Dondurma satıyor!', 'Tenteli bir dondurma arabası.'),
        _b('kargo-gemisi', 'Kargo gemisi', 'Gemiyi boya. Kutuları renkli yap!', 'Konteyner taşıyan bir gemi.'),
        _b('uc-tekerlekli-bisiklet', 'Üç tekerlekli bisiklet', 'Bisikleti boya. Sepeti var!', 'Sepetli, üç tekerlekli bir bisiklet.'),
        _b('cift-katli-otobus', 'Çift katlı otobüs', 'Otobüsü boya. İki katı var!', 'İki katlı, çok camlı bir otobüs.'),
        _b('kayik', 'Kayık', 'Kayığı boya. Kürekleri var!', 'Gölde kürekli bir kayık.'),
    ],
    'meyve-sebze-boyama': [
        _b('karnabahar', 'Karnabahar', 'Karnabaharı boya.', 'Yapraklı, top gibi bir karnabahar.'),
        _b('pancar', 'Pancar', 'Pancarı boya. Mor mu olsun?', 'Yapraklı, yuvarlak bir pancar.'),
        _b('enginar', 'Enginar', 'Enginarı boya. Yeşil olsun!', 'Kat kat yapraklı bir enginar.'),
        _b('yaban-mersini', 'Yaban mersini', 'Yaban mersinlerini boya. Mavi mi?', 'Beş tane yaban mersini.'),
        _b('erik', 'Erik', 'Eriği boya.', 'Yapraklı, iri bir erik.'),
        _b('kayisi', 'Kayısı', 'Kayısıları boya. Turuncu mu?', 'Bütün ve yarım iki kayısı.'),
        _b('dut', 'Dut', 'Dutu boya. Taneleri say!', 'Tane tane, yapraklı bir dut.'),
        _b('ejder-meyvesi', 'Ejder meyvesi', 'Ejder meyvesini boya. Pembe mi?', 'Pullu, yapraklı bir ejder meyvesi.'),
        _b('pirasa', 'Pırasa', 'Pırasayı boya. Yaprakları uzun!', 'Uzun yapraklı bir pırasa.'),
        _b('kavun', 'Kavun', 'Kavunu boya. Bir dilim de var!', 'Ağ desenli bir kavun ve dilimi.'),
    ],
    'dinozor-boyama': [
        _b('ressam-dinozor', 'Ressam dinozor', 'Dinozoru boya. Resim yapıyor!', 'Şövalede resim yapan bir dinozor.'),
        _b('gitarci-dinozor', 'Gitarcı dinozor', 'Dinozoru boya. Gitar çalıyor!', 'Gitar çalan bir dinozor.'),
        _b('bisikletli-dinozor', 'Bisikletli dinozor', 'Dinozoru boya. Bisiklete biniyor!', 'Bisiklet süren bir dinozor.'),
        _b('semsiyeli-dinozor', 'Şemsiyeli dinozor', 'Dinozoru boya. Yağmur yağıyor!', 'Yağmurda şemsiye tutan bir dinozor.'),
        _b('asci-dinozor', 'Aşçı dinozor', 'Dinozoru boya. Yemek yapıyor!', 'Aşçı şapkalı, tavalı bir dinozor.'),
        _b('sorfcu-dinozor', 'Sörfçü dinozor', 'Dinozoru boya. Dalgada kayıyor!', 'Sörf tahtasında bir dinozor.'),
        _b('itfaiyeci-dinozor', 'İtfaiyeci dinozor', 'Dinozoru boya. Ateşi söndürüyor!', 'Kasklı, hortumlu bir dinozor.'),
        _b('kovali-dinozor', 'Kovalı dinozor', 'Dinozoru boya. Kumda oynuyor!', 'Kova ve kürekle oynayan bir dinozor.'),
        _b('teleskoplu-dinozor', 'Teleskoplu dinozor', 'Dinozoru boya. Yıldızlara bakıyor!', 'Teleskopla yıldızlara bakan bir dinozor.'),
        _b('balik-tutan-dinozor', 'Balık tutan dinozor', 'Dinozoru boya. Oltası var!', 'Oltayla balık tutan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('kasimpati', 'Kasımpatı', 'Kasımpatını boya. Yaprakları çok!', 'Çok yapraklı bir kasımpatı.'),
        _b('glayol', 'Glayöl', 'Glayölü boya. Boyu uzun!', 'Uzun saplı, çok çiçekli bir glayöl.'),
        _b('zinya', 'Zinya', 'Zinyaları boya.', 'İki renkli zinya çiçeği.'),
        _b('kadife-cicegi', 'Kadife çiçeği', 'Kadife çiçeklerini boya. Saksıda!', 'Saksıda üç kadife çiçeği.'),
        _b('kamelya', 'Kamelya', 'Kamelyayı boya.', 'Yapraklı, dolgun bir kamelya.'),
        _b('petunya', 'Petunya', 'Petunyaları boya. Sepette!', 'Asma sepette petunyalar.'),
        _b('kir-cicekleri', 'Kır çiçekleri', 'Kır çiçeklerini boya. Kelebek de var!', 'Çimende çeşit çeşit çiçek.'),
        _b('kiraz-cicegi', 'Kiraz çiçeği', 'Kiraz çiçeklerini boya. Pembe mi?', 'Dalda açan kiraz çiçekleri.'),
        _b('frezya', 'Frezya', 'Frezyayı boya.', 'Eğik saplı bir frezya.'),
        _b('cicekli-sapka', 'Çiçekli şapka', 'Şapkayı boya. Çiçekleri var!', 'Kurdeleli, çiçekli bir şapka.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 36) % 3],
         ('mandala', (i + 1000 if i in (44,) else 2045 if i == 45 else i, 1 if i < 39 else 2 if i < 43 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 39 else 1 if i < 43 else 2])
        for i in range(36, 46)
    ],
    'noktalari-birlestir': [
        _n('erik', 'Erik', 12, 'ye', [1], [0, 2], 'iri bir erik.'),
        _n('termos', 'Termos', 14, 'e', [1], [0, 2, 3], 'sıcak bir termos.'),
        _n('kopek-baligi', 'Köpek balığı', 16, 'ya', [2], [0, 1, 3], 'yüzen bir köpek balığı.'),
        _n('denizanasi', 'Denizanası', 16, 'ya', [1], [0, 2, 3], 'uzun kollu bir denizanası.'),
        _n('kayisi', 'Kayısı', 18, 'e', [0], [1, 2, 3], 'iki kayısı.'),
        _n('su-aygiri', 'Su aygırı', 18, 'e', [1, 4], [0, 3, 5], 'tombul bir su aygırı.'),
        _n('taksi', 'Taksi', 20, 'ye', [0], [1, 2, 3, 4, 5], 'bir taksi.'),
        _n('kar-baykusu', 'Kar baykuşu', 20, 'ye', [2], [1, 3, 4, 5, 6], 'dalda bir baykuş.'),
        _n('pancar', 'Pancar', 22, 'ye', [2], [0, 1, 3], 'yapraklı bir pancar.'),
        _n('kartal', 'Kartal', 24, 'e', [0, 2, 3], [1, 4, 5], 'kanatlı bir kartal.'),
    ],
    'sayilarla-boyama': [
        _s('at', 'At', [7, 5, 7, 7, 7, 5, None, None], 'yeleli at.'),
        _s('termos', 'Termos', [1, 3, 1, None, None], 'sıcak termos.'),
        _s('kaplan', 'Kaplan', [7, 5, 9, None, None], 'çizgili kaplan.'),
        _s('kopek-baligi', 'Köpek balığı', [3, 3, 9, None, None], 'mavi köpek balığı.'),
        _s('taksi', 'Taksi', [2, 9, None, 7, None, None], 'sarı taksi.'),
        _s('karnabahar', 'Karnabahar', [4, 5, 2], 'yapraklı karnabahar.'),
        _s('erik', 'Erik', [4, 6, None, None], 'mor erik.'),
        _s('dondurma-arabasi', 'Dondurma arabası', [9, 1, 2, 8, None, None], 'tenteli araba.'),
        _s('kamelya', 'Kamelya', [4, 8, 1, 2], 'pembe kamelya.'),
        _s('mors', 'Mors', [7, 7, 7, None, None, None, 9], 'buzda mors.'),
    ],
    'labirent': [
        _l('horoz-misira', 'Horoz mısıra', 'Horozu mısıra götür.', 'horoz', 'misir', 7, 8, 61, 'Kolay'),
        _l('lama-yoncaya', 'Lama yoncaya', 'Lamayı yoncaya götür.', 'lama', 'yonca', 7, 8, 62, 'Kolay'),
        _l('kunduz-agaca', 'Kunduz ağaca', 'Kunduzu ağaca götür.', 'kunduz', 'kis-agaci', 9, 10, 63, 'Kolay'),
        _l('su-aygiri-karpuza', 'Su aygırı karpuza', 'Su aygırını karpuza götür.', 'su-aygiri', 'karpuz', 9, 10, 64, 'Orta'),
        _l('kopek-baligi-ahtapota', 'Köpek balığı ahtapota', 'Köpek balığını ahtapota götür.', 'kopek-baligi', 'ahtapot', 11, 12, 65, 'Orta'),
        _l('ren-geyigi-kizaga', 'Ren geyiği kızağa', 'Ren geyiğini kızağa götür.', 'ren-geyigi', 'kizak', 11, 12, 66, 'Orta'),
        _l('mors-baliga', 'Mors balığa', 'Morsu balığa götür.', 'mors', 'balik', 13, 14, 67, 'Zor'),
        _l('taksi-eve', 'Taksi eve', 'Taksiyi eve götür.', 'taksi', 'ev', 14, 15, 68, 'Zor'),
        _l('deniz-ucagi-tekneye', 'Deniz uçağı tekneye', 'Deniz uçağını tekneye götür.', 'deniz-ucagi', 'tekne', 16, 17, 69, 'En zor'),
        _l('bisikletli-dinozor-yuvaya', 'Bisikletli dinozor yuvaya', 'Dinozoru yuvaya götür.', 'bisikletli-dinozor', 'dinozor-yuvasi', 18, 19, 70, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('termos', 'Termos', 'Termosun', 'Kapak, bantlar ve kar tanesi.'),
            ('mont', 'Mont', 'Montun', 'Kapüşon, kol ve cepler.'),
            ('karli-pencere', 'Karlı pencere', 'Pencerenin', 'Cam, kar ve kar taneleri.'),
            ('denizanasi', 'Denizanası', 'Denizanasının', 'Şemsiye, benekler ve kollar.'),
            ('karnabahar', 'Karnabahar', 'Karnabaharın', 'Yapraklar ve çiçekçikler.'),
            ('enginar', 'Enginar', 'Enginarın', 'Kat kat yapraklar.'),
            ('kartal', 'Kartal', 'Kartalın', 'Kanatlar, gaga ve tüyler.'),
            ('kamelya', 'Kamelya', 'Kamelyanın', 'Taç yaprakları ve yapraklar.'),
            ('metro', 'Metro', 'Metronun', 'Ön cam, farlar ve ray.'),
            ('kaplan', 'Kaplan', 'Kaplanın', 'Kulaklar, gözler ve çizgiler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('at', 'At', '6 adımda at.'), ('horoz', 'Horoz', '6 adımda horoz.'),
            ('kaplan', 'Kaplan', '5 adımda kaplan.'), ('su-aygiri', 'Su aygırı', '5 adımda su aygırı.'),
            ('kunduz', 'Kunduz', '6 adımda kunduz.'), ('lama', 'Lama', '6 adımda lama.'),
            ('mors', 'Mors', '6 adımda mors.'), ('ren-geyigi', 'Ren geyiği', '6 adımda ren geyiği.'),
            ('taksi', 'Taksi', '5 adımda taksi.'), ('bisikletli-dinozor', 'Bisikletli dinozor', '6 adımda dinozor.'),
        ]
    ],
}
