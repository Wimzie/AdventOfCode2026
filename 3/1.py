inputLines = open("./3/input.txt").read().splitlines()

width = len(inputLines[0])
height = len(inputLines)

coords = []

for i in range(0, width):
    for j in range(0, height):
        if inputLines[i][j] == "#":
            coords.append(str(i) + "," + str(j))

squares = 0

for coord in coords:
    y = coord.split(",")[0]
    x = coord.split(",")[1]

    for i in range(int(x) + 1, width):
        if((y + "," + str(i)) in coords):
            difference = (i - int(x))

            if((str(int(y) + difference) + "," + x) in coords and ((y + "," + str(int(x) + difference)) in coords) and ((str(int(y) + difference) + "," + str(int(x) + difference)) in coords)):
                squares += 1

print(squares)