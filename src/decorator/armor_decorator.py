from decorator.entity_decorator import EntityDecorator


class ArmorDecorator(EntityDecorator):
    def __init__(self, entity, armor_value=5):
        super().__init__(entity)
        self.armor_value = armor_value
        root = self._root_entity()
        root.defense += armor_value
        self._sync_from_entity()
        print(entity.name + " zirh kusandi! Savunma +" + str(armor_value))

    def render(self):
        self._entity.render()
        print("  [ZIRH] +" + str(self.armor_value) + " savunma")
