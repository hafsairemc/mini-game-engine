class GameEntity:
    def __init__(self, entity_type, name, x, y, health):
        self.entity_type = entity_type
        self.name = name
        self.x = x
        self.y = y
        self.health = health
        self.max_health = health
        self.attack_power = 0
        self.speed = 0
        self.defense = 0
        self.is_alive = True
        self.score = 0
        self.inventory = []

        if entity_type == "player":
            self.attack_power = 10
            self.speed = 5
            self.defense = 2
        elif entity_type == "enemy":
            self.attack_power = 8
            self.speed = 3
            self.defense = 1
        elif entity_type == "item":
            self.attack_power = 0
            self.speed = 0
            self.defense = 0

    def update(self):
        if not self.is_alive:
            return
        if self.entity_type == "player":
            if self.health <= 0:
                self.is_alive = False
                print(self.name + " oldu!")
        elif self.entity_type == "enemy":
            self.x += 1
            if self.health <= 0:
                self.is_alive = False
                print(self.name + " yenildi!")
        elif self.entity_type == "item":
            pass

    def render(self):
        if not self.is_alive:
            return
        if self.entity_type == "player":
            print("[OYUNCU] " + self.name + " HP:" + str(self.health) + " Poz:(" + str(self.x) + "," + str(self.y) + ") Skor:" + str(self.score))
        elif self.entity_type == "enemy":
            print("[DUSMAN] " + self.name + " HP:" + str(self.health) + " Poz:(" + str(self.x) + "," + str(self.y) + ")")
        elif self.entity_type == "item":
            print("[ESYA] " + self.name + " Poz:(" + str(self.x) + "," + str(self.y) + ")")

    def move(self, dx, dy):
        if self.entity_type == "item":
            print(self.name + " hareket edemez!")
            return
        self.x += dx * self.speed
        self.y += dy * self.speed

    def attack(self, target):
        if self.entity_type == "item":
            print("Esyalar saldiramaz!")
            return
        if target.entity_type == "item":
            print("Esyalara saldirilamaz!")
            return
        if self.entity_type == "player" and target.entity_type == "enemy":
            damage = self.attack_power - target.defense
            if damage < 0:
                damage = 0
            target.health -= damage
            print(self.name + " " + target.name + " icin " + str(damage) + " hasar verdi!")
            if target.health <= 0:
                target.is_alive = False
                self.score += 10
                print(target.name + " yenildi! +10 puan")
        elif self.entity_type == "enemy" and target.entity_type == "player":
            damage = self.attack_power - target.defense
            if damage < 0:
                damage = 0
            target.health -= damage
            print(self.name + " " + target.name + " icin " + str(damage) + " hasar verdi!")
            if target.health <= 0:
                target.is_alive = False
                print(target.name + " oldu!")

    def interact(self, target):
        if self.entity_type != "player":
            print(self.name + " etkilesim kuramaz!")
            return
        if target.entity_type == "item":
            self.inventory.append(target.name)
            target.is_alive = False
            print(self.name + " " + target.name + " aldi!")
            if target.name == "Can Iksiri":
                self.health += 20
                if self.health > self.max_health:
                    self.health = self.max_health
                print(self.name + " HP: " + str(self.health))
            elif target.name == "Kilic":
                self.attack_power += 5
                print(self.name + " saldiri gucu artti: " + str(self.attack_power))
            elif target.name == "Kalkan":
                self.defense += 3
                print(self.name + " savunma artti: " + str(self.defense))
            elif target.name == "Hiz Iksiri":
                self.speed += 2
                print(self.name + " hiz artti: " + str(self.speed))
        elif target.entity_type == "enemy":
            print("Dusman ile etkilesim: Savas!")
            self.attack(target)

    def take_damage(self, amount):
        if self.entity_type == "item":
            return
        real_damage = amount - self.defense
        if real_damage < 0:
            real_damage = 0
        self.health -= real_damage
        print(self.name + " " + str(real_damage) + " hasar aldi! HP: " + str(self.health))
        if self.health <= 0:
            self.is_alive = False
            if self.entity_type == "player":
                print(self.name + " oldu!")
            elif self.entity_type == "enemy":
                print(self.name + " yenildi!")
