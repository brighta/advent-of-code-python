import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def parseInput(file):
    instructions = []
    for row in file:
        rowParts = row.rstrip().split(" ")[2:]
        instruction = [
            int(rowParts[0]) if rowParts[0] != "acc" else rowParts[0],
            rowParts[1],
            int(rowParts[2]) if rowParts[2] != "acc" else rowParts[2]
        ]
        if len(rowParts) > 3:
            instruction.append([rowParts[5], int(rowParts[6])])
        instructions.append(instruction)
    return instructions

def runProgramInReverse(acc, instructions):
    count = 0
    possibleAccValueRanges = [[acc, acc]]
    for instruction in reversed(instructions):
        newPossibleAccRangeValues = []
        for possibleAccValueRange in possibleAccValueRanges:
            if instruction[0] == "acc":
                x = instruction[2]
            else:
                x = instruction[0]
            if instruction[1] == "+":
                newPossibleAccValueRange = [possibleAccValueRange[0] - x, possibleAccValueRange[1] - x]
            else:
                newPossibleAccValueRange = [x - possibleAccValueRange[1], x - possibleAccValueRange[0]]
            if len(instruction) > 3:
                if instruction[3][0] == "<":
                    if newPossibleAccValueRange[0] < instruction[3][1]:
                        newPossibleAccRangeValues.append([newPossibleAccValueRange[0], min(newPossibleAccValueRange[1], instruction[3][1] - 1)])
                    oldFilteredLow = max(possibleAccValueRange[0], instruction[3][1])
                    oldFilteredHigh = possibleAccValueRange[1]
                    if oldFilteredLow <= oldFilteredHigh:
                        newPossibleAccRangeValues.append([oldFilteredLow, oldFilteredHigh])
                else:
                    if newPossibleAccValueRange[1] > instruction[3][1]:
                        newPossibleAccRangeValues.append([max(newPossibleAccValueRange[0], instruction[3][1] + 1), newPossibleAccValueRange[1]])
                    oldFilteredLow = possibleAccValueRange[0]
                    oldFilteredHigh = min(possibleAccValueRange[1], instruction[3][1])
                    if oldFilteredLow <= oldFilteredHigh:
                        newPossibleAccRangeValues.append([oldFilteredLow, oldFilteredHigh])
            else:
                newPossibleAccRangeValues.append(newPossibleAccValueRange)
        possibleAccValueRanges = mergeIntervals(newPossibleAccRangeValues)
        count += 1
        print("{:3} - {:15} - {:6} - {:6}".format(count, calculateTotalNumbersWithinRanges(possibleAccValueRanges), len(possibleAccValueRanges), len(newPossibleAccRangeValues)))
    return possibleAccValueRanges

def mergeIntervals(intervals):
    if not intervals:
        return []
    intervals.sort(key = lambda x: x[0])
    merged = [intervals[0]]
    for current in intervals[1:]:
        previous = merged[-1]
        if current[0] <= previous[1] + 1:
            previous[1] = max(previous[1], current[1])
        else:
            merged.append(current)
    return merged

def calculateTotalNumbersWithinRanges(ranges):
    return sum([high - low + 1 for low, high in ranges])

file = loadInput(fileName)
instructions = parseInput(file)
acc = 999999
locationIdRanges = runProgramInReverse(acc, instructions)
print(calculateTotalNumbersWithinRanges(locationIdRanges))