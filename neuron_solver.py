import json
import random 
from puzzles import broken_rules, is_solved, make_solvable_puzzle
from flip_solver import breaks_and_fixes
from neuron import neuron


def load_weights():
    with open("weights.json") as f:
        saved = json.load(f)
    return saved["weights"], saved["bias"]


def neuron_solver(puzzle, num_vars, max_flips, weights, bias):
    values = {}
    for i in range(1, num_vars + 1):
        values[i] = random.choice([True, False])

    for flip in range(max_flips):
        broken = broken_rules(puzzle, values)
        if len(broken) == 0:
            return values, flip
        rule = random.choice(broken)

        if random.random() < 0.5:
            switch, wanted = random.choice(rule)
        else:
            best_switch = None
            best_score = None
            for candidate, wanted in rule:
                inputs = breaks_and_fixes(puzzle, values, candidate)
                score = neuron(inputs, weights, bias)
                if best_score == None or score > best_score:
                    best_switch = candidate
                    best_score = score
            switch = best_switch

        values[switch] = not values[switch]

    return None, max_flips


if __name__ == "__main__":
    weights, bias = load_weights()
    puzzle = make_solvable_puzzle(50, 210)
    answer, flips = neuron_solver(puzzle, 50, 100000, weights, bias)
    print("Flips:", flips)
    print("Really solved:", is_solved(puzzle, answer))