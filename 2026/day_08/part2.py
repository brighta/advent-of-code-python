import sys
from math import isqrt

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def parseFile(file):
    seed = file[0].rstrip().split(" ")[1]
    start = int(file[1].rstrip().split(" ")[2]) + 100000000000000
    length = int(file[2].rstrip().split(" ")[2])
    return seed, start, length

def generateLengths(seed, start, length):
    target = start + length
    maxN = isqrt(2 * target) + 2
    lengths = [0] * (maxN + 1)
    lengths[0] = len(seed)
    n = 1
    while n <= maxN:
        lengths[n] = lengths[n - 1] + n
        if lengths[n] >= target:
            return lengths[: n + 1]
        n += 1
    return lengths

def findLetterAt(spot, seed, lengths):
    while spot > len(seed):
        step = len(lengths) - 1
        while step > 1 and lengths[step - 1] >= spot:
            step -= 1
        previousLength = lengths[step - 1]
        positionInTail = spot - previousLength
        chunkEnd = step + step - 1
        spot = chunkEnd - (positionInTail - 1)

    return seed[spot - 1]

file = loadInput(fileName)
seed, start, length = parseFile(file)
lengths = generateLengths(seed, start, length)
password = "".join(findLetterAt(pos, seed, lengths) for pos in range(start, start + length))
print(password)
