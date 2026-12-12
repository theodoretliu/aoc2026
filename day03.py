grid = None
with open("day03.txt", "r") as f:
    grid = f.readlines()

grid = [[x for x in y.strip()] for y in grid]


count = 0

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "#":
            for k in range(j + 1, len(grid[0])):
                if grid[i][k] == "#":
                    implied_row = i + k - j

                    if (
                        implied_row < len(grid)
                        and grid[implied_row][j] == "#"
                        and grid[implied_row][k] == "#"
                    ):
                        count += 1

print(count)

all_hashes = list(
    (i, j) for i in range(len(grid)) for j in range(len(grid[0])) if grid[i][j] == "#"
)

set_of_them = set(all_hashes)


def bounded(x, y):
    return 0 <= x < len(grid) and 0 <= y < len(grid[0])


for i in range(len(all_hashes)):
    for j in range(len(all_hashes)):
        x1, y1 = all_hashes[i]
        x2, y2 = all_hashes[j]

        if x2 < x1 and y2 > y1:
            slope_y = y2 - y1
            slope_x = x1 - x2

            assert slope_y > 0
            assert slope_x > 0

            x3, y3 = x2 + slope_y, y2 + slope_x
            x4, y4 = x1 + slope_y, y1 + slope_x

            # print(x3, y3, x4, y4)

            if (x3, y3) in set_of_them and (x4, y4) in set_of_them:
                # if bounded(x3, y3) and bounded(x4, y4) and grid[x3][y3] == '#' and grid[x4][y4] == '#':
                count += 1

print(count)
