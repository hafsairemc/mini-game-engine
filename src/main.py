from facade.game_facade import GameFacade
from strategy.magic_attack import MagicAttack
from strategy.melee_attack import MeleeAttack
from strategy.ranged_attack import RangedAttack


def main():
    facade = GameFacade()
    player, enemies, items = facade.setup_game()
    goblin, ork, iskelet = enemies
    potion, sword, shield = items

    print("=== MINI OYUN MOTORU ===")
    print("Oyun basliyor...\n")
    facade.show_status()

    print("\n--- Oyuncu esyalari topluyor ---")
    player.interact(potion)
    player.interact(sword)
    player.interact(shield)
    facade.run_game_loop()
    facade.show_status()

    print("\n--- Decorator ile guclendirme ---")
    player = facade.add_armor(player, 3)
    player = facade.add_speed_boost(player, 2)
    player = facade.add_damage_boost(player, 8)
    facade.show_status()

    print("\n--- Goblin ile savas ---")
    player.set_attack_strategy(MeleeAttack())
    player.attack(goblin)
    goblin.attack(player)
    player.attack(goblin)
    player.attack(goblin)
    facade.run_game_loop()
    facade.show_status()

    print("\n--- Ork ile savas ---")
    player.set_attack_strategy(RangedAttack())
    player.attack(ork)
    ork.attack(player)
    player.attack(ork)
    player.attack(ork)
    facade.run_game_loop()
    facade.show_status()

    print("\n--- Iskelet ile savas ---")
    player.set_attack_strategy(MagicAttack())
    player.attack(iskelet)
    iskelet.attack(player)
    player.attack(iskelet)
    facade.run_game_loop()
    facade.show_status()

    print("\n=== OYUN BITTI ===")
    if player.is_alive:
        print("Kazandin! Skor: " + str(facade.score_manager.total_score))
    else:
        print("Kaybettin!")
    facade.show_log()


if __name__ == "__main__":
    main()
