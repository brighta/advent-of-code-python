import sys
from math import prod

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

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

def findRobots(grid):
    return [(x, y) for y in range(len(grid)) for x in range(len(grid[y])) if grid[y][x] == "@"]

def getFewestInstructions(grid, coordinate, lastCoordinate, count):
    (x, y) = coordinate
    if grid[y][x] == "S":
        return count
    validNeighbours = findValidNeighbours(grid, coordinate)
    newCounts = []
    for validNeighbour in validNeighbours:
        if validNeighbour != lastCoordinate:
            newCounts.append(getFewestInstructions(grid, validNeighbour, coordinate, count + 1))
    if len(newCounts) == 0:
        return sys.maxsize
    return min(newCounts)

def findValidNeighbours(grid, coordinates):
    validNeighbours = []
    (x, y) = coordinates
    if grid[y-1][x] in [".", "S"]:
        validNeighbours.append((x, y-1))
    if grid[y+1][x] in [".", "S"]:
        validNeighbours.append((x, y+1))
    if grid[y][x-1] in [".", "S"]:
        validNeighbours.append((x-1, y))
    if grid[y][x+1] in [".", "S"]:
        validNeighbours.append((x+1, y))
    return validNeighbours

file = loadInput(fileName)
grids = getGrids(file)
fewestInstructionsForGrids = []
for grid in grids:
    robots = findRobots(grid)
    fewestInstructions = []
    for robot in robots:
        fewestInstructions.append(getFewestInstructions(grid, robot, None, 0))
    fewestInstructionsForGrids.append(sum(fewestInstructions))
print(prod(fewestInstructionsForGrids))
