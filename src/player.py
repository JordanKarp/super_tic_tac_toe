class Player:
    def __init__(self, player_type, name, is_first):
        self.player_type = player_type
        self.name = name
        self.is_first = is_first
        self.char = "X" if self.is_first else "O"

    def run_turn(self, board):
        return None, None
