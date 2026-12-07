import sys
from collections import deque

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getLights(file):
    lights = {}
    for line in file:
        lineParts = line.rstrip().split("-")
        light = int(lineParts[0])
        connectedLights = map(int, list(lineParts[1].split(",")))
        for connectedLight in connectedLights:
            lights = addConnections(lights, light, connectedLight)
    return lights

def addConnections(lights, light1, light2):
    if light1 in lights:
        lights[light1].add(light2)
    else:
        lights[light1] = {light2}
    if light2 in lights:
        lights[light2].add(light1)
    else:
        lights[light2] = {light1}
    return lights

def getCoordinates(fileName):
    if "sample" in fileName:
        return {
            1: (11, 20),
            2: (10, 22),
            3: (12, 20)
        }
    return {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }

requiredLight = 0
distances = {}
queue = deque()

def setRequiredLight(fileName):
    global requiredLight
    if "sample" in fileName:
        requiredLight = 7
    else:
        requiredLight = 2026

def getDistancesFrom(start, lights):
    nextDistance = distances[start] + 1
    for nextLight in lights[start]:
        if nextLight not in distances:
            distances[nextLight] = nextDistance
            queue.append(nextLight)

def getAllPossibleCoordinates(coordinate, distance):
    possibleCoordinates = set()
    for x in range(0, distance + 1):
        y = distance - x
        possibleCoordinates.add((coordinate[0] + x, coordinate[1] + y))
        possibleCoordinates.add((coordinate[0] + x, coordinate[1] - y))
        possibleCoordinates.add((coordinate[0] - x, coordinate[1] + y))
        possibleCoordinates.add((coordinate[0] - x, coordinate[1] - y))
    return possibleCoordinates

def matchesAnchorDistances(point, anchorCoordinates, anchorDistances, lightId):
    px, py = point
    for anchorId, (ax, ay) in anchorCoordinates.items():
        if abs(px - ax) + abs(py - ay) != anchorDistances[anchorId][lightId]:
            return False
    return True

def resolveCoordinatesFromAnchors(lights, anchorCoordinates, anchorDistances, targetLight):
    placedLights = dict(anchorCoordinates)
    usedCoords = set(anchorCoordinates.values())
    walkQueue = deque(anchorCoordinates.keys())

    while walkQueue:
        currentLight = walkQueue.popleft()
        cx, cy = placedLights[currentLight]
        adjacentCoords = [
            (cx + 1, cy),
            (cx - 1, cy),
            (cx, cy + 1),
            (cx, cy - 1)
        ]

        for nextLight in lights[currentLight]:
            if nextLight in placedLights:
                continue

            validSpots = [
                spot for spot in adjacentCoords
                if spot not in usedCoords
                and matchesAnchorDistances(spot, anchorCoordinates, anchorDistances, nextLight)
            ]

            if len(validSpots) == 1:
                chosen = validSpots[0]
                placedLights[nextLight] = chosen
                usedCoords.add(chosen)
                walkQueue.append(nextLight)

    return placedLights.get(targetLight)

file = loadInput(fileName)
lights = getLights(file)
coordinates = getCoordinates(fileName)
setRequiredLight(fileName)

possibleCoordinateSets = []
allDistances = {}

for anchorId in coordinates:
    distances = {anchorId: 0}
    queue = deque()
    queue.append(anchorId)
    while len(queue) != 0:
        light = queue.popleft()
        getDistancesFrom(light, lights)
    possibleCoordinateSets.append(
        getAllPossibleCoordinates(coordinates[anchorId], distances[requiredLight])
    )
    allDistances[anchorId] = distances

candidates = set.intersection(*possibleCoordinateSets)
resolved = resolveCoordinatesFromAnchors(lights, coordinates, allDistances, requiredLight)
if resolved is not None:
    print("Resolved coordinate for {}: {}".format(requiredLight, resolved))

# Got some help from Gemini with solving Part 2.