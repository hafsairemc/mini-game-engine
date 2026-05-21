# Faz 1 - AI Log

## AI'a Sorulan Soru

**Prompt:** "Bu mini oyun motorunda GameEntity sinifi tek bir sinif olarak tum entity tiplerini yonetiyor ve if-else ile tip kontrolu yapiliyor. Bu nesne yaratma sorununu cozmek icin hangi creational pattern uygun olur? Kod ornegi goster."

## AI'in Yaniti (Ozet)

AI, Factory Method pattern onerdi. Temel onerileri:
- GameEntity sinifini abstract base class yap
- Her entity tipi (Player, Enemy, Item) icin ayri sinif olustur
- EntityFactory sinifi ile nesne yaratmayi merkezilestir
- Boylece yeni entity tipi eklemek icin sadece yeni sinif + factory'ye bir satir eklemek yeterli olur

AI ayrica Abstract Factory pattern'i de onerdi ama ben bunu gereksiz buldim cunku sadece tek bir urun ailesi var (entity'ler). Abstract Factory birden fazla iliskili urun ailesi oldugunda mantikli.

## Ne Uyguladim

Factory Method pattern uyguladim. AI'in ornegine benzer ama bazi farklar var:
- AI entity_label yerine isinstance kontrolu onerdi, ben entity_label kullandim cunku daha basit
- AI ayri factory siniflarini onerdi (PlayerFactory, EnemyFactory) ama ben tek bir EntityFactory kullandim cunku proje kucuk
- Item sinifindaki apply_effect metodunu ben ekledim, AI bunu ayri bir strategy olarak onerdi ama faz 1 icin fazla karmasik olurdu

## Sonuc

Factory Method ile nesne yaratma merkezi bir yere tasindi. Yeni entity tipi eklemek artik cok daha kolay. Eski koddaki gibi her metotta if-else eklemek yerine sadece yeni sinif yazmak yeterli.
