with open("day01.txt", "r") as f:
    x = f.readlines()

nums = [int(y) for y in x]

from collections import Counter


c = Counter(nums)

so = list(sorted(c.items(), key=lambda x: x[1], reverse=True))

ans1 = so[0][0] * so[1][0] * so[2][0]
ans2 = so[-1][0] * so[-2][0] * so[-3][0]

print(ans1)
print(ans2)
