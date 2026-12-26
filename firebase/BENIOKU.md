# ressamim.com → Firebase Hosting

Site bugün GitHub Pages'te (1 GB önerilen sınırın üstünde, 1,13 GB). Bu klasör siteyi
Oguz'un Blaze planındaki Firebase projesine taşımak için hazırlandı. **Değişken açılmadan
hiçbir şey çalışmaz; canlı alan adı ayrıca onayla taşınır.**

## Ne yapıyor
- `firebase.json`: `_yayin/` klasörünü sunar. `/yol` → `/yol/` (301), `index.html`,
  kendi `404.html` sayfamız, PDF/PNG için 7 gün önbellek. GitHub Pages ile aynı davranış.
- `firebase/haric.txt`: yüklenmeyecekler (arac/, .github/, *.py, CNAME...).
- `.github/workflows/firebase.yml`: main'e her push'ta klasörü hazırlar ve yükler.
  Firebase dosyaları özetle karşılaştırır, yalnız değişenler gider (günlük parti ~40 MB).
- Yerelde Firebase emülatörüyle denendi: ana sayfa, alt sayfalar, 301, 404, sitemap,
  robots, IndexNow anahtarı, PDF.

## Oguz'un adımları
1. Firebase konsolunda kullanılacak projeyi seç (yoksa "ressamim" adıyla aç). Proje kimliğini Claude'a söyle.
2. Hosting'i aç (Hosting > Başlayın; komut satırı adımlarını atla).
3. Google Cloud konsolu > IAM > Hizmet hesapları: yeni hesap, rol **Firebase Hosting Admin**
   (+ **API Keys Viewer**), JSON anahtar indir.
4. GitHub > ressamim-site > Settings > Secrets and variables > Actions:
   - Secret `FIREBASE_SERVICE_ACCOUNT` = JSON dosyasının içeriği
   - Variable `FIREBASE_PROJE` = proje kimliği
   - Variable `FIREBASE_ETKIN` = `true`
5. Actions > Firebase Hosting > Run workflow. Site `<proje>.web.app` adresinde açılır; Claude kontrol eder.
6. (Ayrı onayla) Hosting > Özel alan adı ekle: ressamim.com ve www (www → çıplak yönlendirme).
   Firebase'in verdiği A/TXT kayıtları METUnic'e eklenir. **Search Console TXT kaydı SİLİNMEZ.**
   Eski GitHub Pages kayıtları Firebase sertifikası hazır olunca kaldırılır.
7. Hosting > Sürüm geçmişi: saklanacak sürümü 5 yap (eski sürümler depolamaya sayılır).

## Maliyet (Blaze)
- Depolama 10 GB'a kadar ücretsiz, sonra GB başına 0,026 $/ay. Site ~1,3 GB.
- Aktarım ayda 10 GB ücretsiz, sonra GB başına 0,15 $. PDF başına ~100–300 KB:
  ayda ~50 bin PDF indirmesi ≈ 10 GB.
- Google Cloud Faturalandırma > Bütçeler: 5 $ bütçe uyarısı kurulması önerilir.
