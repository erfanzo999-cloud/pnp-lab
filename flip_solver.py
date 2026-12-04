import random
from puzzles import broken_rules, make_puzzle


def flip_solver(puzzle, num_vars, max_flips):
    values = {}
    for i in range(1, num_vars + 1):
        values[i] = random.choice([True, False])

    for flip in range(max_flips):
        broken = broken_rules(puzzle, values)
        if len(broken) == 0:
            return values, flip
        rule = random.choice(broken)
        switch, wanted = random.choice(rule)
        values[switch] = not values[switch]
    return None, max_flips


hard = make_puzzle(50, 210)
answer, flips = flip_solver(hard, 50, 100000)
print("solved:", answer != None)
print("Flips:", flips)


        