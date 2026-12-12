# Ayşe Nur Destan - Baykar Staj Hazırlık Çalışmalarım

Merhaba,Ben Ayşe Nur Yazılım geliştirme ve Python becerilerimi pekiştirmek ve yeni şeyler öğrenmek adına bu depoyu oluşturdum. Burada Baykar staj sürecine hazırlanırken yaptığım günlük kodlama alıştırmalarını ve öğrendiğim konuları düzenli olarak paylaşıyorum.

## Hafta 1
- **gun01_kurulum:** Python çalışma ortamının kurulumu ve ilk kod denemeleri yapıldı.
- **gun02_tekrar:** Değişkenler,Programlanma Mantığı dersinde öğrendiğimiz veri tipleri ve temel Python kavramları tekrar edildi.
- **gun03_kosullar:** Karar yapıları ve koşullu ifadeler (`if`, `elif`, `else`) çalışıldı.
- **gun04_while:** Koşula bağlı tekrar eden işlemler için `while` döngüsü ve `break` kullanımı öğrenildi.
- **gun05_for:** Belirli aralıklarda işlem yapmak için `for` döngüsü ve `range()` fonksiyonu uygulandı.
- **gun06_problemler:** Öğrenilen döngü ve koşul yapılarıyla algoritma problemleri çözüldü.
- **gun07_git_random:** Git geçmişi inceleme komutları (` git status`, ` git log --oneline`, ` git diff`) ve  `random` modülü çalışıldı.
- **proje_tahmin_oyunu:**1 ile 100 arasında bilgisayara sayı tutturup tahmin etme oyunu yapıldı(`while`,`break`,`random`,`randint`,`isdigit()`)çalışıldı.
## Kodlar Nasıl Çalıştırılır?
İlgili günün klasörüne gidip terminale aşağıdaki komutu yazarak Python dosyalarını çalıştırabilirsiniz:

```bash
python dosya_adi.py
```
## 🎲 Sayı Tahmin Oyunu

**Oyun Ne Yapıyor?**  
Bilgisayarın 1 ile 100 arasında rastgele tuttuğu sayıyı, verilen ipuçlarıyla **7 deneme hakkı** içinde bulmaya çalıştığınız konsol tabanlı bir Python oyunudur.

**Özellikleri:**
* **Rastgele Sayı & İpuçları:** Her oyunda yeni sayı tutar; *"Daha büyük"* veya *"Daha küçük"* şeklinde yönlendirir.
* **7 Hak Sınırı:** 7 denemede bulunamazsa oyunu bitirir ve doğru sayıyı gösterir.
* **Hata Kontrolü (`isdigit`):** Sayı yerine harf girildiğinde program çökmez, uyarı verir.
* **Tekrar Oynama:** Oyun sonunda `evet/hayır` seçeneği ile yeniden başlatılabilir.

**Nasıl Çalıştırılır?**  
Terminalde proje klasörüne gelip aşağıdaki komutu çalıştırın:
```bash
python oyun.py
```

