#!/usr/bin/env python3
with open("inputs/input_04.txt") as f:
    input = f.read().strip('\n').split('\n')

barcode_lengths = 0

for barcode in input:
    for needed_length in range(1,len(barcode)+1):
        possible = True
        for i in range(needed_length):
            if len(set(barcode[i::needed_length]) - {'?'}) > 1:
                possible = False
        if possible:
            barcode_lengths += needed_length
            break

print(barcode_lengths)
