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

def runProgram(acc, instructions):
    for instruction in instructions:
        if len(instruction) > 3:
            if instruction[3][0] == "<":
                if acc >= instruction[3][1]:
                    continue
            else:
                if acc <= instruction[3][1]:
                    continue
        if instruction[0] == "acc":
            x, y = acc, instruction[2]
        else:
            x, y = instruction[0], acc
        if instruction[1] == "+":
            acc = x + y
        else:
            acc = x - y
    return acc

file = loadInput(fileName)
instructions = parseInput(file)
acc = 2026
print(runProgram(acc, instructions))