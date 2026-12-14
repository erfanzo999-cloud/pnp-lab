import random
from puzzles import broken_rules, make_puzzle, make_solvable_puzzle 


def count_after_flip(puzzle, values, switch):
    values[switch] = not values[switch] # try the flip
    count = len(broken_rules(puzzle, values)) # count the broken rules
    values[switch] = not values[switch] # flip it back
    return count

def breaks_and_fixes(puzzle, values, switch):
    before = broken_rules(puzzle, values)
    values[switch] = not values[switch]   # try the flip
    after = broken_rules(puzzle, values)  
    values[switch] = not values[switch]   # undo it

    fixes = 0
    for rule in before:
        if rule not in after:    # broken before, fine after
            fixes += 1

    breaks = 0
    for rule in after:
        if rule not in before:
            breaks += 1
    return [breaks, fixes]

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

def smart_solver(puzzle, num_vars, max_flips):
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
             best_count = None
             for candidate, wanted in rule:
                  count = count_after_flip(puzzle, values, candidate)
                  if best_count == None or count < best_count:
                       best_switch = candidate
                       best_count = count
             switch = best_switch
    
        values[switch] = not values[switch]
    
    return None, max_flips

def walksat_solver(puzzle, num_vars, max_flips, noise=0.5):
    values = {}
    for i in range(1, num_vars + 1):
        values[i] = random.choice([True, False])

    for flip in range(max_flips):
        broken = broken_rules(puzzle, values)
        if len(broken) == 0:
            return values, flip
        rule = random.choice(broken)

        breaks = {}
        for candidate, wanted in rule:
            breaks[candidate] = breaks_and_fixes(puzzle, values, candidate)[0]

        free = [c for c in breaks if breaks[c] == 0]
        if free:
            switch = random.choice(free)
        elif random.random() < noise:
            switch, wanted = random.choice(rule)
        else:
            switch = min(breaks, key=breaks.get)

        values[switch] = not values[switch]

    return None, max_flips

# hard = make_puzzle(50, 210)
# answer, flips = flip_solver(hard, 50, 100000)
# print("solved:", answer != None)
# print("Flips:", flips)

# test = make_puzzle(10,42)
# vals = {}
# for i in range(1,11):
#     vals[i] = True

# print("Broken now:", len(broken_rules(test, vals)))
# for s in range(1, 11):
#         print("If I flip", s, "->", count_after_flip(test, vals, s), "broken")
# print("Broken after peeking:", len(broken_rules(test, vals)))    

if __name__ == "__main__":
   test = make_solvable_puzzle(20, 84)
   vals = {}
   for i in range(1, 21):
       vals[i] = True
   now = len(broken_rules(test, vals))
   for s in range(1, 6):
       breaks, fixes = breaks_and_fixes(test, vals, s)
       print("switch", s, "breaks", breaks, "fixes", fixes,
             "check:", now - fixes + breaks, "=", count_after_flip(test, vals, s))
       