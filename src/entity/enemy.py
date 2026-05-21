from entity.game_entity import GameEntity


class Enemy(GameEntity):
    def __init__(self, name, x, y, health=50):
        super().__init__(name, x, y, health)
        self.attack_power = 8
        self.speed = 3
        self.defense = 1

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
        damage = self.attack_power - target.defense
        if damage < 0:
            damage = 0
        target.health -= damage
        print(self.name + " " + target.name + " icin " + str(damage) + " hasar verdi!")
        if target.health <= 0:
            target.is_alive = False
            print(target.name + " oldu!")
