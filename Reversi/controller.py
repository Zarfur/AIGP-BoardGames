import asyncio
from board import Board
from model import OthelloModel
from raycast import Raycast
from view import View
import pygame
class Controller:
    def __init__(self, black, white):
        self.model = OthelloModel(Board(), Raycast())
        self.black_player = black
        self.white_player = white
        self.view = View(self.model, self)



    def evaluate(self):
        move = None
        if (self.model.current_player == 'B' and self.black_player is not None):
            move = self.black_player.choose_move(self.model)
        elif (self.model.current_player == 'W' and self.white_player is not None):
            move = self.white_player.choose_move(self.model)
        if move is not None:
            self.model.make_move(*move, self.model.current_player)

    

    async def run_game(self, running):
        while running:
            self.evaluate()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if ((self.model.current_player == 'B' and self.black_player is None) 
                        or (self.model.current_player == 'W' and self.white_player is None)):
                        pos = pygame.mouse.get_pos()
                        row = pos[1] // self.view.CELL_SIZE
                        col = pos[0] // self.view.CELL_SIZE
                        if (row, col) in self.model.get_valid_moves(self.model.current_player):
                            self.model.make_move(row, col, self.model.current_player)
            
            self.view.draw_stuff()
            await asyncio.sleep(0)

    async def run(self):
        running = True
        await self.run_game(running)