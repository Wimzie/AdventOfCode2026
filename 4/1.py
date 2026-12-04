inputLines = open("./4/input.txt").read().splitlines()
import re
from collections import Counter

totalInstructions = 0

def iterateOverLine(line, coloursToMatch, currentPosition, nextColour):
    global currentLowestValue
    if(not (currentPosition == len(line)) and line[currentPosition] == "?"):
        line = line[:currentPosition] + nextColour + line[currentPosition+1:]

    if(currentPosition == len(line) - 1):            
        for i in range(1, len(line)):
            if(len(line[:i]) % len(line) == 0):
                pattern = "(" + line[:i] + ")+"
            else:
                pattern = line[:i] * ((len(line[:i]) // len(line)) + 1) + line[:len(line) - len(line[:i])]
            if(re.search(pattern, line)):
                return (i)
        return 0
            
    if line[currentPosition] != "?":
        for colour in coloursToMatch:
            returnValue = iterateOverLine(line, coloursToMatch, currentPosition+1, colour)
            if returnValue and (returnValue < currentLowestValue):
                currentLowestValue = returnValue
            if currentLowestValue == len(coloursToMatch):
                return

    


for line in inputLines:
    colours = re.findall("[a-z]{1,}", line)

    if not "?" in line:
        for i in range(1, len(line)):
            if(len(line[:i]) % len(line) == 0):
                pattern = "(" + line[:i] + ")+"
            else:
                pattern = line[:i] * ((len(line[:i]) // len(line)) + 1) + line[:len(line) - len(line[:i])]
            if(re.search(pattern, line)):
                totalInstructions += i
                break
        continue

    if not colours:
        totalInstructions += 1
        continue

    regex = "(^[a-z]{1,}\?)|(\?[a-z]{1,}\?)|(\?[a-z]{1,}$)"

    sections = re.findall(regex, line)

    d = Counter(line)
    duplicates = [c for c, count in d.items() if count > 1]

    coloursFixed = ""
    for colour in colours:
        coloursFixed += colour

    coloursFixed = ''.join(set(coloursFixed))

    lowestValue = len(line)
    for colour in coloursFixed:
        currentLowestValue = len(line)
        instructions = iterateOverLine(line, line.replace("?", ""), 0, colour)
        if currentLowestValue < lowestValue:
            lowestValue = currentLowestValue

    totalInstructions += lowestValue

print(totalInstructions)

