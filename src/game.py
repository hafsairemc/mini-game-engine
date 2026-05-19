from factory.entity_factory import EntityFactory


class Game:
    def __init__(self):
        self.entities = []
        self.is_running = True
        self.factory = EntityFactory()

    def create_entity(self, entity_type, name, x, y):
        entity = self.factory.create_entity(entity_type, name, x, y)
        self.entities.append(entity)
        return entity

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
