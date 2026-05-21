from entity.player import Player
from entity.enemy import Enemy
from entity.item import Item


class EntityFactory:
    def create_entity(self, entity_type, name, x, y):
        if entity_type == "player":
            return Player(name, x, y)
        elif entity_type == "enemy":
            return Enemy(name, x, y)
        elif entity_type == "item":
            return Item(name, x, y)
        else:
            raise ValueError("Bilinmeyen entity tipi: " + entity_type)
