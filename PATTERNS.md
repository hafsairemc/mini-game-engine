# Kullanilan Tasarim Oruntuleri

## Faz 1: Factory Method

**Nerede:** `src/factory/entity_factory.py`

**Neden:** Baslangic kodunda nesne yaratma islemi GameEntity sinifinin __init__ metodunda ve Game.create_entity metodunda if-else zincirleriyle yapiliyordu. Her yeni entity tipi eklendiginde birden fazla yeri degistirmek gerekiyordu.

**Ne Kazandik:**
- Nesne yaratma tek bir yerde (EntityFactory) merkezilesti
- Her entity tipi kendi sinifinda kendi davranisini tanimladi
- Yeni entity tipi eklemek icin sadece yeni sinif yazip factory'ye eklemek yeterli

**Oncesi:** Tek GameEntity sinifi, if-else ile tip kontrolu
**Sonrasi:** Abstract GameEntity + Player, Enemy, Item alt siniflari + EntityFactory

---

## Faz 2: Decorator Pattern

**Nerede:** `src/decorator/`

**Neden:** Oyuncuya dinamik olarak zirh, hiz bonusu, hasar artisi gibi ozellikler eklemek istedik. Her kombinasyon icin yeni sinif yazmak yerine Decorator ile runtime'da sarmaladik.

**Ne Kazandik:**
- Mevcut entity siniflarini degistirmeden yeni ozellikler eklenebildi
- Birden fazla decorator ustuste uygulanabildi (zirh + hiz + hasar)
- Yeni bir guclendiric eklemek icin sadece yeni decorator sinifi yazmak yeterli

**Decorator Siniflari:**
- ArmorDecorator: Savunma artirici
- SpeedBoostDecorator: Hiz artirici
- DamageBoostDecorator: Saldiri gucu artirici

---

## Faz 2: Facade Pattern

**Nerede:** `src/facade/game_facade.py`

**Neden:** Oyun kurulumu icin Game, EntityFactory, Decorator gibi birden fazla alt sistemle calismak gerekiyordu. GameFacade ile bunlari tek bir basit arayuz arkasina gizledik.

**Ne Kazandik:**
- Kullanici (main.py) karmasik alt sistemleri bilmek zorunda degil
- Oyun kurulumu tek satirda (setup_game)
- Guclendiric ekleme basitlestirildi

---

## Faz 3: Strategy Pattern

**Nerede:** `src/strategy/`

**Neden:** Dusman ve oyuncu saldiri davranislari sabit kodlanmisti. Farkli saldiri tipleri (yakin dovus, uzak, buyu) icin if-else kullaniliyordu. Strategy pattern ile her saldiri tipini ayri sinifa tasidik.

**Ne Kazandik:**
- Runtime'da saldiri stratejisi degistirilebilir
- Yeni saldiri tipi eklemek icin mevcut kodu degistirmeye gerek yok (OCP)
- Her strateji bagimsiz olarak test edilebilir

**OCP Gosterimi:** Yeni bir saldiri stratejisi (ornegin FireAttack) eklemek icin:
1. `strategy/fire_attack.py` olustur
2. `AttackStrategy` implement et
3. Hicbir mevcut dosyayi degistirmeden kullan

---

## Faz 3: Observer Pattern

**Nerede:** `src/observer/`

**Neden:** Oyunda olaylar (dusman oldu, esya toplandi) olustugunda farkli sistemlerin (skor, log) haberdar olmasi gerekiyordu. Observer ile gevsek bagli bir event sistemi kurduk.

**Ne Kazandik:**
- Player sinifi skor veya log sistemini bilmek zorunda degil
- Yeni listener eklemek icin mevcut kodu degistirmeye gerek yok
- Event sistemi genisletilebilir (ornegin ses sistemi eklenebilir)

**Observer Siniflari:**
- GameEventManager: Olaylari yonetir (subscribe/notify)
- ScoreManager: Skor hesaplar
- GameLogger: Olaylari kaydeder
