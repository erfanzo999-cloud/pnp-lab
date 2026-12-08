import json
import random
from puzzles import broken_rules, make_puzzle_with_secret
from flip_solver import breaks_and_fixes

random.seed(7)  # a different seed from the test set's 2026

examples = []

for puzzle_number in range(30):
    puzzle, secret = make_puzzle_with_secret(50, 210)
    values = {}
    for i in range(1, 51):
        values[i] = random.choice([True, False])

    for flip in range(2000):
        broken = broken_rules(puzzle, values)
        if len(broken) == 0:
            break
        rule = random.choice(broken)

        best_switch = None
        best_score = None
        for switch, wnated in rule:
            inputs = breaks_and_fixes(puzzle, values, switch)
            if values[switch] != secret[switch]:
                label = 1
            else:
                label = 0
            examples.append((inputs, label))

            score = inputs[1] - inputs[0]
            if best_score == None or score > best_score:
                best_switch = switch
                best_score = score

        if random.random() < 0.5:
            switch, wanted = random.choice(rule)
        else:
            switch = best_switch
        values[switch] = not values[switch]

with open("examples.json", "w") as f:
    json.dump(examples, f)

good = 0
for inputs, label in examples:
    good += label
print("Collected", len(examples), "examples")
print("Good flips (label 1):", good)
print("First three:", examples[:3])