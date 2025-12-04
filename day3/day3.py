def joltage(nums, size):
    start, res, length = (0, "", len(nums))

    for i in reversed(range(size)):
        remaining = nums[start:length-i]
        res += max(remaining)
        start += remaining.index(res[-1]) + 1

    return int(res)

file = open("day3.txt").read().splitlines()
print("Part 1: ", sum([joltage(x, 2) for x in file]))
print("Part 2: ", sum([joltage(x, 12) for x in file]))
