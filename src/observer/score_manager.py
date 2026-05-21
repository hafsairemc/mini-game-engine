from observer.game_event_listener import GameEventListener


class ScoreManager(GameEventListener):
    def __init__(self):
        self.total_score = 0
        self.kills = 0

    def on_event(self, event_type, data):
        if event_type == "enemy_killed":
            self.kills += 1
            self.total_score += 10
            print("[SKOR] " + data["enemy"] + " yenildi! Toplam skor: " + str(self.total_score) + " (" + str(self.kills) + " kill)")
        elif event_type == "item_collected":
            self.total_score += 5
            print("[SKOR] " + data["item"] + " toplandi! Toplam skor: " + str(self.total_score))
