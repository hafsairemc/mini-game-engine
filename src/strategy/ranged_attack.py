from strategy.attack_strategy import AttackStrategy


class RangedAttack(AttackStrategy):
    def execute(self, attacker, target):
        damage = int(attacker.attack_power * 0.8)
        target.health -= damage
        print(attacker.name + " uzak saldiri! " + target.name + " icin " + str(damage) + " hasar!")
        if target.health <= 0:
            target.is_alive = False
        return damage
