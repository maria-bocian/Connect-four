from domain import Board
class GameService:
    def __init__(self):
        self.board = Board()
        self.human_piece = "X"
        self.computer_piece = "O"
    def computer_turn(self):
        """
        Computer makes a move
        The computer will try to win the game if possible.
        If not, it will try to block the human player from winning the game. If neither is possible, it will make a random move.
         """
        #blocks or wins if possible
        for column in range(self.board.columns):
            #check if the computer can win
            board_copy = Board()
            board_copy.grid = [row[:] for row in self.board.grid]
            if board_copy.drop_pice(column,self.computer_piece):
                if board_copy.check_win(self.computer_piece):
                    self.board.drop_pice(column,self.computer_piece)
                    return
            #check if the human can win
            board_copy = Board()
            board_copy.grid = [row[:] for row in self.board.grid]
            if board_copy.drop_pice(column,self.human_piece):
                if board_copy.check_win(self.human_piece):
                    self.board.drop_pice(column,self.computer_piece)
                    return
        #randomly select a column
        import random
        while True:
            column = random.randint(0,self.board.columns-1)
            if self.board.drop_pice(column,self.computer_piece):
                break
    def check_win(self,piece):
        """Returns true if the given piece has won the game"""
        return self.board.check_win(piece)
    def check_draw(self):
        """Returns true if the game is a draw"""
        return self.board.is_full()
