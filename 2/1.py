input = open("./2/input.txt").read().strip()

distanceTraveled = 0

currentPosition = 1

colourValues = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

for colour in input:
    newPosition = colourValues[colour]

    if(newPosition < currentPosition):
        distanceTraveled += newPosition + (6 - currentPosition)
    elif(newPosition == currentPosition):
        distanceTraveled += 6
    else:
        distanceTraveled += (newPosition - currentPosition)
    currentPosition = newPosition

print(distanceTraveled)

        
