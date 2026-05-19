from game_entity import GameEntity


class Game:
    def __init__(self):
        self.entities = []
        self.is_running = True

    def create_entity(self, entity_type, name, x, y):
        if entity_type == "player":
            entity = GameEntity("player", name, x, y, 100)
        elif entity_type == "enemy":
            entity = GameEntity("enemy", name, x, y, 50)
        elif entity_type == "item":
            entity = GameEntity("item", name, x, y, 0)
        else:
            print("Bilinmeyen entity tipi: " + entity_type)
            return None
        self.entities.append(entity)
        return entity

    def find_player(self):
        for e in self.entities:
            if e.entity_type == "player":
                return e
        return None

    def find_enemies(self):
        result = []
        for e in self.entities:
            if e.entity_type == "enemy" and e.is_alive:
                result.append(e)
        return result

    def find_items(self):
        result = []
        for e in self.entities:
            if e.entity_type == "item" and e.is_alive:
                result.append(e)
        return result

    def remove_dead(self):
        alive = []
        for e in self.entities:
            if e.is_alive:
                alive.append(e)
        self.entities = alive

    def update(self):
        for e in self.entities:
            e.update()
        self.remove_dead()

    def render(self):
        print("\n" + "=" * 40)
        print("         OYUN DURUMU")
        print("=" * 40)
        for e in self.entities:
            e.render()
        print("=" * 40)
