import random 


def is_solved(puzzle, values):
    for rule in puzzle:
        happy = False
        for switch, wanted in rule:
            if values[switch] == wanted:
                happy = True
        if happy == False:
            return False  
    return True   


def broken_rules(puzzle, values):
    broken = []
    for rule in puzzle:
        happy = False
        for switch, wanted in rule:
            if values[switch] == wanted:
                happy = True
        if happy == False:
            broken.append(rule) 
    return broken


def make_rule(num_vars):
    switches = random.sample(range(1, num_vars + 1), 3)
    rule = []
    for switch in switches:
        wanted = random.choice([True, False]) 
        rule.append((switch, wanted))
    return rule    


def make_puzzle(num_vars, num_rules):
    puzzle = []
    for count in range(num_rules):
        rule = make_rule(num_vars)
        puzzle.append(rule)
    return puzzle

def make_solvable_puzzle(num_vars, num_rules):
    secret = {}
    for i in range(1, num_vars + 1):
        secret[i] = random.choice([True, False])

    puzzle = []
    while len(puzzle) < num_rules:
        rule = make_rule(num_vars)
        if is_solved([rule], secret):
            puzzle.append(rule)
    return puzzle 