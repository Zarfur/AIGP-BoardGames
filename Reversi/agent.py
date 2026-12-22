import pygame
from model import OthelloModel
import random
import math

import model
pygame.init()
class RandomBot:

    def choose_move(self, model: OthelloModel, name="RandomBot"):
        options = model.get_valid_moves(model.current_player)
        if options:
            return random.choice(options)
        return None

    
class MinimaxBot:
    def __init__(self, depth):
        self.depth = depth
        self.name = f"MinimaxBot (d={depth})"

    def choose_move(self, model: OthelloModel):
        curr_player = model.current_player
        best_score = -math.inf
        best_move = None

        valid_moves = model.get_valid_moves(curr_player)

        for move in valid_moves:
            clone = model.clone()
            clone.make_move(*move, curr_player)
            score = self.minimax(self.depth - 1, clone, curr_player, -math.inf, math.inf, False)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def minimax(self, depth, model: OthelloModel, cp, alpha, beta, is_maximizing):
        if depth == 0:
            return self.check_score(model, cp)
        elif model.is_terminal():
            win = model.check_win()
            if win is None: return 0
            if win == cp: return 999999
            else: return -999999

        if is_maximizing: target = cp
        else:
            if cp == 'B': target = 'W'
            else: target = 'B'
        valid_moves = model.get_valid_moves(target)

        if not valid_moves: return self.minimax(depth - 1, model, target, alpha, beta, not is_maximizing)

        best_score = math.inf
        if is_maximizing: best_score = -math.inf
        
        for move in valid_moves:
            clone = model.clone()
            clone.make_move(*move, target)  
            score = self.minimax(depth - 1, clone, cp, alpha, beta, (not is_maximizing))

            if is_maximizing:
                best_score = max(score, best_score)
                alpha = max(alpha, best_score)
            else:
                best_score = min(score, best_score)
                beta = min(beta, best_score)
            if alpha >= beta: break

        return best_score


    def check_score(self, model: OthelloModel, cp):
        score = 0
        weighted_matrix = model.WEIGHT_MATRIX
        for i in range(len(model.board.grid)):
            for j in range(len(model.board.grid[i])):
                piece = model.board.grid[i][j]
                weight = weighted_matrix[i][j]
                if piece == ' ': continue
                if piece == cp: score += weight
                else: score -= weight
        return score