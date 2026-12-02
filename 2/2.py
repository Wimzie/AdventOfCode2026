input = open("./2/input.txt").read().strip()

listOccurances = {}

for id in input:
    if(id in listOccurances): 
        listOccurances[id] += 1
        continue
    listOccurances[id] = 1

listOccurances = (sorted(listOccurances.items(), key=lambda pair: pair[1], reverse=True))

amountOfLetters = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}

print(listOccurances)
for i in range(0, len(listOccurances)):
    print(amountOfLetters[listOccurances[i][0]])
    amountOfLetters[listOccurances[i][0]] = (listOccurances[i])[1]


distanceTraveled = (amountOfLetters["r"] * 6) + (amountOfLetters["o"] * 6) + (amountOfLetters["y"] * 6) + (amountOfLetters["g"] * 6) + (amountOfLetters["b"] * 6) + (amountOfLetters["v"] * 6) - 5

print(distanceTraveled)