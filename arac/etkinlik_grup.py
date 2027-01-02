"""Etkinlik türlerinin alt grupları (tür sayfasında büyük görselli grup kartları ve bölümler).

Boyama türlerinde gruplar elle listelenir: YENİ ÖĞE EKLENİNCE buradaki listeye de ekle, yoksa QA hata verir
(dinozor ve çiçekte listede olmayan öğe varsayılan gruba düşer). Bulmaca türlerinde (noktalar, sayılı,
simetri, adım adım, labirent) grup, çizimin hangi boyama türünde olduğuna göre kendiliğinden bulunur;
mandala ve labirentte zorluk da kullanılır.
"""

# ---- Grup adları, 11 dilde: tr en es fr pt ru zh hi bn ar ur ----
_DILLER = ['tr', 'en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur']
_ADLAR = {
    'evcil': 'Evcil ve çiftlik hayvanları|Pets and farm animals|Mascotas y animales de granja|Animaux domestiques et de la ferme|Animais de estimação e da fazenda|Домашние животные и ферма|宠物和农场动物|पालतू और खेत के जानवर|পোষা ও খামারের প্রাণী|الحيوانات الأليفة وحيوانات المزرعة|پالتو اور فارم کے جانور',
    'vahsi': 'Orman ve vahşi doğa|Forest and wild animals|Bosque y animales salvajes|Forêt et animaux sauvages|Floresta e animais selvagens|Лес и дикие животные|森林和野生动物|जंगल और जंगली जानवर|বন ও বন্য প্রাণী|الغابة والحيوانات البرية|جنگل اور جنگلی جانور',
    'deniz': 'Deniz ve su|Sea and water|Mar y agua|Mer et eau|Mar e água|Море и вода|海洋和水边|समुद्र और पानी|সমুদ্র ও পানি|البحر والماء|سمندر اور پانی',
    'kuslar': 'Kuşlar|Birds|Aves|Oiseaux|Aves|Птицы|鸟类|पक्षी|পাখি|الطيور|پرندے',
    'bocekler': 'Böcekler ve sürüngenler|Bugs and reptiles|Insectos y reptiles|Insectes et reptiles|Insetos e répteis|Насекомые и рептилии|昆虫和爬行动物|कीड़े और सरीसृप|পোকামাকড় ও সরীসৃপ|الحشرات والزواحف|کیڑے اور رینگنے والے جانور',
    'kar': 'Kar ve kış oyunları|Snow and winter fun|Nieve y juegos de invierno|Neige et jeux d’hiver|Neve e brincadeiras de inverno|Снег и зимние забавы|雪和冬季游戏|बर्फ़ और सर्दियों के खेल|তুষার ও শীতের খেলা|الثلج وألعاب الشتاء|برف اور سردیوں کے کھیل',
    'yilbasi': 'Yılbaşı|New Year and holidays|Año Nuevo y fiestas|Nouvel An et fêtes|Ano-Novo e festas|Новый год и праздники|新年和节日|नया साल और त्योहार|নববর্ষ ও উৎসব|رأس السنة والأعياد|نیا سال اور تہوار',
    'sicak': 'Sıcacık ev|Cosy at home|Calentitos en casa|Bien au chaud à la maison|Quentinho em casa|Уютный дом|温暖的家|घर की गर्माहट|উষ্ণ ঘর|دفء البيت|گھر کی گرمی',
    'giysi': 'Kış giysileri|Winter clothes|Ropa de invierno|Vêtements d’hiver|Roupas de inverno|Зимняя одежда|冬季衣物|सर्दियों के कपड़े|শীতের পোশাক|ملابس الشتاء|سردیوں کے کپڑے',
    'kis-doga': 'Kış hayvanları ve doğa|Winter animals and nature|Animales y naturaleza en invierno|Animaux et nature en hiver|Animais e natureza no inverno|Зимние животные и природа|冬天的动物和自然|सर्दियों के जानवर और प्रकृति|শীতের প্রাণী ও প্রকৃতি|حيوانات الشتاء والطبيعة|سردیوں کے جانور اور فطرت',
    'karada': 'Karada|On the road|Por carretera|Sur la route|Na estrada|На дороге|路上的车|सड़क पर|রাস্তায়|على الطريق|سڑک پر',
    'is': 'Yardım ve iş araçları|Helpers and work vehicles|Vehículos de ayuda y de trabajo|Véhicules de secours et de travail|Veículos de ajuda e de trabalho|Спасатели и рабочие машины|救援和工程车|मदद और काम की गाड़ियाँ|সাহায্য ও কাজের গাড়ি|مركبات الإنقاذ والعمل|مدد اور کام کی گاڑیاں',
    'rayli': 'Raylı ve kablolu|Trains and cable cars|Trenes y teleféricos|Trains et téléphériques|Trens e teleféricos|Поезда и канатные дороги|火车和缆车|रेलगाड़ी और रोपवे|ট্রেন ও কেবল কার|القطارات والتلفريك|ریل گاڑیاں اور کیبل کار',
    'denizde': 'Denizde|On the water|En el agua|Sur l’eau|Na água|На воде|水上|पानी पर|পানিতে|على الماء|پانی پر',
    'havada': 'Havada ve uzayda|In the air and space|En el aire y el espacio|Dans les airs et l’espace|No ar e no espaço|В воздухе и в космосе|天空和太空|हवा और अंतरिक्ष में|আকাশে ও মহাকাশে|في الجو والفضاء|ہوا اور خلا میں',
    'meyveler': 'Meyveler|Fruits|Frutas|Fruits|Frutas|Фрукты|水果|फल|ফল|الفواكه|پھل',
    'sebzeler': 'Sebzeler ve yeşillikler|Vegetables and herbs|Verduras y hierbas|Légumes et herbes|Legumes e ervas|Овощи и зелень|蔬菜和香草|सब्ज़ियाँ और हरी पत्तियाँ|সবজি ও শাক|الخضروات والأعشاب|سبزیاں اور ہری پتیاں',
    'kuruyemis': 'Kuruyemiş ve tabaklar|Nuts and dishes|Frutos secos y platos|Fruits secs et assiettes|Castanhas e pratos|Орехи и блюда|坚果和小食|मेवे और व्यंजन|বাদাম ও খাবার|المكسرات والأطباق|میوے اور پکوان',
    'dino-tur': 'Dinozor türleri|Kinds of dinosaurs|Tipos de dinosaurios|Espèces de dinosaures|Tipos de dinossauros|Виды динозавров|恐龙种类|डायनासोर के प्रकार|ডাইনোসরের ধরন|أنواع الديناصورات|ڈائنوسار کی قسمیں',
    'dino-dunya': 'Dinozor dünyası|Dinosaur world|El mundo de los dinosaurios|Le monde des dinosaures|O mundo dos dinossauros|Мир динозавров|恐龙世界|डायनासोर की दुनिया|ডাইনোসরের জগৎ|عالم الديناصورات|ڈائنوسار کی دنیا',
    'dino-meslek': 'Meslekli dinozorlar|Dinosaurs at work|Dinosaurios con oficio|Dinosaures et métiers|Dinossauros e profissões|Динозавры и профессии|有职业的恐龙|काम करते डायनासोर|পেশাজীবী ডাইনোসর|ديناصورات في العمل|کام کرتے ڈائنوسار',
    'dino-oyun': 'Oyun, müzik ve spor|Play, music and sports|Juego, música y deporte|Jeux, musique et sport|Brincadeiras, música e esporte|Игры, музыка и спорт|游戏、音乐和运动|खेल, संगीत और कसरत|খেলা, গান ও খেলাধুলা|اللعب والموسيقى والرياضة|کھیل، موسیقی اور ورزش',
    'cicekler': 'Çiçekler|Flowers|Flores|Fleurs|Flores|Цветы|花朵|फूल|ফুল|الأزهار|پھول',
    'bahce': 'Bahçe, saksı ve buket|Garden, pots and bouquets|Jardín, macetas y ramos|Jardin, pots et bouquets|Jardim, vasos e buquês|Сад, горшки и букеты|花园、花盆和花束|बगीचा, गमले और गुलदस्ते|বাগান, টব ও তোড়া|الحديقة والأصص والباقات|باغ، گملے اور گلدستے',
    'cicekli': 'Çiçekli eşyalar|Things with flowers|Cosas con flores|Objets fleuris|Coisas com flores|Вещи с цветами|带花的物品|फूलों वाली चीज़ें|ফুলের জিনিস|أشياء مزينة بالزهور|پھولوں والی چیزیں',
    'kolay': 'Kolay|Easy|Fácil|Facile|Fácil|Легко|简单|आसान|সহজ|سهل|آسان',
    'orta': 'Orta|Medium|Medio|Moyen|Médio|Средне|中等|मध्यम|মাঝারি|متوسط|درمیانہ',
    'zor': 'Zor|Hard|Difícil|Difficile|Difícil|Сложно|困难|कठिन|কঠিন|صعب|مشکل',
    'en-zor': 'En zor|Hardest|Muy difícil|Très difficile|Muito difícil|Очень сложно|最难|सबसे कठिन|সবচেয়ে কঠিন|الأصعب|سب سے مشکل',
    't-hayvan': 'Hayvanlar|Animals|Animales|Animaux|Animais|Животные|动物|जानवर|প্রাণী|الحيوانات|جانور',
    't-kis': 'Kış|Winter|Invierno|Hiver|Inverno|Зима|冬天|सर्दी|শীত|الشتاء|سردی',
    't-tasit': 'Taşıtlar|Vehicles|Vehículos|Véhicules|Veículos|Транспорт|交通工具|गाड़ियाँ|যানবাহন|المركبات|گاڑیاں',
    't-meyve': 'Meyve ve sebze|Fruits and vegetables|Frutas y verduras|Fruits et légumes|Frutas e legumes|Фрукты и овощи|水果和蔬菜|फल और सब्ज़ियाँ|ফল ও সবজি|الفواكه والخضروات|پھل اور سبزیاں',
    't-dinozor': 'Dinozorlar|Dinosaurs|Dinosaurios|Dinosaures|Dinossauros|Динозавры|恐龙|डायनासोर|ডাইনোসর|الديناصورات|ڈائنوسار',
    't-cicek': 'Çiçekler|Flowers|Flores|Fleurs|Flores|Цветы|花朵|फूल|ফুল|الأزهار|پھول',
    't-diger': 'Şekiller ve eşyalar|Shapes and things|Formas y objetos|Formes et objets|Formas e objetos|Фигуры и предметы|形状和物品|आकृतियाँ और चीज़ें|আকার ও জিনিস|أشكال وأشياء|شکلیں اور چیزیں',
}
ADLAR = {k: dict(zip(_DILLER, v.split('|'))) for k, v in _ADLAR.items()}
assert all(len(v) == 11 for v in ADLAR.values())

