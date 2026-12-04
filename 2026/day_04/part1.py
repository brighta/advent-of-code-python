import sys
from collections import Counter
from math import prod

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getNumberInstructions(line):
    characters = list(line)
    characterSet = set(line)
    if len(characterSet) == 1 or len(listWithoutWildcards(characterSet)) == 1:
        return 1
    for i in range(2, int(len(characters))):
        brokenDownList = breakDownList(characters, i)
        if validateBrokenDownList(brokenDownList):
            return i
    return len(characters)

def listWithoutWildcards(characterSet):
    return [x for x in characterSet if x != '?']

def breakDownList(characters, i):
    listOfLists = [characters[j: j + i] for j in range(0, len(characters), i)]
    listOfLists[-1].extend(["?" for k in range(len(listOfLists[0]) - len(listOfLists[-1]))])
    return listOfLists

def validateBrokenDownList(brokenDownList):
    for i in range(len(brokenDownList[0])):
        if len(listWithoutWildcards(set([row[i] for row in brokenDownList]))) > 1:
            return False
    return True

file = loadInput(fileName)
count = 0
for line in file:
    line = line.rstrip()
    numberInstructions = getNumberInstructions(line)
    count += numberInstructions
print(count)