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
                for squareSize in range(1, min(len(grid) - y, len(grid[y]) - x)):
                    y2 = y + squareSize
                    x2 = x + squareSize
                    if grid[y][x2] == "#" and grid[y2][x] == "#" and grid[y2][x2] == "#":
                        count += 1
    return count

file = loadInput(fileName)
grid = getGrid(file)
print(findSquares(grid))
print()