import sys
from math import prod
from heapq import heappush, heappop

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

distancesToShelters = dict()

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

def findShelters(grid):
    return [(x, y) for y in range(len(grid)) for x in range(len(grid[y])) if grid[y][x] == "S"]

def findRobots(grid):
    return [(x, y) for y in range(len(grid)) for x in range(len(grid[y])) if grid[y][x] == "@"]

def getDistancesToShelters(grid):
    global distancesToShelters
    distancesToShelters.clear()
    shelters = findShelters(grid)
    for shelter in shelters:
        distancesToShelters[shelter] = 0
        walkToRobot(grid, shelter, 0)

def walkToRobot(grid, coordinate, count):
    global distancesToShelters
    validNeighbours = findValidNeighbours(grid, coordinate)
    newCounts = []
    for validNeighbour in validNeighbours:
        if validNeighbour not in distancesToShelters:
            distancesToShelters[validNeighbour] = count + 1
            newCounts.append(walkToRobot(grid, validNeighbour, count + 1))
    if len(newCounts) == 0:
        return
    return

def findValidNeighbours(grid, coordinates):
    validNeighbours = []
    (x, y) = coordinates
    if grid[y-1][x] in [".", "@"]:
        validNeighbours.append((x, y-1))
    if grid[y+1][x] in [".", "@"]:
        validNeighbours.append((x, y+1))
    if grid[y][x-1] in [".", "@"]:
        validNeighbours.append((x-1, y))
    if grid[y][x+1] in [".", "@"]:
        validNeighbours.append((x+1, y))
    return validNeighbours

def getFewestInstructions(grid, initialRobotPositions):
    totalStepsRemaining = max(distancesToShelters[coordinates] for coordinates in robots)
    priorityQueue = []
    heappush(priorityQueue, (totalStepsRemaining, 0, initialRobotPositions))
    fewestStepsToState = {initialRobotPositions: 0}
    while len(priorityQueue) > 0:
        totalStepsRemaining, stepsTaken, robotPositions = heappop(priorityQueue)
        if stepsTaken > fewestStepsToState.get(robotPositions, stepsTaken):
            continue
        if all(grid[y][x] == "S" for x, y in robotPositions):
            return stepsTaken
        for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
            nextRobotPositions = tuple((x + dx, y + dy) if grid[y+dy][x+dx] != "#" else (x, y) for x, y in robotPositions)
            if nextRobotPositions == robotPositions:
                continue
            nextSteps = stepsTaken + 1
            if nextSteps < fewestStepsToState.get(nextRobotPositions, sys.maxsize):
                fewestStepsToState[nextRobotPositions] = nextSteps
                nextStepsRemaining = max(distancesToShelters[coordinates] for coordinates in nextRobotPositions)
                heappush(priorityQueue, (nextSteps + nextStepsRemaining, nextSteps, nextRobotPositions))

file = loadInput(fileName)
grids = getGrids(file)
fewestInstructionsForGrids = []
for grid in grids:
    getDistancesToShelters(grid)
    robots = tuple(findRobots(grid))
    fewestInstructionsForGrids.append(getFewestInstructions(grid, robots))
print(prod(fewestInstructionsForGrids))
