import string

def solve1(line):
    while True:
        reactions = 0
        for char in string.ascii_lowercase:
            for pair in [char+char.upper(), char.upper()+char]:
                if pair in line:
                    line = line.replace(pair, "")
                    reactions += 1
        if reactions == 0:
            break;

    return len(line)

def solve2(line):
    products = []
    for char in string.ascii_lowercase:
        nline = line.replace(char, "").replace(char.upper(), "")
        products.append(solve1(nline))
    return min(products)

file = open("day5t.txt").read().splitlines()[0]
print("Part 1:", solve1(file))
print("Part 2:", solve2(file))
