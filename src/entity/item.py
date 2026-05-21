from entity.game_entity import GameEntity


class Item(GameEntity):
    entity_label = "item"

    def __init__(self, name, x, y):
        super().__init__(name, x, y, 0)

    def update(self):
        pass

    def render(self):
        if self.is_alive:
            print("[ESYA] " + self.name + " Poz:(" + str(self.x) + "," + str(self.y) + ")")

    def move(self, dx, dy):
        print(self.name + " hareket edemez!")

    def apply_effect(self, target):
        if self.name == "Can Iksiri":
            target.health += 20
            if target.health > target.max_health:
                target.health = target.max_health
            print(target.name + " HP: " + str(target.health))
        elif self.name == "Kilic":
            target.attack_power += 5
            print(target.name + " saldiri gucu artti: " + str(target.attack_power))
        elif self.name == "Kalkan":
            target.defense += 3
            print(target.name + " savunma artti: " + str(target.defense))
        elif self.name == "Hiz Iksiri":
            target.speed += 2
            print(target.name + " hiz artti: " + str(target.speed))
