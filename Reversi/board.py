
class Board:
    def __init__(self, rows=8, cols=8):
        self.rows = rows
        self.cols = cols
        self.grid = [[None for _ in range(cols)] for _ in range(rows)]
        self.grid[3][3] = "W"
        self.grid[4][4] = "W"
        self.grid[3][4] = "B"
        self.grid[4][3] = "B"


    def in_bounds(self, r, c):
        return 0 <= r < self.rows and 0 <= c < self.cols

    
    def clone(self):
        new_board = Board(self.rows, self.cols)
        new_board.grid = [row[:] for row in self.grid]
        return new_board

