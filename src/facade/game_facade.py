from game import Game
from decorator.armor_decorator import ArmorDecorator
from decorator.speed_boost_decorator import SpeedBoostDecorator
from decorator.damage_boost_decorator import DamageBoostDecorator
from observer.game_event_manager import GameEventManager
from observer.game_logger import GameLogger
from observer.score_manager import ScoreManager
from strategy.magic_attack import MagicAttack
from strategy.melee_attack import MeleeAttack
from strategy.ranged_attack import RangedAttack


class GameFacade:
    def __init__(self):
        self.game = Game()
        self.player = None
        self.enemies = []
        self.items = []
        self.event_manager = GameEventManager()
        self.score_manager = ScoreManager()
        self.logger = GameLogger()
        self.event_manager.subscribe("enemy_killed", self.score_manager)
        self.event_manager.subscribe("enemy_killed", self.logger)
        self.event_manager.subscribe("item_collected", self.score_manager)
        self.event_manager.subscribe("item_collected", self.logger)

    def setup_game(self):
        self.player = self.game.create_entity("player", "Kahraman", 0, 0)
        self.player.set_event_manager(self.event_manager)
        self.player.set_attack_strategy(MeleeAttack())

        goblin = self.game.create_entity("enemy", "Goblin", 10, 5)
        ork = self.game.create_entity("enemy", "Ork", 15, 8)
        iskelet = self.game.create_entity("enemy", "Iskelet", 20, 12)
        goblin.set_attack_strategy(MeleeAttack())
        ork.set_attack_strategy(RangedAttack())
        iskelet.set_attack_strategy(MagicAttack())
        self.enemies = [goblin, ork, iskelet]

        potion = self.game.create_entity("item", "Can Iksiri", 5, 3)
        sword = self.game.create_entity("item", "Kilic", 7, 2)
        shield = self.game.create_entity("item", "Kalkan", 3, 6)
        self.items = [potion, sword, shield]
        print("Oyun hazirlandi!")
        return self.player, self.enemies, self.items

    def add_armor(self, entity, value=5):
        decorated = ArmorDecorator(entity, value)
        self.game.replace_entity(entity, decorated)
        if entity is self.player:
            self.player = decorated
        return decorated

    def add_speed_boost(self, entity, value=3):
        decorated = SpeedBoostDecorator(entity, value)
        self.game.replace_entity(entity, decorated)
        if entity is self.player:
            self.player = decorated
        return decorated

    def add_damage_boost(self, entity, value=5):
        decorated = DamageBoostDecorator(entity, value)
        self.game.replace_entity(entity, decorated)
        if entity is self.player:
            self.player = decorated
        return decorated

    def show_status(self):
        self.game.render()

    def run_game_loop(self):
        self.game.update()

    def show_log(self):
        self.logger.show_log()
