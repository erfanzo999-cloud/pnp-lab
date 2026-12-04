import itertools
import random
import time

puzzle = [
    [(1, True), (2, False), (3, True)], # Rule A
    [(1, False), (2, True), (3, True)], # Rule B 
    [(1, False), (2, False), (3, False)], # Rule C
]


good = {1: True, 2: True, 3: False}
bad = {1: False, 2: True, 3: False}
sneaky = {1: True, 2: False, 3: False}

def is_solved(puzzle, values):
    for rule in puzzle:
        happy = False
        for switch, wanted in rule:
            if values[switch] == wanted:
                happy = True
        if happy == False:
            return False  
    return True   

def brute_force(puzzle, num_vars):
    tries = 0
    for combo in itertools.product([True, False], repeat=num_vars):
        tries = tries + 1
        values = {}
        for i in range(num_vars):
            values[i + 1] = combo[i]
        if is_solved(puzzle, values):
            return values, tries
    return None, tries        
    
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

print(is_solved(puzzle, good)) # should print True
print(is_solved(puzzle, bad)) # should print False
print(is_solved(puzzle, sneaky)) # should print

answer, tries = brute_force(puzzle, 3)
print("Answer:", answer)
print("Tries:", tries)

big = make_puzzle(5, 4)
print(big)
answer, tries = brute_force(big, 5)
print("Answer:", answer)
print("Tries:", tries)

for n in [10, 14, 18, 22]:
    hard = make_puzzle(n, round(4.2 * n))
    start = time.time()
    answer, tries = brute_force(hard, n)
    seconds = time.time() - start
    print(n, "switches:", tries, "tries,", round(seconds, 2), "seconds")