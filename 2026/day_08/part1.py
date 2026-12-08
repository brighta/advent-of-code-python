import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def parseFile(file):
    seed = file[0].rstrip().split(" ")[1]
    start = int(file[1].rstrip().split(" ")[2])
    length = int(file[2].rstrip().split(" ")[2])
    return seed, start, length

def generatePassword(seed, start, length):
    n = 1
    while len(seed) < start + length + 1:
        seed = seed + seed[n - 1:n + n - 1][::-1]
        n += 1
    return seed[start - 1: start + length - 1]

file = loadInput(fileName)
seed, start, length = parseFile(file)
password = generatePassword(seed, start, length)
print(password)
