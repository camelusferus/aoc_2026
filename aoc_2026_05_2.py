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

going_on = True

while(going_on):
    going_on = False
    possible_inputs = possible_results | {0}
    for number in possible_inputs:
        for j in input:
            result = do_calc(number,j)
            if result < 10000 and result not in possible_results:
                possible_results.add(result)
                going_on = True

print(sum(possible_results))
