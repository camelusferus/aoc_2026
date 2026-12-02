#!/usr/bin/env python3
with open("inputs/input_02.txt") as f:
    input = [a for a in f.read().strip('\n')]

last = "r"
length = 0
colors = {a[1]:a[0] for a in enumerate("roygbv")}

sorted_input = sorted(input,key = lambda val: "oygbvr".index(val),reverse=True)

for i in sorted_input:
    step = (colors[i]-colors[last]) % len(colors)
    step = len(colors) if step == 0 else step
    length += step
    last = i

print(length)
