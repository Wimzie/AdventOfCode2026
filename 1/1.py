input = open("input.txt").read().strip()

listOccurances = {}

for id in input.split():
    if(id in listOccurances): 
        listOccurances[id] += 1
        continue
    listOccurances[id] = 1

listOccurancesSorted = (sorted(listOccurances.items(), key=lambda pair: pair[1], reverse=True))
result = 1
for i in range(0,3):
    result *= int(listOccurancesSorted[i][0])

print(result)