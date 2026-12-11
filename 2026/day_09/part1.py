import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

traceTimes = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getGrids(file):
    grids = []
    grid = []
    for line in file:
        line = line.rstrip()
        if line == "":
            grids.append(grid)
            grid = []
        else:
            grid.append(list(line))
    grids.append(grid)
    return grids

def resolveGrid(grid):
    changed = -1
    while changed != 0:
        changed = 0
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == ".":
                    validTraces = []
                    if (
                        (x == 0 or grid[y][x - 1] in ["#", ".", "|", "7", "J"]) and
                        (x == len(grid[y]) - 1 or grid[y][x + 1] in ["#", ".", "|", "F", "L"]) and
                        y != 0 and grid[y-1][x] in [".", "|", "F", "7"] and
                        y != len(grid) - 1 and grid[y+1][x] in [".", "|", "L", "J"]
                    ):
                        validTraces.append("|")
                    if (
                        x != 0 and grid[y][x-1] in [".", "-", "F", "L"] and
                        x != len(grid[y]) - 1 and grid[y][x+1] in [".", "-", "7", "J"] and
                        (y == 0 or grid[y-1][x] in ["#", ".", "-", "L", "J"]) and
                        (y == len(grid) - 1 or grid[y+1][x] in ["#", ".", "-", "F", "7"])

                    ):
                        validTraces.append("-")
                    if (
                        (x == 0 or grid[y][x-1] in ["#", ".", "|", "7", "J"]) and
                        x != len(grid[y]) - 1 and grid[y][x+1] in [".", "-", "7", "J"] and
                        (y == 0 or grid[y-1][x] in ["#", ".", "-", "L", "J"]) and
                        y != len(grid) - 1 and grid[y+1][x] in [".", "|", "L", "J"]

                    ):
                        validTraces.append("F")
                    if (
                        x != 0 and grid[y][x-1] in [".", "-", "F", "L"] and
                        (x == len(grid[y]) - 1 or grid[y][x+1] in ["#", ".", "|", "F", "L"]) and
                        (y == 0 or grid[y-1][x] in ["#", ".", "-", "L", "J"]) and
                        y != len(grid) - 1 and grid[y+1][x] in [".", "|", "L", "J"]
                    ):
                        validTraces.append("7")
                    if (
                        (x == 0 or grid[y][x-1] in ["#", ".", "|", "7", "J"]) and
                        x != len(grid[y]) - 1 and grid[y][x+1] in [".", "-", "7", "J"] and
                        y != 0 and grid[y-1][x] in [".", "|", "F", "7"] and
                        (y == len(grid) - 1 or grid[y+1][x] in ["#", ".", "-", "F", "7"])
                    ):
                        validTraces.append("L")
                    if (
                        x != 0 and grid[y][x-1] in [".", "-", "F", "L"] and
                        (x == len(grid[y]) - 1 or grid[y][x+1] in ["#", ".", "|", "F", "L"]) and
                        y != 0 and grid[y-1][x] in [".", "|", "F", "7"] and
                        (y == len(grid) - 1 or grid[y+1][x] in ["#", ".", "-", "F", "7"])
                    ):
                        validTraces.append("J")
                    if len(validTraces) == 1:
                        grid[y][x] = validTraces[0]
                        changed += 1
    return grid

def calculateTimeTaken(grid):
    timeTaken = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            value = grid[y][x]
            if value in ["|", "-", "F", "7", "L", "J"]:
                timeTaken += traceTimes[value] * (1 + y + x * 1000)
    return timeTaken

file = loadInput(fileName)
grids = getGrids(file)
for grid in grids:
    grid = resolveGrid(grid)
    timeTaken = calculateTimeTaken(grid)
    print(timeTaken)
