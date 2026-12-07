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

def getCorners(lights):
    corners = []
    for light in lights:
        if len(lights[light]) == 2:
            corners.append(light)
    return corners;

distances = {}
queue = deque

def getDistancesFrom(start, lights):
    nextDistance = distances[start] + 1
    for nextLight in lights[start]:
        if nextLight not in distances:
            distances[nextLight] = nextDistance
            queue.append(nextLight)



file = loadInput(fileName)
lights = getLights(file)
corners = getCorners(lights)
distancesFromCorners = []
for corner in corners:
    distances = {corner: 0}
    queue = deque()
    queue.append(corner)
    while len(queue) != 0:
        light = queue.popleft()
        getDistancesFrom(light, lights)
    distancesFromCorners.append(distances)
for light in lights:
    if len(set([d[light] for d in distancesFromCorners])) == 1:
        print(light)