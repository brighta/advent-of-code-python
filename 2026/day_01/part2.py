import sys
from collections import Counter
from math import prod

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def turnListIntoNumbers(strings):
    return [int(x) for x in strings]

def getFrequencies(numbers):
    return Counter(numbers)

def getNumbersSortedByFrequency(frequencies):
    return [k for k, _ in frequencies.most_common()]

file = loadInput(fileName)
numbers = turnListIntoNumbers(file)
frequencies = getFrequencies(numbers)
sortedNumbers = getNumbersSortedByFrequency(frequencies)
print(prod(sortedNumbers[-3:]))