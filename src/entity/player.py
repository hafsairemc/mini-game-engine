from entity.game_entity import GameEntity
from strategy.melee_attack import MeleeAttack


class Player(GameEntity):
    def __init__(self, name, x, y, attack_strategy=None, event_manager=None):
        super().__init__(name, x, y, 100)
        self.attack_power = 10
        self.speed = 5
        self.defense = 2
        self.score = 0
        self.inventory = []
        self.attack_strategy = attack_strategy or MeleeAttack()
        self.event_manager = event_manager

    def set_attack_strategy(self, attack_strategy):
        self.attack_strategy = attack_strategy

    def set_event_manager(self, event_manager):
        self.event_manager = event_manager

    def update(self):
        if self.health <= 0:
            self.is_alive = False
            print(self.name + " oldu!")

    def render(self):
        if self.is_alive:
            print("[OYUNCU] " + self.name + " HP:" + str(self.health) + " Poz:(" + str(self.x) + "," + str(self.y) + ") Skor:" + str(self.score))

    def move(self, dx, dy):
        self.x += dx * self.speed
        self.y += dy * self.speed

    def attack(self, target):
        if not target.is_alive:
            print(target.name + " zaten yenildi!")
            return
        self.attack_strategy.execute(self, target)
        if target.health <= 0:
            target.is_alive = False
            if self.event_manager:
                self.event_manager.notify("enemy_killed", {
                    "player": self.name,
                    "enemy": target.name
                })
            else:
                self.score += 10
                print(target.name + " yenildi! +10 puan")

    def interact(self, target):
        if hasattr(target, 'entity_label') and target.entity_label == "item":
            self.inventory.append(target.name)
            target.is_alive = False
            print(self.name + " " + target.name + " aldi!")
            target.apply_effect(self)
            if self.event_manager:
                self.event_manager.notify("item_collected", {
                    "player": self.name,
                    "item": target.name
                })
        else:
            print("Bu nesne ile etkilesim kurulamaz!")
