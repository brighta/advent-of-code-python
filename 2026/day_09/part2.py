import sys

sys.setrecursionlimit(10000)

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

numberTraces = 0

traceConnections = {
    "|": [(0, -1), (0, 1)],
    "-": [(-1, 0), (1, 0)],
    "F": [(1, 0), (0, 1)],
    "7": [(-1, 0), (0, 1)],
    "L": [(1, 0), (0, -1)],
    "J": [(-1, 0), (0, -1)],
}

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

def countNumberOfTraces(grid):
    global numberTraces
    numberTraces = len(grid) * len(grid[0]) - sum([row.count("#") for row in grid])

def resolveGrid(grid):
    changed = -1
    while changed != 0:
        changed = 0
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == ".":
                    validTraces = getValidTraces(grid, x, y)
                    if len(validTraces) == 1:
                        grid[y][x] = validTraces[0]
                        changed += 1
    return grid

def getValidTraces(grid, x, y):
    validTraces = []
    if (
            (x == 0 or grid[y][x - 1] in ["#", ".", "|", "7", "J"]) and
            (x == len(grid[y]) - 1 or grid[y][x + 1] in ["#", ".", "|", "F", "L"]) and
            y != 0 and grid[y - 1][x] in [".", "|", "F", "7"] and
            y != len(grid) - 1 and grid[y + 1][x] in [".", "|", "L", "J"]
    ):
        validTraces.append("|")
    if (
            x != 0 and grid[y][x - 1] in [".", "-", "F", "L"] and
            x != len(grid[y]) - 1 and grid[y][x + 1] in [".", "-", "7", "J"] and
            (y == 0 or grid[y - 1][x] in ["#", ".", "-", "L", "J"]) and
            (y == len(grid) - 1 or grid[y + 1][x] in ["#", ".", "-", "F", "7"])

    ):
        validTraces.append("-")
    if (
            (x == 0 or grid[y][x - 1] in ["#", ".", "|", "7", "J"]) and
            x != len(grid[y]) - 1 and grid[y][x + 1] in [".", "-", "7", "J"] and
            (y == 0 or grid[y - 1][x] in ["#", ".", "-", "L", "J"]) and
            y != len(grid) - 1 and grid[y + 1][x] in [".", "|", "L", "J"]

    ):
        validTraces.append("F")
    if (
            x != 0 and grid[y][x - 1] in [".", "-", "F", "L"] and
            (x == len(grid[y]) - 1 or grid[y][x + 1] in ["#", ".", "|", "F", "L"]) and
            (y == 0 or grid[y - 1][x] in ["#", ".", "-", "L", "J"]) and
            y != len(grid) - 1 and grid[y + 1][x] in [".", "|", "L", "J"]
    ):
        validTraces.append("7")
    if (
            (x == 0 or grid[y][x - 1] in ["#", ".", "|", "7", "J"]) and
            x != len(grid[y]) - 1 and grid[y][x + 1] in [".", "-", "7", "J"] and
            y != 0 and grid[y - 1][x] in [".", "|", "F", "7"] and
            (y == len(grid) - 1 or grid[y + 1][x] in ["#", ".", "-", "F", "7"])
    ):
        validTraces.append("L")
    if (
            x != 0 and grid[y][x - 1] in [".", "-", "F", "L"] and
            (x == len(grid[y]) - 1 or grid[y][x + 1] in ["#", ".", "|", "F", "L"]) and
            y != 0 and grid[y - 1][x] in [".", "|", "F", "7"] and
            (y == len(grid) - 1 or grid[y + 1][x] in ["#", ".", "-", "F", "7"])
    ):
        validTraces.append("J")
    return [t for t in validTraces if not doesTraceCauseLoop(grid, x, y, t)]

def doesTraceCauseLoop(grid, x, y, trace):
    connections = traceConnections[trace]
    neighbour1 = (x + connections[0][0], y + connections[0][1])
    neighbour2 = (x + connections[1][0], y + connections[1][1])
    if grid[neighbour1[1]][neighbour1[0]] in [".", "#"] or grid[neighbour2[1]][neighbour2[0]] in [".", "#"]:
        return False
    prev = (x, y)
    curr = neighbour1
    steps = 1
    while grid[curr[1]][curr[0]] not in [".", "#"]:
        steps += 1
        if curr == neighbour2:
            if steps < numberTraces:
                return True
            return False
        connections = traceConnections[grid[curr[1]][curr[0]]]
        nextNeighbour1 = (curr[0] + connections[0][0], curr[1] + connections[0][1])
        nextNeighbour2 = (curr[0] + connections[1][0], curr[1] + connections[1][1])
        if prev == nextNeighbour1:
            prev, curr = curr, nextNeighbour2
        elif prev == nextNeighbour2:
            prev, curr = curr, nextNeighbour1
        else:
            print("ERROR")
            exit(1)
    return False

def getUnresolved(grid):
    return [(x, y) for y in range(len(grid)) for x in range(len(grid[y])) if grid[y][x] == "."]

def countUnresolvedTraces(grid):
    count = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == ".":
                count +=1
    return count

def calculateTimeTaken(grid):
    timeTaken = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            value = grid[y][x]
            if value in ["|", "-", "F", "7", "L", "J"]:
                timeTaken += traceTimes[value] * (1 + y + x * 1000)
    return timeTaken

def solveGrid(grid, unresolved):
    placed = propagate(grid, unresolved)
    if placed is None:
        return False
    bestCell = None
    bestOptions = None
    for x, y in unresolved:
        if grid[y][x] == ".":
            options = getValidTraces(grid, x, y)
            if len(options) == 0:
                for placedX, placedY in placed:
                    grid[placedY][placedX] = "."
                return False
            if bestOptions is None or len(options) < len(bestOptions):
                bestCell = (x, y)
                bestOptions = options
                if len(bestOptions) == 2:
                    break
    if bestCell is None:
        return True
    bestX, bestY = bestCell
    for guess in bestOptions:
        grid[bestY][bestX] = guess
        if solveGrid(grid, unresolved):
            return True
        grid[bestY][bestX] = "."
    for placedX, placedY in placed:
        grid[placedY][placedX] = "."
    return False


def propagate(grid, unresolved):
    placed = []
    changed = True
    while changed:
        changed = False
        for x, y in unresolved:
            if grid[y][x] == ".":
                valid = getValidTraces(grid, x, y)
                if len(valid) == 0:
                    for placedX, placedY in placed:
                        grid[placedY][placedX] = "."
                    return None
                if len(valid) == 1:
                    grid[y][x] = valid[0]
                    placed.append((x, y))
                    changed = True
    return placed

file = loadInput(fileName)
grids = getGrids(file)
for grid in grids:
    countNumberOfTraces(grid)
    grid = resolveGrid(grid)
    unresolved = getUnresolved(grid)
    solveGrid(grid, unresolved)
    timeTaken = calculateTimeTaken(grid)
    print(timeTaken)
