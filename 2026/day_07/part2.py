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
        locationName = lineParts[0]
        location = getOrCreateLocation(locations, locationName)
        if lineParts[2] == "at":
            coordinates = list(map(int, lineParts[3].split(",")))
            location["at"] = coordinates
        elif lineParts[3] == "from":
            distances = list(map(int, lineParts[2].split(",")))
            setLocation(location, "from", [distances, lineParts[4]])
            oppositeDistance = [distances[0] * -1, distances[1] * -1]
            oppositeLocation = getOrCreateLocation(locations, lineParts[4])
            setLocation(oppositeLocation, "from", [oppositeDistance, locationName])
            locations[lineParts[4]] = oppositeLocation
        elif lineParts[2] == "between":
            setLocation(location, "between", [lineParts[3], lineParts[5]])
            onFromLocation = getOrCreateLocation(locations, lineParts[5])
            setLocation(onFromLocation, "onFrom", [locationName, lineParts[3]])
            locations[lineParts[5]] = onFromLocation
            backFromLocation = getOrCreateLocation(locations, lineParts[3])
            setLocation(backFromLocation, "backFrom", [lineParts[5], locationName])
            locations[lineParts[3]] = backFromLocation
        locations[locationName] = location
    return locations

def getOrCreateLocation(locations, locationName):
    if locationName in locations:
        return locations[locationName]
    else:
        return {}

def setLocation(location, key, value):
    if key in location:
        location[key].append(value)
    else:
        location[key] = [value]
    return location

def find(locationName, lettersTried):
    newLettersTried = lettersTried + [locationName]
    if len(newLettersTried) != len(set(newLettersTried)):
        return None
    location = locations[locationName]
    if "at" in location:
        return location['at']
    if "from" in location:
            fromLocations = location["from"].copy()
            fromLocation = None
            while fromLocation is None and len(fromLocations) != 0:
                fromLocationDetails = fromLocations.pop()
                fromLocation = find(fromLocationDetails[1], newLettersTried)
            if fromLocation is not None:
                return setLocationAt(locationName, [fromLocation[0] + fromLocationDetails[0][0], fromLocation[1] + fromLocationDetails[0][1]])
    if "between" in location:
        betweenLocations = location["between"].copy()
        between1 = None
        between2 = None
        while (between1 is None or between2 is None) and len(betweenLocations) != 0:
            betweenLocationDetails = betweenLocations.pop()
            between1 = find(betweenLocationDetails[0], newLettersTried)
            between2 = find(betweenLocationDetails[1], newLettersTried)
        if between1 is not None and between2 is not None:
            return setLocationAt(locationName, [int((between1[0] + between2[0]) / 2), int((between1[1] + between2[1]) / 2)])
    if "onFrom" in location:
        onFromLocations = location["onFrom"].copy()
        mid = None
        other = None
        while (mid is None or other is None) and len(onFromLocations) != 0:
            onFromLocationDetails = onFromLocations.pop()
            mid = find(onFromLocationDetails[0], newLettersTried)
            other = find(onFromLocationDetails[1], newLettersTried)
        if mid is not None and other is not None:
            return setLocationAt(locationName, [2 * mid[0] - other[0], 2 * mid[1] - other[1]])
    if "backFrom" in location:
        backFromLocations = location["backFrom"].copy()
        mid = None
        other = None
        while (mid is None or other is None) and len(backFromLocations) != 0:
            backFromLocationDetails = backFromLocations.pop()
            mid = find(backFromLocationDetails[1], newLettersTried)
            other = find(backFromLocationDetails[0], newLettersTried)
        if mid is not None and other is not None:
            return setLocationAt(locationName, [2 * mid[0] - other[0], 2 * mid[1] - other[1]])
    return None

def setLocationAt(locationName, value):
    location = getOrCreateLocation(locations, locationName)
    location["at"] = value
    locations[locationName] = location
    return value

file = loadInput(fileName)
locations = getLocations(file)
# for location in locations:
#     print("{} -> {}".format(location, locations[location]))
count = 0
xLocation = None
while xLocation is None:
    newCount = 0
    for locationName in locations:
        location = find(locationName, [])
        if locationName == "X":
            xLocation = location
        if location is not None:
            newCount += 1
    print(newCount)
    if newCount == count:
        exit(0)
    count = newCount
print("{},{}".format(xLocation[0], xLocation[1]))