#!/usr/bin/env python3
with open("inputs/input_03.txt") as f:
    input = f.read().strip('\n').split('\n\n')
    fields = [[[a for a in line] for line in field.split("\n")] for field in input]
    dimensions = [{"y": len(field.split("\n")), "x": len(field.split('\n')[0])} for field in input]
    positions = [[(x[0],y[0]) for y in enumerate(field) for x in enumerate(y[1]) if field[x[0]][y[0]] == '#'] for field in fields]

counter = 0
for i in range(len(positions)):
    pos_set = set(positions[i])
    for position in positions[i]:
        for j in range(1,dimensions[i]["x"]):
            for k in range(0, dimensions[i]["y"]):
                if {(position[0]+j,position[1]+k),
                    (position[0]+j-k,position[1]+j+k),
                    (position[0]-k,position[1]+j)} <= pos_set:
                    counter += 1

print(counter)
