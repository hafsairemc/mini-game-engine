from observer.game_event_listener import GameEventListener


class GameLogger(GameEventListener):
    def __init__(self):
        self.log = []

    def on_event(self, event_type, data):
        message = "[LOG] Olay: " + event_type + " - " + str(data)
        self.log.append(message)
        print(message)

    def show_log(self):
        print("\n--- OYUN LOGU ---")
        for entry in self.log:
            print(entry)
