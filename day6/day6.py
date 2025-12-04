from collections import defaultdict

data = [tuple(map(int, l.split(", "))) for l in open("day6.txt").read().splitlines()]
cMin, rMin, cMax, rMax = (0, 0, max([t[0] for t in data]), max([t[1] for t in data]))

conn = defaultdict(dict)
for c in range(cMin, cMax + 1):
    for r in range(rMin, rMax + 1):
        # if (c, r) in data:
        # continue
        distances = []
        for pc, pr in data:
            manhattan_dist = sum([abs(c - pc), abs(r - pr)])
            distances.append((manhattan_dist, (pc, pr)))
        d = [t[0] for t in distances]
        if c == 0 or c == cMax or r == 0 or r == rMax:
            infinite = True
        else:
            infinite = d.count(min(d)) != 1
        conn[(c, r)]["closest"] = [t[1] for t in distances if t[0] == min(d)]
        conn[(c, r)]["infinite"] = infinite
        conn[(c, r)]["distances"] = distances

# Part 1
if True:
    valid = defaultdict(list[bool])
    for c, con in conn.items():
        if len(con["closest"]) == 1:
            p = con["closest"][0]
            valid[p].append(con["infinite"])

    ans = 0
    for k, v in valid.items():
        if True not in v:
            if len(v) > ans:
                ans = len(v)

    print(f"Largest area is {ans}")

# Part 2
if True:
    candidates = []
    for c, con in conn.items():
        d = sum([t[0] for t in con["distances"]])
        if d < 10_000:
            candidates.append(c)

    print(f"Largest region is {len(candidates)}")
