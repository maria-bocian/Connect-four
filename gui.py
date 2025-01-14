import tkinter as tk
from service import GameService

class Connect4GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect 4")
        self.game_service = GameService()
        self.buttons = []
        self.create_widgets()

    def create_widgets(self):
        self.canvas = tk.Canvas(self.root, width=700, height=600, bg="blue")
        self.canvas.pack()
        self.draw_board()
        self.root.bind("<Button-1>", self.handle_click)

    def draw_board(self):
        self.canvas.delete("all")
        for row in range(self.game_service.board.rows):
            for col in range(self.game_service.board.columns):
                x0 = col * 100 + 5
                y0 = row * 100 + 5
                x1 = x0 + 90
                y1 = y0 + 90
                color = "white"
                if self.game_service.board.grid[row][col] == "X":
                    color = "red"
                elif self.game_service.board.grid[row][col] == "O":
                    color = "yellow"
                self.canvas.create_oval(x0, y0, x1, y1, fill=color, outline="black")

    def handle_click(self, event):
        col = event.x // 100
        if self.game_service.board.drop_pice(col, self.game_service.human_piece):
            if self.game_service.check_win(self.game_service.human_piece):
                self.draw_board()
                self.show_message("You win!")
                return
            if self.game_service.check_draw():
                self.draw_board()
                self.show_message("It's a draw!")
                return
            self.game_service.computer_turn()
            if self.game_service.check_win(self.game_service.computer_piece):
                self.draw_board()
                self.show_message("Computer wins!")
                return
            if self.game_service.check_draw():
                self.draw_board()
                self.show_message("It's a draw!")
                return
        self.draw_board()

    def show_message(self, message):
        self.canvas.create_text(350, 300, text=message, font=("Arial", 24), fill="black")
        self.root.unbind("<Button-1>")

if __name__ == "__main__":
    root = tk.Tk()
    gui = Connect4GUI(root)
    root.mainloop()