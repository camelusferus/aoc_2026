#!/usr/bin/env python3
with open("inputs/input_04.txt") as f:
    input = [a for a in f.read().strip('\n') if a != '\n']

barcode_lengths = 0

for needed_length in range(1,len(input)+1):
    possible = True
    for i in range(needed_length):
        if len(set(input[i::needed_length]) - {'?'}) > 1:
            possible = False
    if possible:
        print(needed_length)
        break
