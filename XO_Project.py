import os
from abc import ABC, abstractmethod


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

class Menu(ABC):
    def get_choice(self):
        choice = input("Enter your choice: ").strip()
        while choice not in ("1", "2"):
            print("Invalid choice!")
            choice = input("Enter your choice (1 or 2): ").strip()
        return choice

    @abstractmethod
    def display(self):
        pass

class MainMenu(Menu):
    def display(self):
        print("\nWelcome to the X/O game")
        print("Press 1 to start")
        print("Press 2 to quit")
        return self.get_choice()


class EndGameMenu(Menu):
    def display(self):
        print("\nGame over")
        print("Press 1 to play again")
        print("Press 2 to quit")
        return self.get_choice()


class Players:
    def __init__(self):
        self._name = ""
        self._symbol = ""

    def choose_name(self):
        while True:
            name = input("Enter your name (letters only): ").strip()
            if name.isalpha():
                self._name = name
                break
            print("Please use letters only.")

    def choose_symbol(self, used_symbols):
        while True:
            symbol = input(
                f"{self._name}, choose a single letter as your symbol: "
            ).strip()

            if not symbol.isalpha() or len(symbol) != 1:
                print("Please enter a single letter.")
                continue

            symbol = symbol.upper()
            if symbol in used_symbols:
                print("This symbol is already taken. Choose another one.")
                continue

            self._symbol = symbol
            break

    @property
    def name(self):
        return self._name

    @property
    def symbol(self):
        return self._symbol


class Board:
    def __init__(self):
        self._board = []
        self.reset_board()

    def display_board(self):
        for i in range(0, 9, 3):
            print(" | ".join(self._board[i:i + 3]))
            if i < 6:
                print("-" * 9)

    def update_board(self, symbol, choice):
        if self.is_valid_move(choice):
            self._board[choice - 1] = symbol
            return True
        return False

    def is_valid_move(self, choice):
        return 1 <= choice <= 9 and self._board[choice - 1].isdigit()

    def get_cell(self, index):
        return self._board[index]

    def reset_board(self):
        self._board = [str(i) for i in range(1, 10)]


class Game:
    def __init__(self):
        self.players = [Players(), Players()]
        self.board = Board()
        self.main_menu = MainMenu()
        self.end_menu = EndGameMenu()
        self.current_player_index = 0

    def start_game(self):
        while True:
            choice = self.main_menu.display()

            if choice == "1":
                self.restart_game()
                self.setup_player()
                self.play_game()

                choice = self.end_menu.display()
                if choice == "2":
                    self.quit_game()
                    break
            else:
                self.quit_game()
                break

    def setup_player(self):
        used_symbols = set()

        for num_player, player in enumerate(self.players, start=1):
            print(f"\nPlayer {num_player}, enter your name:")
            player.choose_name()
            player.choose_symbol(used_symbols)
            used_symbols.add(player.symbol)
            print("-" * 20)
            clear_screen()

    def play_game(self):
        while True:
            self.player_turn()
            self.board.display_board()

            if self.check_win():
                winner = self.players[self.current_player_index]
                print(f"\nCongratulations, {winner.name}! You win!")
                break

            if self.check_draw():
                print("\nIt's a draw!")
                break

            self.switch_player()

    def player_turn(self):
        player = self.players[self.current_player_index]
        self.board.display_board()

        print(
            f"\n{player.name}'s turn. "
            f"Your symbol is {player.symbol}."
        )

        while True:
            try:
                cell_choice = int(input("Choose a cell from 1 to 9: "))

                if 1 <= cell_choice <= 9 and self.board.update_board(
                    player.symbol, cell_choice
                ):
                    break

                print("Invalid move. Try again!")

            except ValueError:
                print("Please enter a number between 1 and 9.")

    def check_win(self):
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]

        for combo in win_combinations:
            if (
                self.board.get_cell(combo[0])
                == self.board.get_cell(combo[1])
                == self.board.get_cell(combo[2])
            ):
                return True
        return False

    def check_draw(self):
        for number in range(9):
            if self.board.get_cell(number).isdigit():
                return False
        return True

    def switch_player(self):
        self.current_player_index = 1 - self.current_player_index

    def restart_game(self):
        self.board.reset_board()
        self.current_player_index = 0

    def quit_game(self):
        print("\nDone! Thank you for playing!")


game = Game()
game.start_game()
