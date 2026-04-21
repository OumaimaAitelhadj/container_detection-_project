
#gestion de la grille
ROWS = 6
COLS = 6

def create_grid():
    return [["" for _ in range(COLS)] for _ in range(ROWS)]

def count_stats(grid):
    total = ROWS * COLS
    occupied = sum(1 for row in grid for cell in row if cell != "")
    empty = total - occupied
    return total, occupied, empty