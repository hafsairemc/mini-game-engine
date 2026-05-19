from entity.game_entity import GameEntity


class Player(GameEntity):
    def __init__(self, name, x, y):
        super().__init__(name, x, y, 100)
        self.attack_power = 10
        self.speed = 5
        self.defense = 2
        self.score = 0
        self.inventory = []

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
        damage = self.attack_power - target.defense
        if damage < 0:
            damage = 0
        target.health -= damage
        print(self.name + " " + target.name + " icin " + str(damage) + " hasar verdi!")
        if target.health <= 0:
            target.is_alive = False
            self.score += 10
            print(target.name + " yenildi! +10 puan")

    def interact(self, target):
        if hasattr(target, 'entity_label') and target.entity_label == "item":
            self.inventory.append(target.name)
            target.is_alive = False
            print(self.name + " " + target.name + " aldi!")
            target.apply_effect(self)
        else:
            print("Bu nesne ile etkilesim kurulamaz!")
