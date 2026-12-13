import random
from raycast import Raycast
from board import Board
class OthelloModel:
    WEIGHT_MATRIX = [
            [ 100, -20,  10,   5,   5,  10, -20,  100],
            [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
            [  10,  -2,   1,   1,   1,   1,  -2,   10],
            [   5,  -2,   1,   0,   0,   1,  -2,    5],
            [   5,  -2,   1,   0,   0,   1,  -2,    5],
            [  10,  -2,   1,   1,   1,   1,  -2,   10],
            [ -20, -50,  -2,  -2,  -2,  -2, -50,  -20],
            [ 100, -20,  10,   5,   5,  10, -20,  100],
            ]
    def __init__(self, board: Board, raycast: Raycast):
        self.board = board
        self.raycast = raycast
        self.current_player = 'B'


    def opponent(self,player):
        return 'W' if player == 'B' else 'B'

    def clone(self):
        new_model = OthelloModel(self.board.clone(), self.raycast)
        new_model.current_player = self.current_player
        return new_model

    def get_flips(self, r, c, player):
        if self.board.grid[r][c] is not None:
            return []
        flips = []
        for dr, dc in self.raycast.DIRECTIONS:
            flips.extend(self.raycast._get_flips_in_direction(self.board, r, c, dr, dc, player))
        return flips

    def get_valid_moves(self, player):
        valid_moves = []
        for row in range(len(self.board.grid)):
            for col in range(len(self.board.grid[row])):
                if len(self.get_flips(row, col, player)) > 0:
                    valid_moves.append((row, col))
        return valid_moves

    def make_move(self, r, c, player):
        flips = self.get_flips(r, c, player)
        if not flips: return False 

        self.board.grid[r][c] = player
        for fr, fc in flips:
            self.board.grid[fr][fc] = player

        opponent = self.opponent(player)
        if self.get_valid_moves(opponent): self.current_player = opponent
        else: self.current_player = player
        return True

    def is_terminal(self):
        return not self.get_valid_moves('B') and not self.get_valid_moves('W')

    def scores(self):
        b, w = 0, 0 
        for row in self.board.grid:
            for i in row:
                if i == 'W': w += 1
                elif i == 'B': b += 1
        return b, w
    
    def check_win(self):
        if not self.is_terminal(): return None
        b, w = self.scores()
        if b > w: return 'B'
        elif b < w: return 'W'
        return "Draw"