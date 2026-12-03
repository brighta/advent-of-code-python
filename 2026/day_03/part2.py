import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    print(fileName)
    with open(fileName) as file:
        return file.readlines()

def getGrid(file):
    grid = []
    for line in file:
        grid.append(list(line.replace('\n', '')))
    return grid

def findSquares(grid):
    count = 0
    for y in range(len(grid)-1):
        for x in range(len(grid[y])-1):
            value = grid[y][x]
            if value == "#":
                for dx in range(1, len(grid[y]) - x):
                    for dy in range(0, min(len(grid) - y - dx, x + 1)):
                        if grid[y + dy][x + dx] == "#" and grid[y + dy + dx][x + dx - dy] == "#" and grid[y + dx][x - dy] == "#":
                            count += 1
    return count

file = loadInput(fileName)
grid = getGrid(file)
print(findSquares(grid))
print()