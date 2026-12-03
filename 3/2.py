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

    # Check for normal squares
    for i in range(int(x) + 1, width):
        if((y + "," + str(i)) in coords):
            difference = (i - int(x))

            if((str(int(y) + difference) + "," + x) in coords and ((y + "," + str(int(x) + difference)) in coords) and ((str(int(y) + difference) + "," + str(int(x) + difference)) in coords)):
                squares += 1

    # Check for diagonal squares
    i = 0
    for i in range(int(y) + 1, height - i):
        for j in range(int(x) + 1, width):
            if((str(i) + "," + str(j)) in coords):
                heightDiff = i - int(y)
                widthDiff = j - int(x)
                secondEdge = (str(i) + "," + str(j))
                secondEdgex = i
                secondEdgey = j
                thirdEdge = str(widthDiff + i) + "," + str(j - heightDiff)
                thirdEdgex = secondEdgey - heightDiff
                thirdEdgey = widthDiff + secondEdgex
                fourthEdge = str(thirdEdgey - heightDiff) + "," + str(thirdEdgex - widthDiff)

                if((thirdEdge in coords) and (fourthEdge in coords)):
                    squares += 1
                

print(squares)