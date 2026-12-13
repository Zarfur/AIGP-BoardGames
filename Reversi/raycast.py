from board import Board
class Raycast:

    DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1),
                (0, -1),           (0, 1),
                (1, -1),  (1, 0),  (1, 1)]

    def _get_flips_in_direction(self, board: Board, r, c, dr, dc, player):
        flips = []
        curr_r, curr_c = r + dr, c + dc

        while board.in_bounds(curr_r, curr_c):
            cell = board.grid[curr_r][curr_c]

            if cell is None: return []
            if cell != player: flips.append((curr_r, curr_c))
            else: return flips

            curr_r += dr
            curr_c += dc
                
        return []
