from game import Game


def main():
    game = Game()

    player = game.create_entity("player", "Kahraman", 0, 0)
    goblin = game.create_entity("enemy", "Goblin", 10, 5)
    ork = game.create_entity("enemy", "Ork", 15, 8)
    iskelet = game.create_entity("enemy", "Iskelet", 20, 12)
    potion = game.create_entity("item", "Can Iksiri", 5, 3)
    sword = game.create_entity("item", "Kilic", 7, 2)
    shield = game.create_entity("item", "Kalkan", 3, 6)

    print("=== MINI OYUN MOTORU ===")
    print("Oyun basliyor...\n")
    game.render()

    print("\n--- Oyuncu esyalari topluyor ---")
    player.interact(potion)
    player.interact(sword)
    player.interact(shield)
    game.update()
    game.render()

    print("\n--- Goblin ile savas ---")
    player.attack(goblin)
    goblin.attack(player)
    player.attack(goblin)
    game.update()
    game.render()

    print("\n--- Ork ile savas ---")
    player.attack(ork)
    ork.attack(player)
    player.attack(ork)
    player.attack(ork)
    game.update()
    game.render()

    print("\n--- Iskelet ile savas ---")
    player.attack(iskelet)
    iskelet.attack(player)
    player.attack(iskelet)
    game.update()
    game.render()

    print("\n=== OYUN BITTI ===")
    if player.is_alive:
        print("Kazandin! Skor: " + str(player.score))
    else:
        print("Kaybettin!")


if __name__ == "__main__":
    main()
