"""Günlük parti 2 (6 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim3  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-06'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


PARTI = {
    'hayvan-boyama': [
        _b('tavuk', 'Tavuk', 'Tavuğu boya. İbiği kırmızı mı?', 'İbikli, tombul bir tavuk.'),
        _b('koyun', 'Koyun', 'Koyunu boya. Yünü kabarık!', 'Kabarık yünlü, sevimli bir koyun.'),
        _b('tilki', 'Tilki', 'Tilkiyi boya. Kuyruğu çok gür!', 'Sivri kulaklı, gür kuyruklu bir tilki.'),
        _b('kirpi', 'Kirpi', 'Kirpiyi boya. Dikenlerini unutma!', 'Dikenli, küçük bir kirpi.'),
        _b('ordek', 'Ördek', 'Ördeği boya. Gagası turuncu olsun mu?', 'Yassı gagalı, yürüyen bir ördek.'),
        _b('balina', 'Balina', 'Balinayı boya. Su fışkırtıyor!', 'Su fışkırtan kocaman bir balina.'),
        _b('ahtapot', 'Ahtapot', 'Ahtapotu boya. Kollarını say!', 'Sekiz kollu, gülen bir ahtapot.'),
        _b('yengec', 'Yengeç', 'Yengeci boya. Kıskaçları büyük!', 'Kıskaçlı, gülen bir yengeç.'),
        _b('sincap', 'Sincap', 'Sincabı boya. Fındık tutuyor!', 'Fındık tutan, kabarık kuyruklu bir sincap.'),
        _b('timsah', 'Timsah', 'Timsahı boya. Dişleri sivri!', 'Suyun kıyısında uzun bir timsah.'),
    ],
    'kis-boyama': [
        _b('atki', 'Atkı', 'Atkıyı boya. Çizgileri renkli olsun.', 'Püsküllü, çizgili bir atkı.'),
        _b('kar-botu', 'Kar botu', 'Botu boya. Kürkü yumuşacık!', 'Kürklü, bağcıklı bir kar botu.'),
        _b('somine', 'Şömine', 'Şömineyi boya. Ateş yanıyor!', 'Mumlu, ateşi yanan bir şömine.'),
        _b('kayak', 'Kayak', 'Kayakları boya.', 'İki kayak ve iki baton.'),
        _b('kis-agaci', 'Kış ağacı', 'Ağacı boya. Dallarında kar var!', 'Karlı dallı, yapraksız bir ağaç.'),
        _b('fener', 'Fener', 'Feneri boya. İçinde mum var.', 'İçinde mum yanan bir fener.'),
        _b('zencefilli-kurabiye', 'Zencefilli kurabiye', 'Kurabiyeyi boya. Düğmeleri var!', 'Papyonlu, gülen bir kurabiye adam.'),
        _b('kozalak', 'Kozalak', 'Kozalağı boya. Kahverengi mi olsun?', 'Pul pul bir çam kozalağı.'),
        _b('kis-kulakligi', 'Kulaklık', 'Kulaklığı boya. Kulakları ısıtır!', 'Kürklü, yıldızlı bir kış kulaklığı.'),
        _b('kartopu', 'Kartopu', 'Kartoplarını boya. Kaç tane var?', 'Üst üste dizilmiş altı kartopu.'),
    ],
    'tasit-boyama': [
        _b('polis-arabasi', 'Polis arabası', 'Polis arabasını boya.', 'Tepe lambalı bir polis arabası.'),
        _b('ambulans', 'Ambulans', 'Ambulansı boya. Artısı kırmızı!', 'Sirenli, artı işaretli bir ambulans.'),
        _b('yelkenli-gemi', 'Yelkenli gemi', 'Gemiyi boya. Denizde gidiyor!', 'İki yelkenli, bayraklı bir gemi.', 'yelkenli'),
        _b('tramvay', 'Tramvay', 'Tramvayı boya. Raylarda gidiyor!', 'Telden güç alan, dört camlı bir tramvay.'),
        _b('karavan', 'Karavan', 'Karavanı boya. Tatile gidiyor!', 'Kapılı, pencereli bir karavan.'),
        _b('kaykay', 'Kaykay', 'Kaykayı boya. Yıldızı ne renk?', 'Yıldızlı, dört tekerli bir kaykay.'),
        _b('cop-kamyonu', 'Çöp kamyonu', 'Çöp kamyonunu boya.', 'Büyük kasalı bir çöp kamyonu.'),
        _b('yaris-arabasi', 'Yarış arabası', 'Yarış arabasını boya. Çok hızlı!', 'Kanatlı, hızlı bir yarış arabası.'),
        _b('kano', 'Kano', 'Kanoyu boya. Küreği de boya.', 'Kürekli bir kano ve güneş.'),
        _b('teleferik', 'Teleferik', 'Teleferiği boya. Dağa çıkıyor!', 'Halatta asılı bir teleferik.'),
    ],
    'meyve-sebze-boyama': [
        _b('kabak', 'Bal kabağı', 'Bal kabağını boya. Turuncu mu?', 'Dilimli, saplı bir bal kabağı.'),
        _b('biber', 'Biber', 'Biberi boya. Kırmızı mı, yeşil mi?', 'Saplı, tombul bir dolmalık biber.'),
        _b('salatalik', 'Salatalık', 'Salatalığı boya.', 'Benekli bir salatalık ve bir dilim.'),
        _b('sogan', 'Soğan', 'Soğanı boya.', 'Filizli, katmanlı bir soğan.'),
        _b('patates', 'Patates', 'Patatesleri boya.', 'Biri büyük, biri küçük iki patates.'),
        _b('bezelye', 'Bezelye', 'Bezelyeleri boya. Kaç tane?', 'Açık kabukta beş bezelye.'),
        _b('nar', 'Nar', 'Narı boya. Taneleri kırmızı!', 'Taçlı, taneleri görünen bir nar.'),
        _b('avokado', 'Avokado', 'Avokadoyu boya. Çekirdeği gülüyor!', 'Yarım bir avokado ve gülen çekirdeği.'),
        _b('seftali', 'Şeftali', 'Şeftaliyi boya.', 'Yapraklı, tüylü bir şeftali.'),
        _b('turp', 'Turp', 'Turpları boya. Pembe mi olsun?', 'Yapraklı bir turp ve küçük kardeşi.'),
    ],
    'dinozor-boyama': [
        _b('yelken-sirtli-dinozor', 'Yelken sırtlı dinozor', 'Dinozoru boya. Sırtında yelken var!', 'Sırtında yelken olan bir dinozor.'),
        _b('kask-kafali-dinozor', 'Kask kafalı dinozor', 'Dinozoru boya. Kafası çok sert!', 'Kafası kask gibi bir dinozor.'),
        _b('ordek-gagali-dinozor', 'Ördek gagalı dinozor', 'Dinozoru boya. Ağzı gaga gibi!', 'İbikli, gagalı bir dinozor.'),
        _b('yumurtadan-cikan-dinozor', 'Yumurtadan çıkan dinozor', 'Yavruyu boya. Yumurtadan çıktı!', 'Yumurtadan yeni çıkan bir yavru.'),
        _b('dinozor-ayak-izi', 'Dinozor ayak izi', 'Ayak izlerini boya. Kim geçti?', 'Taşların arasında dört ayak izi.'),
        _b('uyuyan-dinozor', 'Uyuyan dinozor', 'Uyuyan dinozoru boya. Sessiz ol!', 'Kıvrılıp uyuyan bir dinozor.'),
        _b('kosan-dinozor', 'Koşan dinozor', 'Koşan dinozoru boya. Çok hızlı!', 'Toz kaldırarak koşan bir dinozor.'),
        _b('balonlu-dinozor', 'Balonlu dinozor', 'Dinozoru boya. Balonu ne renk?', 'Balon tutan, gülen bir dinozor.'),
        _b('dinozor-pastasi', 'Dinozor pastası', 'Pastayı boya. Mumları yak!', 'Üstünde dinozor olan iki katlı pasta.'),
        _b('dinozor-ailesi', 'Dinozor ailesi', 'Anneyi ve yavruyu boya.', 'Uzun boyunlu bir anne ve yavrusu.'),
    ],
    'cicek-boyama': [
        _b('orkide', 'Orkide', 'Orkideyi boya.', 'Geniş yapraklı bir orkide.'),
        _b('lavanta', 'Lavanta', 'Lavantaları boya. Mor olsun mu?', 'Kurdeleyle bağlı dört lavanta.'),
        _b('karanfil', 'Karanfil', 'Karanfili boya.', 'Fırfırlı, tomurcuklu bir karanfil.'),
        _b('zambak', 'Zambak', 'Zambağı boya.', 'Altı yapraklı bir zambak.'),
        _b('yonca', 'Dört yapraklı yonca', 'Yoncayı boya. Uğur böceği de var!', 'Dört yapraklı yonca ve uğur böceği.'),
        _b('sumbul', 'Sümbül', 'Sümbülü boya. Saksıda!', 'Saksıda minik çiçekli bir sümbül.'),
        _b('ortanca', 'Ortanca', 'Ortancayı boya. Mavi mi, pembe mi?', 'Top gibi minik çiçekli bir ortanca.'),
        _b('karahindiba', 'Karahindiba', 'Karahindibayı boya. Üfle!', 'Tohumları uçan bir karahindiba.'),
        _b('cicek-taci', 'Çiçek tacı', 'Tacı boya. Başına tak!', 'Beş çiçekli bir taç.'),
        _b('sakayik', 'Şakayık', 'Şakayığı boya.', 'Kat kat yapraklı bir şakayık.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 16) % 3],
         ('mandala', (i if i != 24 else 1024, 1 if i < 19 else 2 if i < 23 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 19 else 1 if i < 23 else 2])
        for i in range(16, 26)
    ],
    'noktalari-birlestir': [
        _n('kabak', 'Bal kabağı', 12, 'ye', [0, 1, 2], [2, 3], 'dilimli bir bal kabağı.'),
        _n('nar', 'Nar', 14, 'e', [0, 1], [2, 3], 'taçlı bir nar.'),
        _n('balina', 'Balina', 16, 'ya', [0, 1], [2, 3, 4], 'su fışkırtan bir balina.'),
        _n('avokado', 'Avokado', 16, 'ya', [0], [1, 2, 3], 'gülen bir avokado.'),
        _n('kirpi', 'Kirpi', 18, 'e', [1, 2], [0, 3], 'dikenli bir kirpi.'),
        _n('ordek', 'Ördek', 18, 'e', [1, 3, 4], [2, 5], 'yürüyen bir ördek.'),
        _n('yelkenli', 'Yelkenli', 20, 'ye', [0, 1, 2, 3], [4], 'iki yelkenli bir tekne.'),
        _n('kar-botu', 'Kar botu', 20, 'ye', [0, 1, 2], [3, 4], 'kürklü bir bot.'),
        _n('fener', 'Fener', 22, 'ye', [1, 2, 4], [0, 3, 5], 'mumlu bir fener.'),
        _n('yumurtadan-cikan-dinozor', 'Yumurtadan çıkan dinozor', 24, 'e', [0, 2, 3, 4], [1, 5], 'yumurtadan çıkan bir yavru.'),
    ],
    'sayilarla-boyama': [
        ('seftali', 'Şeftali', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('seftali', [5, None, 4, None])), '2 renk: yapraklı şeftali.'),
        ('biber', 'Biber', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('biber', [None, 1, 4, None])), '2 renk: kırmızı biber.'),
        ('patates', 'Patates', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('patates', [5, 7, None, None])), '2 renk: iki patates.'),
        ('yonca', 'Dört yapraklı yonca', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('yonca', [None, 4, None, 1])), '2 renk: yonca ve uğur böceği.'),
        ('kis-agaci', 'Kış ağacı', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('kis-agaci', [7, 9, None, None])), '2 renk: karlı ağaç.'),
        ('polis-arabasi', 'Polis arabası', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('polis-arabasi', [3, 9, 1, None, None])), '3 renk: polis arabası.'),
        ('kaykay', 'Kaykay', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('kaykay', [1, 4, None, 2])), '3 renk: yıldızlı kaykay.'),
        ('tavuk', 'Tavuk', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('tavuk', [None, 7, 2, 5, 2, 1, None])), '4 renk: ibikli tavuk.'),
        ('sakayik', 'Şakayık', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('sakayik', [4, 8, 6, 8, 2])), '4 renk: kat kat şakayık.'),
        ('somine', 'Şömine', 'Her sayıyı kendi rengine boya.', ('sayili_oto', ('somine', [1, 7, None, None, 7, 5, None])), '3 renk: yanan şömine.'),
    ],
    'labirent': [
        ('tavuk-misira', 'Tavuk mısıra', 'Tavuğu mısıra götür.', ('labirent', ('tavuk', 'misir', 7, 8, 41)), 'Kolay: 7×8 kare.'),
        ('sincap-kozalaga', 'Sincap kozalağa', 'Sincabı kozalağa götür.', ('labirent', ('sincap', 'kozalak', 7, 8, 42)), 'Kolay: 7×8 kare.'),
        ('ordek-nilufere', 'Ördek nilüfere', 'Ördeği nilüfere götür.', ('labirent', ('ordek', 'nilufer', 9, 10, 43)), 'Kolay: 9×10 kare.'),
        ('kirpi-elmaya', 'Kirpi elmaya', 'Kirpiyi elmaya götür.', ('labirent', ('kirpi', 'elma', 9, 10, 44)), 'Orta: 9×10 kare.'),
        ('koyun-yoncaya', 'Koyun yoncaya', 'Koyunu yoncaya götür.', ('labirent', ('koyun', 'yonca', 11, 12, 45)), 'Orta: 11×12 kare.'),
        ('ambulans-eve', 'Ambulans eve', 'Ambulansı eve götür.', ('labirent', ('ambulans', 'ev', 11, 12, 46)), 'Orta: 11×12 kare.'),
        ('balina-ahtapota', 'Balina ahtapota', 'Balinayı ahtapota götür.', ('labirent', ('balina', 'ahtapot', 13, 14, 47)), 'Zor: 13×14 kare.'),
        ('kardan-adam-atkiya', 'Kardan adam atkıya', 'Kardan adamı atkısına götür.', ('labirent', ('kardan-adam', 'atki', 14, 15, 48)), 'Zor: 14×15 kare.'),
        ('yavru-dinozor-anneye', 'Yavru dinozor anneye', 'Yavruyu annesine götür.', ('labirent', ('yumurtadan-cikan-dinozor', 'dinozor-ailesi', 16, 17, 49)), 'En zor: 16×17 kare.'),
        ('kano-yelkenliye', 'Kano yelkenliye', 'Kanoyu yelkenliye götür.', ('labirent', ('kano', 'yelkenli', 18, 19, 50)), 'En zor: 18×19 kare.'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('ahtapot', 'Ahtapot', 'Ahtapotun', 'Kollar, gözler ve benekler.'),
            ('yengec', 'Yengeç', 'Yengecin', 'Kıskaç, bacak ve gözler.'),
            ('kabak', 'Bal kabağı', 'Kabağın', 'Dilimler ve sap.'),
            ('nar', 'Nar', 'Narın', 'Taç ve taneler.'),
            ('kis-kulakligi', 'Kulaklık', 'Kulaklığın', 'Bant ve kürklü kulaklar.'),
            ('somine', 'Şömine', 'Şöminenin', 'Tuğlalar, mum ve ateş.'),
            ('fener', 'Fener', 'Fenerin', 'Kapak, cam ve mum.'),
            ('zencefilli-kurabiye', 'Zencefilli kurabiye', 'Kurabiyenin', 'Kol, bacak ve papyon.'),
            ('kozalak', 'Kozalak', 'Kozalağın', 'Pullar ve yapraklar.'),
            ('sakayik', 'Şakayık', 'Şakayığın', 'Kat kat yapraklar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('tavuk', 'Tavuk', '6 adımda tavuk.'), ('koyun', 'Koyun', '5 adımda koyun.'),
            ('tilki', 'Tilki', '5 adımda tilki.'), ('kirpi', 'Kirpi', '4 adımda kirpi.'),
            ('ordek', 'Ördek', '5 adımda ördek.'), ('balina', 'Balina', '5 adımda balina.'),
            ('kabak', 'Bal kabağı', '4 adımda bal kabağı.'), ('polis-arabasi', 'Polis arabası', '5 adımda polis arabası.'),
            ('yelken-sirtli-dinozor', 'Yelken sırtlı dinozor', '6 adımda dinozor.'), ('sakayik', 'Şakayık', '5 adımda şakayık.'),
        ]
    ],
}
