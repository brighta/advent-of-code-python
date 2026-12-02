import sys
from collections import Counter

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

pattern = ['r', 'v', 'b', 'g', 'y', 'o']

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getFrequencies(numbers):
    return Counter(numbers)

def getMaxDistanceTravelled(frequencies):
    count = 0
    gapToNextCharacter = 6
    for character in pattern:
        if character in frequencies:
            count += gapToNextCharacter
            gapToNextCharacter = 5
            count += (frequencies[character] - 1) * 6
        else:
            gapToNextCharacter -= 1
    return count

file = loadInput(fileName)
for line in file:
    line = line.rstrip()
    frequencies = getFrequencies(line)
    print(getMaxDistanceTravelled(frequencies))
