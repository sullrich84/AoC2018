from datetime import datetime, timedelta
from collections import defaultdict

def solve(data):
    data = sorted(data, key=lambda x: x[0]) 
    rec, guard = (defaultdict(lambda: [0]*60), None)

    for ts, action in data:
        if action.startswith("Guard #"):
            guard = int(action.split(" ")[1][1:])
        if action.startswith("falls asleep"):
            sleep = ts
        if action.startswith("wakes up"):
            start = datetime.strptime(sleep, "%Y-%m-%d %H:%M")
            end = datetime.strptime(ts, "%Y-%m-%d %H:%M")
            while(True):
                if start == end:
                    break
                if start.hour == 0 and start.minute < 60:
                    rec[guard][start.minute] += 1
                start += timedelta(minutes=1)
  
    # Part 1
    best = max(rec, key=lambda k: sum(rec[k]))
    min = rec[best].index(max(rec[best]))

    # Part 2
    best = max(rec, key=lambda k: max(rec[k]))
    min = rec[best].index(max(rec[best])) 

    return best * min



file = [(x[1:17], x[19:]) for x in open("day4.txt").read().splitlines()]
print(solve(file))
