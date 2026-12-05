import random
from puzzles import broken_rules, make_puzzle, make_solvable_puzzle 


def count_after_flip(puzzle, values, switch):
    values[switch] = not values[switch] # try the flip
    count = len(broken_rules(puzzle, values)) # count the broken rules
    values[switch] = not values[switch] # flip it back
    return count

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
    hard = make_solvable_puzzle(50, 210)
    a1, f1 = flip_solver(hard, 50, 100000)
    a2, f2 = smart_solver(hard, 50, 100000)
    print("Random flips:", f1, "solved:", a1 != None)
    print("Smart flips: ", f2, "solved:", a2 != None)