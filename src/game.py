from src.board import Board
from src.player import Player
from src.utility import get_option

from src.data.player_types import PlayerTypes


class Game:
    def __init__(self):
        self.player_one = None
        self.player_two = None
        self.is_running = False
        self.current_player = None
        self.board = Board()

    def pick_player(self, is_first):
        # pick player type
        player_types = [player.name.title() for player in PlayerTypes]
        player_type = get_option("Who is playing? ", player_types)

        # player name
        if player_type == "Human":
            name = input("What is your name: ")
        else:
            name = "CPU"

        return Player(player_type, name, is_first)

    def run(self):
        self.is_running = True
        # decide who is player 1
        self.player_one = self.pick_player(is_first=True)
        # decide who is player 2
        self.player_two = self.pick_player(is_first=False)
        # create blank board

        self.current_player = self.player_one

        # run game
        while self.is_running:
            pos, char = self.current_player.run_turn(self.board)
            self.board.place_piece(pos, char)

            if self.board.is_game_over():
                self.is_running = False

            if self.current_player == self.player_one:
                self.current_player = self.player_two
            else:
                self.current_player = self.player_one

        # Game over conditions
