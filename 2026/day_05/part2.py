import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

visited = {0}
queue = {"0"}

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getActions(line):
    return line[1:-1].split('] [')

def performActions(number, actions):
    for action in actions:
        newNumber = performAction(number, action)
        if newNumber not in visited:
            visited.add(newNumber)
            queue.add(str(newNumber))

def performAction(number, action):
    if len(action) == 1:
        if number == "0":
            number = action
        else:
            number = getNewNumber(number, number + action)
    elif action[0] == "*":
        number = getNewNumber(number, "{}".format(int(number) * int(action[1])))
    elif action[0] == "/":
        number = getNewNumber(number, "{}".format(int(int(number) / int(action[1]))))
    elif action[1:3] == "->":
        number = getNewNumber(number, number.replace(action[0], action[3]))
    elif action == "oct":
        number = getNewNumber(number, oct(int(number))[2:])
    elif action == "bksp":
        if len(number) == 1:
            number = "0"
        else:
            number = number[:-1]
    else:
        print("ERROR: action = {}".format(action))
        exit(1)
    return int(number)

def getNewNumber(number, newNumber):
    if len(newNumber) < 5:
        return newNumber
    return number

file = loadInput(fileName)
actions = getActions(file[0].rstrip())
while len(queue) > 0:
    performActions(queue.pop(), actions)
print(sum(visited))