import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getLocations(file):
    locations = {}
    for line in file:
        lineParts = line.rstrip().split(" ")
        if lineParts[2] == "at":
            coordinates = list(map(int, lineParts[3].split(",")))
            locations[lineParts[0]] = ["at", coordinates]
        elif lineParts[3] == "from":
            distances = list(map(int, lineParts[2].split(",")))
            locations[lineParts[0]] = ["from", distances, lineParts[4]]
        elif lineParts[2] == "between":
            locations[lineParts[0]] = ["between", lineParts[3], lineParts[5]]
    return locations

def find(locationName):
    location = locations[locationName]
    if location[0] == "at":
        return location[1]
    if location[0] == "from":
        fromLocation = find(location[2])
        return setLocation(locationName, [fromLocation[0] + location[1][0], fromLocation[1] + location[1][1]])
    if location[0] == "between":
        between1 = find(location[1])
        between2 = find(location[2])

        return setLocation(locationName, [int((between1[0] + between2[0]) / 2), int((between1[1] + between2[1]) / 2)])

def setLocation(locationName, location):
    locations[locationName] = location
    return location

file = loadInput(fileName)
locations = getLocations(file)
shovelLocation = find("SHOVEL")
print("{},{}".format(shovelLocation[0], shovelLocation[1]))