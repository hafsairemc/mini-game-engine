from strategy.attack_strategy import AttackStrategy


class MagicAttack(AttackStrategy):
    def execute(self, attacker, target):
        damage = int(attacker.attack_power * 1.5)
        target.health -= damage
        print(attacker.name + " buyu saldirisi! " + target.name + " icin " + str(damage) + " hasar!")
        if target.health <= 0:
            target.is_alive = False
        return damage
