from abc import ABC, abstractmethod


class GameEventListener(ABC):
    @abstractmethod
    def on_event(self, event_type, data):
        pass
