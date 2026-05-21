# Mini Oyun Motoru

**Konu:** C - Mini Oyun Motoru

Bu konuyu sectim cunku oyun gelistirme hem eglenceli hem de tasarim oruntuleri icin cok uygun bir alan. Oyun nesnelerinin farkli davranislari, dinamik ozellik ekleme ihtiyaci ve olay yonetimi gibi konular bircok tasarim oruntusunu dogal olarak gerektiriyor.

## Proje Hakkinda

Basit bir metin tabanli mini oyun motoru. Oyuncu, dusmanlar ve esyalar ile kucuk bir savas simulasyonu calistirir.

Projenin amaci, baslangictaki if-else yogun ve tek sinifa yuklenmis oyun nesnesi yapisini asama asama tasarim oruntuleriyle daha genisletilebilir hale getirmektir.

## Kullanilan Tasarim Oruntuleri

- **Factory Method:** `EntityFactory`, oyuncu/dusman/esya nesnelerinin olusturulmasini merkezi hale getirir.
- **Decorator:** Oyuncuya runtime'da zirh, hiz ve hasar bonusu ekler.
- **Facade:** Oyun kurulumunu, entity olusturmayi ve alt sistemleri tek bir basit arayuz arkasinda toplar.
- **Strategy:** Oyuncu ve dusman saldiri davranislarini degistirilebilir hale getirir.
- **Observer:** Esya toplama ve dusman yenme olaylarini skor ve log sistemlerine gevsek bagli sekilde bildirir.

## Mimari Diyagram

Detayli UML diyagramlari icin: [`docs/diagrams/uml.md`](docs/diagrams/uml.md)

```mermaid
classDiagram
    GameFacade --> Game
    Game --> EntityFactory
    EntityFactory --> Player
    EntityFactory --> Enemy
    EntityFactory --> Item

    GameEntity <|-- Player
    GameEntity <|-- Enemy
    GameEntity <|-- Item
    GameEntity <|-- EntityDecorator
    EntityDecorator <|-- ArmorDecorator
    EntityDecorator <|-- SpeedBoostDecorator
    EntityDecorator <|-- DamageBoostDecorator

    Player --> AttackStrategy
    Enemy --> AttackStrategy
    AttackStrategy <|.. MeleeAttack
    AttackStrategy <|.. RangedAttack
    AttackStrategy <|.. MagicAttack

    Player --> GameEventManager
    GameEventManager --> GameEventListener
    GameEventListener <|.. ScoreManager
    GameEventListener <|.. GameLogger
```

## Nasil Calistirilir

```bash
cd src
python main.py
```

Alternatif olarak repository kok dizininden:

```bash
python src/main.py
```
