#!/usr/bin/env python3
from collections import defaultdict
with open("inputs/input_01.txt") as f:
    input = [a for a in f.read().strip('\n').split("\n")]

frequencies = defaultdict(int)
for i in input:
    frequencies[int(i)] += 1

top_frequencies = sorted(zip(frequencies.values(),frequencies.keys()))[::-1]

print(top_frequencies[0][1]*top_frequencies[1][1]*top_frequencies[2][1])


