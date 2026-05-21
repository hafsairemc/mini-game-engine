# Faz 3 - AI Log

## Pair Programming Oturumu

Bu fazda AI ile yaklasik 35 dakika pair programming yaptim. Strategy ve Observer pattern'leri ustune tartistik.

### Tartisilan Konular

**1. Strategy Pattern icin Saldiri Sistemi**

AI'a mevcut saldiri kodunu gosterdim. Enemy ve Player siniflarinda saldiri mantigi sabit kodlanmisti. AI, Strategy pattern ile her saldiri tipini (yakin dovus, uzak saldiri, buyu) ayri sinif olarak tanimlamayi onerdi.

Ben de ayni fikirdeyim. Ustelik bu sayede runtime'da strateji degisimi mumkun oluyor. Ornegin bir dusman yakin mesafede melee, uzak mesafede ranged kullanabilir.

**2. Observer Pattern icin Olay Sistemi**

AI, oyun olaylarini (dusman oldu, esya toplandi) merkezi bir event sistemiyle yonetmeyi onerdi. Ben bunu ScoreManager ve GameLogger olarak ikiye ayirdim.

AI baslangicta tum event logic'i Game sinifina koymami onerdi ama ben bunu kabul etmedim. GameEventManager ayri bir sinif olarak daha temiz cunku Game sinifinin gorevi entity yonetmek, event yonetmek degil.

**3. OCP (Open/Closed Principle) Gosterimi**

AI ile OCP'nin nerede gosterilecegini tartistik. Sonuc: yeni bir AttackStrategy eklemek icin mevcut kodu degistirmeye gerek yok. Sadece yeni sinif yazilip factory'ye veya dogrudan entity'ye verilir.

Ornek: `FireAttack` adinda yeni bir strateji eklemek icin:
- `strategy/fire_attack.py` dosyasi olustur
- `AttackStrategy` sinifini implement et
- Hicbir mevcut dosyayi degistirmeden kullan

### AI Nerede Yanildi?

AI, Observer pattern icin Python'un built-in `__subclasshook__` ve `register` mekanizmalarini kullanmami onerdi. Bu gereksiz bir karmasiklik eklerdi ve okunabilirligi azaltirdi. Basit bir subscribe/notify mekanizmasi bu proje icin yeterli.

Ayrica AI, tum strategy siniflarini tek dosyada tutmami onerdi. Ben her sinifi ayri dosyada tuttum cunku proje buyudukce bu daha yonetilebilir olur.

### "AI olmadan bu faz ne kadar surerdi?"

AI olmadan bu faz muhtemelen 3-4 saat surerdi. AI ile 1.5 saate indim. En buyuk kazanim, pattern seciminde hizli karar vermek oldu. Ancak AI'in OCP ornegi konusundaki ilk onerisi yanilticiydi - mevcut koda dokunmadan genisletmeyi tam olarak gostermiyordu. Bunu kendim duzeltmem gerekti.
