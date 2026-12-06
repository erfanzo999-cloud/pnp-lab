import json
import random
from puzzles import make_solvable_puzzle

random.seed(2026)

test_set = {}
for n in [20, 50, 100]:
    puzzles = []
    for i in range(20):
        puzzles.append(make_solvable_puzzle(n, round(4.2 * n)))
    test_set[n] = puzzles

with open("test_set.json", "w") as f:
    json.dump(test_set, f)

print("Saved", len(test_set), "sizes to test_set.json")