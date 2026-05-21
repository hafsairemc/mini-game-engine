from decorator.entity_decorator import EntityDecorator


class DamageBoostDecorator(EntityDecorator):
    def __init__(self, entity, boost_value=5):
        super().__init__(entity)
        self.boost_value = boost_value
        root = self._root_entity()
        root.attack_power += boost_value
        self._sync_from_entity()
        print(entity.name + " hasar bonusu aldi! Saldiri +" + str(boost_value))

    def render(self):
        self._entity.render()
        print("  [HASAR] +" + str(self.boost_value) + " saldiri")
