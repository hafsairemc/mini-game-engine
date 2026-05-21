from entity.game_entity import GameEntity


class EntityDecorator(GameEntity):
    def __init__(self, entity):
        self._entity = entity
        self._sync_from_entity()

    def _root_entity(self):
        current = self._entity
        while isinstance(current, EntityDecorator):
            current = current._entity
        return current

    def _sync_from_entity(self):
        root = self._root_entity()
        self.name = root.name
        self.x = root.x
        self.y = root.y
        self.health = root.health
        self.max_health = root.max_health
        self.attack_power = root.attack_power
        self.speed = root.speed
        self.defense = root.defense
        self.is_alive = root.is_alive
        if hasattr(root, "score"):
            self.score = root.score
        if hasattr(root, "inventory"):
            self.inventory = root.inventory

    def update(self):
        self._entity.update()
        self._sync_from_entity()

    def render(self):
        self._entity.render()

    def move(self, dx, dy):
        self._entity.move(dx, dy)
        self._sync_from_entity()

    def attack(self, target):
        self._root_entity().attack(target)
        self._sync_from_entity()

    def interact(self, target):
        self._root_entity().interact(target)
        self._sync_from_entity()

    def set_attack_strategy(self, attack_strategy):
        self._root_entity().set_attack_strategy(attack_strategy)
        self._sync_from_entity()

    def set_event_manager(self, event_manager):
        self._root_entity().set_event_manager(event_manager)
        self._sync_from_entity()
