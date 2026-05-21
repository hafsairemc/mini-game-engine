from abc import ABC, abstractmethod


class AttackStrategy(ABC):
    @abstractmethod
    def execute(self, attacker, target):
        pass
