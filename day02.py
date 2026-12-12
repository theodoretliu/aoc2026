program = None
with open("day02.txt", "r") as f:
    program = f.readline()

tape = list("roygbv")
index = 0


distance = 0

for c in program:
    new = tape.index(c)
    possible_distance = ((new - index) + len(tape)) % len(tape)
    distance += possible_distance if possible_distance > 0 else len(tape)
    index = new


print(distance)

from collections import Counter

c = Counter(program)

final_distance = len(tape) * c["r"]

for x in tape[1:]:
    final_distance += len(tape) * (c[x] - 1) + 5


print(final_distance)
