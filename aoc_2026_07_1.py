import re

with open("inputs/input_07.txt") as f:
    input = {a.split(" ")[0]:a.split(" ",1)[1] for a in f.read().strip('\n').split('\n')}

def get_loc(name: str):
    loc_descr = input[name]
    match loc_descr:
        case s if (m := re.fullmatch(r"is at (\d+),(\d+)",s)):
            return (int(m.group(1)),int(m.group(2)))
        case s if (m := re.fullmatch(r"is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)",s)):
            return tuple(map(sum,zip((int(m.group(1)),int(m.group(2))),get_loc(m.group(3)))))
        case s if (m := re.fullmatch(r"is between ([A-Z]+) and ([A-Z]+)",s)):
            a = get_loc(m.group(1))
            b = get_loc(m.group(2))
            return ((a[0]+b[0])/2,(a[1]+b[1])/2)

shovel = get_loc("SHOVEL")
print(f"{int(shovel[0])},{int(shovel[1])}")
