from abc import ABC, abstractmethod


class GameEntity(ABC):
    def __init__(self, name, x, y, health):
        self.name = name
        self.x = x
        self.y = y
        self.health = health
        self.max_health = health
        self.attack_power = 0
        self.speed = 0
        self.defense = 0
        self.is_alive = True

    @abstractmethod
    def update(self):
        pass

    @abstractmethod
    def render(self):
        pass

    @abstractmethod
    def move(self, dx, dy):
        pass