# ---- Boyama türlerinde elle gruplama: grup -> öğe slug'ları (sıra = sayfadaki sıra) ----
_E = str.split
BOYAMA = {
    'hayvan-boyama': [
        ('evcil', _E('gerbil sinsila kobay kedi kopek tavsan domuz inek fare tavuk koyun ordek keci at horoz hamster kaz lama alpaka hindi kuzu civciv kangal-kopegi manda esek ordek-yavrusu yavru-kedi koc buzagi tay kopek-yavrusu dalmacyali ankara-kedisi kopek-kulubesi akvaryum yumakla-oynayan-kedi ahirdaki-at')),
        ('vahsi', _E('marmoset findik-faresi saz-kedisi bal-porsugu seker-planoru panda-yavrusu kum-kedisi kara-kurbagasi arap-tavsani kar-maymunu kakim sansar ay-ay saki-maymunu kuskus markhor yer-domuzu agac-kangurusu manul takin ekidna koati bilbi dikdik zurafa-yavrusu ceylan-yavrusu kanguru-yavrusu binturong galago numbat saiga pika fossa tazmanya-canavari gerenuk serval mara dag-sicani impala quokka oselo kinkaju kara-panter babun misk-okuzu lori emu antilop sempanze kanada-geyigi gekko gergedan-bocegi dingo gnu oklu-kirpi ucan-sincap vombat kapibara tarsiyer fil aslan ayi zurafa maymun tilki kirpi sincap zebra panda kanguru deve su-aygiri gergedan kaplan '
                     'kunduz koala geyik kurt tembel-hayvan goril rakun kostebek armadillo kizil-panda porsuk ceylan yarasa yaban-domuzu tapir karincayiyen okapi cita mirket bizon sirtlan vasak lemur yaban-kecisi kokarca yak cakal fil-yavrusu bal-yiyen-ayi kirpi-ailesi orangutan jaguar mandril karaca pangolin col-tilkisi puma karakulak gibon kaplan-yavrusu')),
        ('deniz', _E('zipzip-baligi uskumru dev-kalamar sardalya mersin-baligi kalkan-baligi levrek mercan yayin-baligi alabalik midye nautilus muren testere-baligi deniz-ejderi ay-baligi fener-baligi ucan-balik balina-kopekbaligi fok-yavrusu beluga deniz-inegi cekic-baligi orka aksolotl kurbaga balina ahtapot yengec yunus kopek-baligi denizanasi deniz-yildizi denizati istakoz vatoz '
                     'balon-baligi deniz-kaplumbagasi murekkep-baligi su-samuru karides japon-baligi ornitorenk deniz-aslani narval deniz-kestanesi palyaco-baligi kilic-baligi istiridye kaplumbaga-yavrusu ahtapot-yavrusu pirana')),
        ('kuslar', _E('atmaca florya sariasma alakarga kizil-ibis kerkenez guguk-kusu toy-kusu tarla-kusu bildircin cali-kusu marabu sulun bulbul sigircik kuyruksallayan bastankara culluk kasikci-kusu dodo hoatzin kakapo mandarin-ordegi kalao turako sekreter-kusu yalicapkini pabuc-gagali mavi-ayakli-sumsuk kizilgerdan nandu karabatak sumru ara-papagani akbaba albatros ibibik guvercin deniz-papagani kasuar baykus kus papagan flamingo tavus-kusu kartal devekusu pelikan tukan muhabbet-kusu kugu kakadu '
                      'sinek-kusu leylek karga kanarya agackakan serce marti kirlangic kivi-kusu keklik kumru saksagan kelaynak balikcil ari-kusu kus-yuvasi sahin ispinoz saka-kusu turna kus-banyosu')),
        ('bocekler', _E('guve agustos-bocegi geyik-bocegi komodo-ejderi akrep iguana ari salyangoz kaplumbaga timsah ugur-bocegi yilan karinca bukalemun kertenkele tirtil solucan '
                        'yusufcuk cekirge orumcek ates-bocegi kirkayak semender ari-kovani')),
    ],
    'kis-boyama': [
        ('kar', _E('kayakci-aslan kizakli-fil patenci-panda kardan-yilan kizakli-kunduz kayakci-sincap kizakli-zurafa patenci-kirpi kardan-timsah kardan-fare kardan-karga kardan-balik kardan-kertenkele kayakci-ordek patenci-kurbaga kizakli-koala kardan-fok kardan-mors kardan-karinca kardan-denizati kardan-tavuk kayakci-kirpi patenci-kaplumbaga kizakli-ordek kardan-kugu kardan-koyun kardan-ugur-bocegi kizakli-lama patenci-tilki kayakci-koala kar-kureyen-tavsan kardan-kartal kardan-kelebek kardan-pelikan kardan-ari kardan-inek kardan-ejderha kartopu-yuvarlayan-ayi patenci-fil kardan-tavus kardan-hipopotam kardan-horoz kardan-salyangoz kardan-yengec kizakli-baykus kayakci-maymun patenci-zurafa kardan-gergedan kardan-kopekbaligi kardan-kaplan kardan-papagan kizakli-kaplumbaga kayakci-kanguru patenci-ordek kardan-zebra kardan-tukan kardan-kunduz kizakli-kirpi kayakci-zurafa patenci-fok kardan-deve kar-kureyen-ayi kardan-maymun kardan-ordek kardan-kanguru patenci-ayi kizakli-kurbaga kartopu-yapan-penguen kardan-panda kardan-flamingo patenci-kedi kayakci-tavsan kizakli-panda kardan-lama kardan-tilki kardan-koala kayakci-kedi kizakli-sincap kar-tanesi-yakalayan-cocuk kar-botlu-ordek kardan-aslan kayakci-panda kizakli-tilki kayakci-fil kardan-yunus kizakli-fare kardan-adam kar-tanesi kizak paten kayak kartopu kar-kuregi kardan-kale kardan-adam-ailesi kayakci-ayi '
                   'kar-motosikleti kar-ayakkabisi penguen-paten kayak-gozlugu kardan-kedi buz-hokeyi kizakta-penguen '
                   'kayakci-tilki kartopu-atan-ayi kayak-teleferigi kardan-penguen kardan-tavsan buz-balikcisi '
                   'kar-melegi kardan-ayi kar-kaykayi kardan-baykus kardan-robot kizakta-cocuk kardan-tirtil kartopu-savasi kardan-kopek kardan-fil kar-semsiyesi patenci-cocuk kayak-atlama karda-yuruyus kardan-zurafa kar-kureyen-cocuk kardan-dinozor kardan-kaplumbaga kayak-evi kizakli-kopek karli-tren kizakli-ayi kayakci-penguen kardan-at kartopu-yapan-cocuk kayakci-cocuk kizakli-kedi kardan-kirpi buz-heykeli karli-salincak patenci-tavsan kardan-ahtapot kardan-balina kizak-yarisi kardan-adam-yapan-ayi kayakci-kurbaga kardan-sincap kizakli-tavsan kayakci-kopek kizakta-kardan-adam kardan-kurbaga')),
        ('yilbasi', _E('yilbasi-agaci hediye kar-kuresi zencefilli-kurabiye ziller havai-fisek kurabiye-tabagi '
                       'yilbasi-susu kis-cucesi fener mum yilbasi-corabi zencefilli-ev yilbasi-celengi yilbasi-yildizi yilbasi-treni geyikli-kizak hediye-acan-cocuk yilbasi-mektubu yilbasi-cicegi yilbasi-pazari yilbasi-feneri kis-perisi elma-sekeri')),
        ('sicak', _E('karli-sinema karli-otel karli-oyuncakci karli-berber karli-cicekci karli-kafe karli-hastane karli-muze karli-eczane karli-market karli-su-degirmeni karli-kutuphane karli-itfaiye karli-postane karli-okul karli-pastane karli-balkon karli-kameriye buz-fenerleri karli-mantarlar karli-kopek-kulubesi karli-bahce-kapisi karli-cit karli-karavan karli-kuyu karli-sera karli-ruzgar-turbini karli-atlikarinca karli-cesme karli-kamyonet karli-tren-istasyonu atli-kizak karda-kamp-atesi karli-telefon-kulubesi karli-kus-evi karli-bisiklet karli-otobus-duragi karli-tramvay karli-agac-evi somine-basinda-kedi karli-ciftlik karli-saat-kulesi sicak-kakao karli-ev somine kis-kulubesi sicak-corba termos karli-pencere soba buz-sarkitli-ev '
                     'sicak-su-torbasi battaniye odun-yigini termometre caydanlik kestane-arabasi battaniyeli-kedi '
                     'cay-bardagi iglo karli-sokak-lambasi karli-araba sut-ve-kurabiye kar-yagan-sehir kis-piknigi karli-posta-kutusu karda-cadir karli-ambar orgu-oren-nine buz-cicekleri kakao-icen-ayi karli-bank')),
        ('giysi', _E('eldiven bere atki kar-botu kis-kulakligi yun-corap kazak mont terlik kurklu-sapka')),
        ('kis-doga', _E('kutup-ayisi-yavrusu karda-geyik penguen kutup-ayisi fok kutup-tilkisi penguen-ailesi ren-geyigi karda-kus kar-baykusu mors '
                        'kar-tavsani husky kus-yemligi buzdagi kardinal-kusu kis-uykusu kis-sincabi karli-cam kis-agaci '
                        'kozalak karli-dag karli-orman kar-leopari uyuyan-kirpi karli-kopru buz-sarayi karli-deniz-feneri karli-koy buzda-balikci-kedi kar-gozluklu-baykus penguen-yavrusu atkili-zurafa teldeki-kuslar donmus-gol karda-kopek buz-magarasi kutup-kurdu karli-degirmen')),
    ],
    'tasit-boyama': [
        ('karada', _E('sepetli-bisiklet uzaktan-kumandali-araba karpuz-kamyonu bob-kizagi dort-kisilik-bisiklet surucusuz-araba frigorifik-kamyon arazoz hava-kizagi konser-kamyonu at-romorku teslimat-robotu nostaljik-otobus cicek-kamyoneti sinema-kamyoneti pazar-arabasi sarj-istasyonu pasta-kamyoneti pamuk-seker-arabasi kurtarma-cipi kitap-bisikleti piknik-arabasi esek-arabasi gunes-enerjili-araba yatik-bisiklet mars-gezgini el-arabasi carpisan-araba misir-arabasi elektrikli-otobus denge-bisikleti mopet dolmus tur-otobusu tekerlekli-sandalye kamp-romorku kahve-kamyoneti bisiklet-romorku elektrikli-kaykay kum-yelkenlisi tek-tekerlekli-bisiklet kanolu-araba bisiklet-parki dag-bisikleti gise garaj araba otobus bisiklet motosiklet karavan kaykay yaris-arabasi scooter fayton taksi '
                      'uc-tekerlekli-bisiklet cift-katli-otobus jip elektrikli-araba okul-otobusu golf-arabasi '
                      'tandem-bisiklet minibus tuk-tuk kurye-motoru atv klasik-araba sepetli-motor bebek-arabasi '
                      'dondurma-arabasi kamyonet limuzin karting pedalli-araba kum-arabasi tekerlekli-paten polis-motoru yuk-bisikleti canavar-kamyon tahta-araba cekcek dondurma-bisikleti itfaiye-motoru arazi-motosikleti troleybus havaalani-otobusu bisiklet-taksi posta-bisikleti yardimci-tekerlekli-bisiklet benzin-istasyonu oto-yikama simit-arabasi elektrikli-scooter otopark trafik-isigi otobus-duragi kagni')),
        ('is', _E('transpalet teleskopik-yukleyici tuz-serpme-araci mini-yukleyici yol-freze-makinesi agac-kesme-makinesi pulluklu-traktor hayvan-tasiyici cam-tasiyici kablo-makarasi-kamyonu mini-ekskavator sondaj-kamyonu hendek-kazici ilaclama-traktoru capa-makinesi havalimani-itfaiye-araci bagaj-bandi-araci ekim-makinesi saman-arabasi kazik-cakma-makinesi vidanjor pamuk-toplama-makinesi tekne-tasiyan-kamyon tomruk-kamyonu esya-asansoru tunel-acma-makinesi balya-makinesi ucak-cekici beton-pompasi yol-cizgi-araci itfaiye-istasyonu yuruyen-merdiven asansor akaryakit-tankeri itfaiye kamyon traktor kepce polis-arabasi ambulans cop-kamyonu forklift beton-mikseri vinc cekici '
                  'buldozer silindir tir kar-kureme-araci posta-arabasi damperli-kamyon bicerdover su-tankeri '
                  'cim-bicme-makinesi yol-supurgesi oto-tasiyici kitap-otobusu ambulans-helikopteri yemek-kamyonu bagaj-arabasi kar-paletlisi asfalt-makinesi buz-pisti-araci merdiven-araci maden-arabasi ekmek-kamyoneti sut-kamyonu greyder vincli-kamyon romorklu-traktor amfibi-arac sepetli-vinc konteyner-vinci')),
        ('rayli', _E('cift-katli-tramvay dag-treni rayli-bisiklet kar-kureme-treni atli-tramvay cift-katli-tren nostaljik-tren kablolu-tramvay drezin demiryolu-gecidi yuk-vagonu tren tramvay teleferik metro hizli-tren monoray dizel-lokomotif gezi-treni yuk-treni oyuncak-tren funikuler lunapark-treni sirk-treni tren-istasyonu buharli-lokomotif tunele-giren-tren yolcu-vagonu koprudeki-tren')),
        ('denizde', _E('yuzen-pazar-teknesi gunes-enerjili-tekne arastirma-gemisi dalgic-teknesi muz-botu korsan-gemisi iskele kutuphane-teknesi su-alti-scooteri fener-gemisi hastane-gemisi gulet kurek-teknesi tarak-gemisi deniz-ambulansi bataklik-teknesi jonk cop-toplama-teknesi vinc-gemisi tanker-gemisi hidrofoil sisme-bot yuk-mavnasi su-taksisi buz-yelkenlisi tekne-ev liman yelkenli denizalti vapur yelkenli-gemi kano balikci-teknesi jet-ski kargo-gemisi kayik yat gondol '
                       'sal surat-teknesi hava-yastikli-tekne su-bisikleti buzkiran-gemi romorkor carkli-vapur '
                       'itfaiye-botu katamaran feribot yelken-sorfu kurtarma-botu ucurtma-sorfu yolcu-gemisi kanal-teknesi deniz-otobusu dondurma-teknesi cam-tabanli-tekne kagit-gemi polis-botu batiskaf')),
        ('havada', _E('yuk-helikopteri mars-helikopteri pankartli-ucak akrobasi-ucagi cift-rotorlu-helikopter yelkenkanat hava-taksisi tarim-dronu kayakli-ucak girokopter hangar ucak-merdiveni ucak roket helikopter sicak-hava-balonu uzay-mekigi zeplin deniz-ucagi ay-araci planor yangin-ucagi uzay-istasyonu cift-kanatli-ucak drone parasut uzay-kapsulu ucan-araba yamac-parasutu kargo-ucagi roket-rampasi polis-helikopteri posta-ucagi itfaiye-helikopteri ilaclama-ucagi kagit-ucak kontrol-kulesi')),
    ],
    'meyve-sebze-boyama': [
        ('meyveler', _E('turunc seftali-agaci visne-agaci meyve-piramidi ekmek-agaci yassi-seftali visne agac-kavunu noni aki-meyvesi pitanga aronya goji gul-elmasi cherimoya pepino jabutikaba lukuma mirabel yuzu asai baobab-meyvesi marula agac-domatesi seker-elmasi yilan-meyvesi kan-portakali yenidunya kocayemis elma-dilimleri ayva-dali zeytin-kasesi dut-kasesi yaban-cilegi murver uvez sapodilla bergamot kahve-meyvesi feijoa hunnap yildiz-anason kudret-nari demirhindi bektasi-uzumu alic igde keciboynuzu altin-cilek kivano pomelo jaka-meyvesi longan nektarin kakao-meyvesi meyveli-yogurt durian mangostan meyveli-tart kuru-meyve-kasesi karpuz-kayigi avokado-ikizleri mango-agaci kivi-dilimleri hindistan-cevizi-agaci kiraz-kupesi kavun-sepeti meyve-dondurmasi elma armut cilek karpuz kiraz muz uzum ananas portakal limon nar avokado seftali kivi incir mango '
                        'ahududu ayva yaban-mersini erik kayisi dut ejder-meyvesi kavun hurma papaya karambola mandalina '
                        'bogurtlen lici greyfurt misket-limonu kizilcik trabzon-hurmasi guava kumkat carkifelek '
                        'frenk-uzumu musmula hindistan-cevizi meyve-agaci kusburnu rambutan meyve-sisi meyve-sandigi frenk-inciri uzum-asmasi limon-agaci cilek-sepeti muz-salkimi karpuz-dilimi elma-sepeti armut-agaci portakal-agaci kiraz-dali tropik-meyveler incir-agaci nar-agaci kavun-dilimi uzum-sepeti erik-dali meyve-kasesi cilek-tarlasi zeytin-agaci dut-agaci kurtlu-elma karpuz-tarlasi portakal-dilimleri muz-agaci ananas-evi ceviz-agaci hurma-agaci elma-toplama mandalina-sepeti nar-kasesi kayisi-agaci bogurtlen-calisi ananas-tarlasi limonlu-surahi')),
        ('sebzeler', _E('tarhun fasulye-filizi pirinc-tarlasi sarimsak-orgusu kimyon safran cavdar kisnis sumak kapari yenibahar karabiber kakule tarcin hardal kolza arpa dari kinoa melisa sakiz-kabagi kuzugobegi-mantari yulaf cay-bitkisi susam seker-pancari muz-cicegi kuzukulagi pirinc-basagi bugday-basagi vanilya chayote bambu-filizi lotus-koku wasabi kestane-kabagi romanesko acur golevez manyok borulce yaban-turpu edamame mor-havuc kirmizi-lahana alabas hindiba zerdecal cin-lahanasi semizotu kekik mercimek karalahana sebze-pizzasi patlican-tarlasi biber-saksisi sebze-cantasi turp-demeti lahana-tarlasi sera salyangozlu-marul havuc domates mantar patlican misir brokoli kabak biber salatalik sogan patates bezelye turp lahana '
                        'sarimsak fasulye karnabahar pancar enginar pirasa bamya kuskonmaz kereviz ispanak marul zencefil '
                        'tatli-patates brukselahanasi yesil-sogan maydanoz aci-biber nane rezene pazi kiraz-domates zeytin roka dereotu bakla salgam yer-elmasi tere seker-kamisi feslegen biberiye sebze-bahcesi domates-fidesi adacayi kabak-cicegi salata-kasesi tursu-kavanozu sebze-corbasi fasulye-sirigi havuc-tarlasi biber-dizisi kabak-arabasi sebze-sandigi pazar-tezgahi bostan-korkulugu patates-cuvali havuc-demeti mantar-sepeti kabak-tarlasi misir-tarlasi sebze-treni sebze-kamyonu sebze-adam domates-sepeti havuc-yiyen-tavsan mantar-evi patates-tarlasi sebze-el-arabasi')),
        ('kuruyemis', _E('kuru-domates-dizisi meyveli-smoothie kuru-dut muskat kuru-erik kirik-ceviz ceviz-sepeti pekan-cevizi brezilya-cevizi cam-fistigi mese-palamudu ay-cekirdegi kabak-cekirdegi leblebi kuru-kayisi kuru-incir kuru-uzum kuruyemis-tabagi makadamya kestane findik ceviz yer-fistigi badem antep-fistigi meyve-salatasi sebze-sepeti nohut limonata kaju portakal-suyu recel-kavanozu patlamis-misir limonata-standi')),
    ],
    'dinozor-boyama': [
        ('dino-tur', _E('uzun-boyunlu-dinozor buyuk-dinozor boynuzlu-dinozor sirti-dikenli-dinozor ucan-dinozor '
                        'tepeli-dinozor zirhli-dinozor deniz-dinozoru yelken-sirtli-dinozor kask-kafali-dinozor '
                        'ordek-gagali-dinozor')),
        ('dino-dunya', _E('dinozor-yumurtasi dinozor-yavrusu yanardag dinozor-yuvasi fosil dinozor-ve-palmiye gulen-dinozor '
                          'yumurtadan-cikan-dinozor dinozor-ayak-izi uyuyan-dinozor kosan-dinozor dinozor-ailesi '
                          'dinozor-iskeleti')),
        ('dino-meslek', _E('kalimbaci-dinozor kastanyetci-dinozor kontrbasci-dinozor kahveci-dinozor kus-evi-yapan-dinozor marakasci-dinozor hayvan-bakicisi-dinozor ukuleleci-dinozor origamici-dinozor mucit-dinozor yelkenci-dinozor kurye-dinozor orgucu-dinozor pamuk-sekerci-dinozor fener-bekcisi-dinozor tubaci-dinozor cim-bicen-dinozor yaprak-toplayan-dinozor kabin-gorevlisi-dinozor kus-gozlemcisi-dinozor hokeyci-dinozor limonataci-dinozor misirci-dinozor kondoktor-dinozor gazete-dagitan-dinozor cam-silen-dinozor bisiklet-tamircisi-dinozor astronot-dinozor bahcivan-dinozor itfaiyeci-dinozor pilot-dinozor doktor-dinozor '
                           'postaci-dinozor dalgic-dinozor bilim-insani-dinozor polis-dinozor ciftci-dinozor '
                           'fotografci-dinozor garson-dinozor marangoz-dinozor kaptan-dinozor ogretmen-dinozor '
                           'firinci-dinozor insaatci-dinozor cicekci-dinozor asci-dinozor dedektif-dinozor berber-dinozor veteriner-dinozor '
                           'kutuphaneci-dinozor terzi-dinozor kasif-dinozor arkeolog-dinozor dondurmaci-dinozor heykeltiras-dinozor makinist-dinozor supurgeci-dinozor tamirci-dinozor arici-dinozor yazar-dinozor boyaci-dinozor pizzaci-dinozor cankurtaran-dinozor akordeoncu-dinozor manav-dinozor saatci-dinozor elektrikci-dinozor tesisatci-dinozor hakem-dinozor hava-durumu-dinozor nakliyeci-dinozor kaleci-dinozor palyaco-dinozor dis-hekimi-dinozor otobus-soforu-dinozor kasiyer-dinozor balon-satici-dinozor kopek-gezdiren-dinozor kayikci-dinozor dans-eden-dinozor eczaci-dinozor geri-donusumcu-dinozor hemsire-dinozor coban-dinozor mimar-dinozor bilgisayarci-dinozor sekerci-dinozor bekci-dinozor oyuncakci-dinozor gozlukcu-dinozor oduncu-dinozor seramikci-dinozor madenci-dinozor pinpongcu-dinozor bowlingci-dinozor kunduraci-dinozor flutcu-dinozor orkestra-sefi-dinozor rehber-dinozor cambaz-dinozor muhabir-dinozor cilingir-dinozor saksafoncu-dinozor arpci-dinozor badmintoncu-dinozor halterci-dinozor beyzbolcu-dinozor parasutcu-dinozor taksici-dinozor dokumaci-dinozor ormanci-dinozor pastaci-dinozor trambolinci-dinozor eskrimci-dinozor hentbolcu-dinozor ksilofoncu-dinozor viyolonselci-dinozor simitci-dinozor cayci-dinozor yonetmen-dinozor kuklaci-dinozor kitapci-dinozor')),
        ('dino-oyun', []),  # varsayılan: listede olmayan dinozorlar
    ],
    'cicek-boyama': [
        ('cicekler', []),  # varsayılan: listede olmayan çiçekler
        ('bahce', _E('egrelti-otu hasir-saksi pampas-otu jakaranda deve-tabani aloe bonsai sinekkapan tohum-paketi dikey-bahce saksida-cicek cicek-bahcesi buket cicekli-dal cicekli-vazo cicek-sepeti sulama-kabi kir-cicekleri '
                     'cicek-taci kaktus cicekli-kaktus sukulent filiz yonca pamuk erguvan kina-cicegi lale-tarlasi aynisefa aycicegi-tarlasi gelincik-tarlasi funda lavanta-tarlasi nilufer-golu cicek-dukkani')),
        ('cicekli', _E('cicekli-inek cicekli-hamak cicekli-denizyildizi cicekli-kugu cicekli-koala cicekli-karavan cicekli-geyik cicekli-at cicekli-tilki cicekli-panda cicekli-deve kelebek arili-cicek kelebekli-cicek kovanli-cicek cicek-saati cicek-kolye papatya-zinciri kelebekli-bahce cicek-perisi cicekli-teraryum')),  # + cicekli-* hepsi
    ],
}
VARSAYILAN = {'dinozor-boyama': 'dino-oyun', 'cicek-boyama': 'cicekler'}

