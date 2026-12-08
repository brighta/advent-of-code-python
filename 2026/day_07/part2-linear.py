import sys
import numpy as np

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def solveXWithLinearSystem(lines):
    names = []
    nameToIdx = {}

    def idxOf(name):
        if name not in nameToIdx:
            nameToIdx[name] = len(names)
            names.append(name)
        return nameToIdx[name]

    parsed = []
    for line in lines:
        parts = line.rstrip().split(" ")
        if not parts or parts[0] == "":
            continue
        loc = parts[0]
        idxOf(loc)
        if parts[2] == "at":
            coords = list(map(int, parts[3].split(",")))
            parsed.append(("at", loc, coords))
        elif parts[3] == "from":
            deltas = list(map(int, parts[2].split(",")))
            src = parts[4]
            idxOf(src)
            parsed.append(("from", loc, src, deltas))
        elif parts[2] == "between":
            a, b = parts[3], parts[5]
            idxOf(a)
            idxOf(b)
            parsed.append(("between", loc, a, b))

    n = len(names)
    rowsX, rhsX = [], []
    rowsY, rhsY = [], []

    for rule in parsed:
        if rule[0] == "at":
            _, loc, (vx, vy) = rule
            rx = [0.0] * n
            rx[nameToIdx[loc]] = 1.0
            rowsX.append(rx)
            rhsX.append(float(vx))

            ry = [0.0] * n
            ry[nameToIdx[loc]] = 1.0
            rowsY.append(ry)
            rhsY.append(float(vy))
        elif rule[0] == "from":
            _, loc, src, (dx, dy) = rule
            rx = [0.0] * n
            rx[nameToIdx[loc]] = 1.0
            rx[nameToIdx[src]] = -1.0
            rowsX.append(rx)
            rhsX.append(float(dx))

            ry = [0.0] * n
            ry[nameToIdx[loc]] = 1.0
            ry[nameToIdx[src]] = -1.0
            rowsY.append(ry)
            rhsY.append(float(dy))
        elif rule[0] == "between":
            _, mid, a, b = rule
            r = [0.0] * n
            r[nameToIdx[mid]] = 2.0
            r[nameToIdx[a]] -= 1.0
            r[nameToIdx[b]] -= 1.0
            rowsX.append(r)
            rhsX.append(0.0)

            rowsY.append(list(r))
            rhsY.append(0.0)

    solX, _, _, _ = np.linalg.lstsq(np.array(rowsX), np.array(rhsX), rcond=None)
    solY, _, _, _ = np.linalg.lstsq(np.array(rowsY), np.array(rhsY), rcond=None)

    xIdx = nameToIdx["X"]
    return [int(round(solX[xIdx])), int(round(solY[xIdx]))]

file = loadInput(fileName)
xLocation = solveXWithLinearSystem(file)
print("{},{}".format(xLocation[0], xLocation[1]))

# Got a lot of help from Gemini with solving Part 2.