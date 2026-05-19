# Tasarım Sorunları Analizi

## Tespit Edilen Sorunlar

### 1. God Class (Tanri Sinif)
GameEntity sinifi hem oyuncu, hem dusman, hem esya mantigi iceriyor. Tek bir sinif her seyi yapmaya calisiyor. Bu sinif cok buyuk ve yonetilmesi zor.

### 2. If-Else Zincirleri
Her metodda entity_type kontrolu yapiliyor. update(), render(), move(), attack(), interact() hepsinde ayni if-else yapisi tekrarlaniyor. Yeni bir entity tipi eklemek icin tum metodlari degistirmek gerekiyor.

### 3. String Tabanli Tip Kontrolu
entity_type alani string olarak tutuluyor ("player", "enemy", "item"). Yanlis yazim durumunda hata almiyoruz, sessizce hatali calisma olusabilir. Polimorfizm yerine string karsilastirma kullaniliyor.

### 4. Nesne Yaratma Mantigi Dagitilmis
GameEntity.__init__ icinde de, Game.create_entity icinde de tip kontrolu ve ozellik atamasi var. Ayni mantik iki yerde tekrarlaniyor. Yeni bir entity tipi eklemek icin iki farkli yeri degistirmek gerekiyor.

### 5. Open/Closed Prensibinin Ihlali
Yeni bir entity tipi (ornegin "boss" veya "npc") eklemek icin mevcut kodun bircok yerini degistirmek gerekiyor. Sistem genisletmeye kapali, degisiklige acik.

### 6. Esya Etkilesim Mantigi Sabit Kodlanmis
interact() metodunda esya isimleri ("Can Iksiri", "Kilic", "Kalkan") sabit kodlanmis. Yeni bir esya eklemek icin interact metodunu degistirmek gerekiyor.

### 7. Sorumluluk Karisikligi
GameEntity sinifi hem veri tutuyor, hem is mantigi calistiriyor, hem ekrana yazdiriyor. Tek Sorumluluk Prensibine (SRP) aykiri.

---

## AI Analizi

AI'a (Claude) kodu gosterdim ve su prompt'u sordum:

**Prompt:** "Bu kodda hangi tasarim sorunlarini goruyorsun? Hangi tasarim oruntuleri bu sorunlari cozebilir? Her sorun icin kisa bir aciklama yaz."

**AI'in Tespitleri:**
- God Class sorunu: GameEntity her sey icin kullaniliyor → Factory Method ve polimorfizm ile cozulebilir
- If-else zincirleri: Strategy pattern ile davranis farkliliklari ayrilabilir
- Nesne yaratma: Factory Method ile merkezilestirilebilir
- Esya sistemi: Decorator pattern ile dinamik ozellik ekleme yapilabilir
- Olay yonetimi yok: Observer pattern ile gevşek bagli bir event sistemi kurulabilir
- Sabit kodlanmis davranislar: Strategy pattern ile degistirilebilir yapilar olusturulabilir

**Karsilastirma:**
Benim tespit ettigim sorunlar ile AI'in tespitleri buyuk olcude ortusuyor. Ben daha cok SOLID prensiplerinin ihlallerine odaklanirken, AI daha cok hangi pattern'in nereye uyacagina odaklandi. AI'in olay yonetimi eksikligi tespiti benim listemde yoktu, bu iyi bir ek oldu. Ote yandan ben string tabanli tip kontrolu sorununu daha detayli tanimladim, AI bunu genel olarak if-else sorunu altinda degerlendirdi.
