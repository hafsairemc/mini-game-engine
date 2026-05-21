from decorator.entity_decorator import EntityDecorator


class SpeedBoostDecorator(EntityDecorator):
    def __init__(self, entity, boost_value=3):
        super().__init__(entity)
        self.boost_value = boost_value
        root = self._root_entity()
        root.speed += boost_value
        self._sync_from_entity()
        print(entity.name + " hiz bonusu aldi! Hiz +" + str(boost_value))

    def render(self):
        self._entity.render()
        print("  [HIZ] +" + str(self.boost_value) + " hiz")
