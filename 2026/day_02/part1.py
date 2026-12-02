import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

pattern = ['r', 'o', 'y', 'g', 'b', 'v']

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getDistanceTravelled(line):
    current = 0
    for character in line:
        currentIndex = current % len(pattern)
        newIndex = pattern.index(character)
        if currentIndex < newIndex:
            current += newIndex - currentIndex
        else:
            current += - currentIndex + len(pattern) + newIndex
    return current

file = loadInput(fileName)
for line in file:
    line = line.rstrip()
    print(getDistanceTravelled(line))