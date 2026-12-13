import pygame
from model import OthelloModel

WIDTH, HEIGHT = 600, 600
DISPLAY_HEIGHT = 200
CELL_SIZE = WIDTH // 8
BG_COLOR = (50, 50, 50)
DISPLAY_COLOR = (30, 30, 30)
LINE_COLOR = (0, 0, 0)
W_COLOR = (255, 255, 255)
B_COLOR = (0, 0, 0)
POSSIBLE_MOVE_COLOR = (40, 40, 40)
pygame.init()
class View:
    def __init__(self, game: OthelloModel, controller):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT + DISPLAY_HEIGHT))
        self.font = pygame.font.Font(None, 36)
        self.model = game
        self.controller = controller
        self.CELL_SIZE = CELL_SIZE


    def draw_board(self):
        for row in range(len(self.model.board.grid)):
            for col in range(len(self.model.board.grid[row])):
                rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, BG_COLOR, rect)
                pygame.draw.rect(self.screen, LINE_COLOR, rect, 1)

                slot = self.model.board.grid[row][col]
                valid_moves = self.model.get_valid_moves(self.model.current_player)

                if slot == 'B':
                    pygame.draw.circle(self.screen, B_COLOR, rect.center, CELL_SIZE // 2 - 5)
                elif slot == 'W':
                    pygame.draw.circle(self.screen, W_COLOR, rect.center, CELL_SIZE // 2 - 5)
                elif valid_moves and (row, col) in valid_moves:
                    pygame.draw.circle(self.screen, POSSIBLE_MOVE_COLOR, rect.center, CELL_SIZE // 2 - 25)

    def draw_display(self):
        b, w = self.model.scores()
        winner = self.model.check_win()
        if winner == None: winner = "Game in Progress"
        elif winner == 'B': winner = "Black"
        elif winner == 'W': winner = "White"

        if self.model.current_player == 'B' and self.controller.black_player is not None:
            player_name = self.controller.black_player.name
        elif self.model.current_player == 'W' and self.controller.white_player is not None:
            player_name = self.controller.white_player.name
        else:
            player_name = "Player"

        self.data = [
            f"Current Player: {self.model.current_player} ({player_name}'s Turn)",
            f"Black Score: {b}",
            f"White Score: {w}",
            f"Winner: {winner}"
        ]
        pygame.draw.rect(self.screen, DISPLAY_COLOR, (0, HEIGHT, WIDTH, DISPLAY_HEIGHT))
        for i, data in enumerate(self.data):
            text = self.font.render(str(data), True, (255, 255, 255))
            self.screen.blit(text, (10, HEIGHT + 10 + i * 40))

    def draw_stuff(self):
        self.screen.fill(BG_COLOR)
        self.draw_board()
        self.draw_display()
        pygame.display.flip()