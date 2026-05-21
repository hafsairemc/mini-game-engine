from entity.game_entity import GameEntity
from strategy.melee_attack import MeleeAttack


class Enemy(GameEntity):
    def __init__(self, name, x, y, health=50, attack_strategy=None):
        super().__init__(name, x, y, health)
        self.attack_power = 8
        self.speed = 3
        self.defense = 1
        self.attack_strategy = attack_strategy or MeleeAttack()

    def set_attack_strategy(self, attack_strategy):
        self.attack_strategy = attack_strategy

    def update(self):
        if self.health <= 0:
            self.is_alive = False
            print(self.name + " yenildi!")
        else:
            self.x += 1

    def render(self):
        if self.is_alive:
            print("[DUSMAN] " + self.name + " HP:" + str(self.health) + " Poz:(" + str(self.x) + "," + str(self.y) + ")")

    def move(self, dx, dy):
        self.x += dx * self.speed
        self.y += dy * self.speed

    def attack(self, target):
        if not self.is_alive:
            print(self.name + " saldiramaz, cunku yenildi!")
            return
        decorated_target = target
        if hasattr(target, "_root_entity"):
            target = target._root_entity()
        if not target.is_alive:
            print(target.name + " zaten yenildi!")
            return
        self.attack_strategy.execute(self, target)
        if target.health <= 0:
            target.is_alive = False
            print(target.name + " oldu!")
        if hasattr(decorated_target, "_sync_from_entity"):
            decorated_target._sync_from_entity()
