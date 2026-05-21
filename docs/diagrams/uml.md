# UML Diyagramlari

## Faz 0 - Oncesi (Baslangic Kodu)

```
+----------------------------------+
|          GameEntity              |
+----------------------------------+
| - entity_type: str               |
| - name: str                     |
| - x, y: int                     |
| - health: int                   |
| - attack_power: int             |
| - speed: int                    |
| - defense: int                  |
| - is_alive: bool                |
| - score: int                    |
| - inventory: list               |
+----------------------------------+
| + update()                       |
| + render()                       |
| + move(dx, dy)                   |
| + attack(target)                 |
| + interact(target)               |
| + take_damage(amount)            |
+----------------------------------+
       (if-else ile tip kontrolu)

+----------------------------------+
|            Game                  |
+----------------------------------+
| - entities: list                 |
+----------------------------------+
| + create_entity(type,name,x,y)  |
| + find_player()                  |
| + find_enemies()                 |
| + update()                       |
| + render()                       |
+----------------------------------+
```

## Faz 1 - Factory Method Sonrasi

```
    +---------------------+
    |  GameEntity (ABC)   |
    +---------------------+
    | - name, x, y        |
    | - health, defense   |
    | - attack_power      |
    +---------------------+
    | + update()          |
    | + render()          |
    | + move(dx,dy)       |
    +---------------------+
       /      |       \
      /       |        \
+---------+ +-------+ +------+
| Player  | | Enemy | | Item |
+---------+ +-------+ +------+
|+attack()| |+attack| |+apply|
|+interact| |       | |Effect|
+---------+ +-------+ +------+

+------------------+
| EntityFactory    |
+------------------+
|+create_entity()  |
+------------------+
```

## Faz 2 - Decorator + Facade Sonrasi

```
GameEntity (ABC)
       |
       +--- Player
       |
       +--- Enemy
       |
       +--- Item
       |
       +--- EntityDecorator
                |
                +--- ArmorDecorator
                |
                +--- SpeedBoostDecorator
                |
                +--- DamageBoostDecorator

+------------------+       +--------+
|   GameFacade     |------>|  Game  |
+------------------+       +--------+
|+setup_game()     |
|+add_armor()      |------>EntityFactory
|+add_speed_boost()|
|+add_damage_boost()|----->Decorators
|+show_status()    |
+------------------+
```

## Faz 3 - Strategy + Observer Sonrasi

```
<<interface>>                <<interface>>
AttackStrategy               GameEventListener
+execute(att,tar)            +on_event(type,data)
      |                            |
      +--- MeleeAttack             +--- ScoreManager
      +--- RangedAttack            +--- GameLogger
      +--- MagicAttack

GameEventManager
+subscribe(type, listener)
+unsubscribe(type, listener)
+notify(type, data)

Player ----uses----> AttackStrategy
Player ----uses----> GameEventManager
Enemy  ----uses----> AttackStrategy
```
