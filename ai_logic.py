#Ia placement intelligent
from grid import ROWS, COLS

def get_neighbors(grid, i, j):
    neighbors = []

    if i > 0:
        neighbors.append(grid[i-1][j])
    if i < ROWS-1:
        neighbors.append(grid[i+1][j])
    if j > 0:
        neighbors.append(grid[i][j-1])
    if j < COLS-1:
        neighbors.append(grid[i][j+1])

    return neighbors

def find_best_position(grid):
    best_score = -1
    best_pos = None

    for i in range(ROWS):
        for j in range(COLS):
            if grid[i][j] == "":
                score = 0

                score += (ROWS - i) * 2
                score += (COLS - j)

                neighbors = get_neighbors(grid, i, j)
                score += sum(1 for n in neighbors if n != "") * 3

                if score > best_score:
                    best_score = score
                    best_pos = (i, j)

    return best_pos