TEMALAR = [('hayvan-boyama', 't-hayvan'), ('kis-boyama', 't-kis'), ('tasit-boyama', 't-tasit'),
           ('meyve-sebze-boyama', 't-meyve'), ('dinozor-boyama', 't-dinozor'), ('cicek-boyama', 't-cicek')]


def _seviye_grubu(kisa, dort=False):
    for on, g in [('En kolay', 'kolay'), ('En zor', 'en-zor' if dort else 'zor'), ('Kolay', 'kolay'),
                  ('Orta', 'orta'), ('Zor', 'zor')]:
        if kisa.startswith(on):
            return g
    return 'kolay'


def _cizim(oge):
    islev, arg = oge[3]
    if islev == 'boyama':
        return arg
    if islev in ('noktalar_oto', 'sayili_oto', 'labirent'):
        return arg[0]
    if islev in ('simetri', 'adim_adim'):
        return arg
    return arg[0] if isinstance(arg, (tuple, list)) and arg and isinstance(arg[0], str) else None


def gruplar(tur, turler):
    """[(anahtar, [öğeler])] — boş gruplar atlanır. turler: bütün türler (tema bulmak için)."""
    s = tur['slug']
    ogeler = tur['ogeler']
    if s in BOYAMA:
        sira = BOYAMA[s]
        yer = {o: g for g, liste in sira for o in liste}
        out = {g: [] for g, _ in sira}
        for o in ogeler:
            g = yer.get(o[0])
            if g is None and s == 'cicek-boyama' and o[0].startswith('cicekli'):
                g = 'cicekli'
            g = g or VARSAYILAN.get(s)
            if g is None:
                raise KeyError(f'{s}/{o[0]}: grubu yok; arac/etkinlik_grup.py BOYAMA listesine ekle')
            out[g].append(o)
        return [(g, out[g]) for g, _ in sira if out[g]]
    if s == 'mandala-boyama' or s == 'labirent':
        dort = s == 'labirent'
        anahtarlar = ['kolay', 'orta', 'zor', 'en-zor'] if dort else ['kolay', 'orta', 'zor']
        out = {g: [] for g in anahtarlar}
        for o in ogeler:
            out[_seviye_grubu(o[4], dort)].append(o)
        return [(g, out[g]) for g in anahtarlar if out[g]]
    # bulmaca türleri: çizimin teması
    tema = {}
    for bs, tk in TEMALAR:
        for t in turler:
            if t['slug'] == bs:
                for o in t['ogeler']:
                    tema.setdefault(o[3][1], tk)
    anahtarlar = [tk for _, tk in TEMALAR] + ['t-diger']
    out = {g: [] for g in anahtarlar}
    for o in ogeler:
        out[tema.get(_cizim(o), 't-diger')].append(o)
    return [(g, out[g]) for g in anahtarlar if out[g]]


def ad(anahtar, dil):
    return ADLAR[anahtar][dil]
