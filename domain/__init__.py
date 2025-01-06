class Board:
    def __init__(self):
        self.rows = 6
        self.columns = 7
        self.grid=[["" for _ in range(self.columns)] for _ in range(self.rows)]
    def drop_pice(self,column,piece):
        """Drops a piece in the given column
        Return true if the piece was successfully dropped, otherwise false"""
        for row in range(self.rows-1,-1,-1):
            if self.grid[row][column]=="":
                self.grid[row][column]=piece
                return True
        return False
    def is_full(self):
        """Returns true if the board is full"""
        for row in range(self.rows):
            for column in range(self.columns):
                if self.grid[row][column]=="":
                    return False
        return True
    def check_win(self,piece):
        """Returns true if the given piece has won the game"""
        # Check horizontal locations for win
        for row in range(self.rows):
            for col in range(self.columns-3):
                if all(self.grid[row][col+i]==piece for i in range(4)):
                    return True
        # Check vertical locations for win
        for row in range(self.rows-3):
            for col in range(self.columns):
                if all(self.grid[row+i][col]==piece for i in range(4)):
                    return True
        # Check positively sloped diagonals
        for row in range(self.rows-3):
            for col in range(self.columns-3):
                if all(self.grid[row+i][col+i]==piece for i in range(4)):
                    return True
        # Check negatively sloped diagonals
        for row in range(3,self.rows):
            for col in range(self.columns-3):
                if all(self.grid[row-i][col+i]==piece for i in range(4)):
                    return True
        return False
    def __str__(self):
        """Returns a string representation of the board"""
        result=""
        for row in self.grid:
            result+= "| "+ " | ".join(row) + " |\n"
        result+="+--"*self.columns+"+\n"
        result+="  " +"  ".join(map(str,range(self.columns)))+"\n"
        return result