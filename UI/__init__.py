from service import GameService
class Game:
    def __init__(self):
        self.service = GameService()
    def display_board(self):
        print(self.service.board)
    def get_human_input(self):
        while True:
            try:
                column = int(input("Enter a column number(from 0 to 6): "))
                if column<0 or column>self.service.board.columns:
                    print("Invalid column number.Try again")
                    continue
                if self.service.board.drop_pice(column,self.service.human_piece):
                    break
                else:
                    print("Column is full.Try again")
            except ValueError:
                print("Invalid input. Try again with a number between 0 and 6")
    def play(self):
        print("Welcome to Connect Four!")
        while True:
            # Human turn
            self.display_board()
            self.get_human_input()
            if self.service.check_win(self.service.human_piece):
                self.display_board()
                print("You win! 🎉")
                break
            if self.service.check_draw():
                self.display_board()
                print("It's a draw! 🤝")
                break

            # Computer turn
            self.service.computer_turn()
            if self.service.check_win(self.service.computer_piece):
                self.display_board()
                print("Computer wins! 💻")
                break
            if self.service.check_draw():
                self.display_board()
                print("It's a draw! 🤝")
                break