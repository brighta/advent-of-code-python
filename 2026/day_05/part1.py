import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getActions(line):
    return line[1:-1].split('] [')

def performActions(action1, action2, action3):
    number = "0"
    for action in [action1, action2, action3]:
        if len(action) == 1:
            if number == "0":
                number = action
            else:
                number += action
        elif action[0] == "*":
            number = "{}".format(int(number) * int(action[1]))
        elif action[0] == "/":
            number = "{}".format(int(int(number) / int(action[1])))
        elif action[1:3] == "->":
            number = number.replace(action[0], action[3])
        elif action == "oct":
            number = oct(int(number))[2:]
        elif action == "bksp":
            if len(number) == 1:
                number = "0"
            else:
                number = number[:-1]
        else:
            print("ERROR: action = {}".format(action))
            exit(1)
    return int(number)

file = loadInput(fileName)
actions = getActions(file[0].rstrip())
numbers = {0}
for action1 in actions:
    for action2 in actions:
        for action3 in actions:
            numbers.add(performActions(action1, action2, action3))
print(sum(numbers))