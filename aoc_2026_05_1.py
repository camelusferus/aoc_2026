#!/usr/bin/env python3
import re

with open("inputs/input_05.txt") as f:
    input = f.read().strip('\n').split()

possible_results = {0}

def do_calc(number: int, operation: str):
    match operation:
        case '[bksp]':
            return number // 10
        case '[oct]':
            return int(oct(number)[2:])
        case s if (m := re.fullmatch(r"\[\*(\d+)\]",s)):
            return number * int(m.group(1))
        case s if (m := re.fullmatch(r"\[\/(\d+)\]",s)):
            return number // int(m.group(1))
        case s if (m := re.fullmatch(r"\[(\d+)->(\d+)\]",s)):
            return int(str(number).replace(m.group(1),m.group(2)))
        case s if (m := re.fullmatch(r"\[(\d+)\]",s)):
            return number * 10 + int(m.group(1))

for i in input:
    for j in input:
        for k in input:
            result_1 = do_calc(0,i)
            possible_results.add(result_1)
            result_2 = do_calc(result_1,j)
            possible_results.add(result_2)
            result_3 = do_calc(result_2,k)
            possible_results.add(result_3)

print(sum(possible_results))
