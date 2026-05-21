from strategy.attack_strategy import AttackStrategy


class MeleeAttack(AttackStrategy):
    def execute(self, attacker, target):
        damage = attacker.attack_power - target.defense
        if damage < 0:
            damage = 0
        target.health -= damage
        print(attacker.name + " yakin dovus saldirisi! " + target.name + " icin " + str(damage) + " hasar!")
        if target.health <= 0:
            target.is_alive = False
        return damage
