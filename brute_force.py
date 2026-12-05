import itertools
import random
import time
from puzzles import is_solved, broken_rules, make_puzzle

puzzle = [
    [(1, True), (2, False), (3, True)], # Rule A
    [(1, False), (2, True), (3, True)], # Rule B 
    [(1, False), (2, False), (3, False)], # Rule C
]


good = {1: True, 2: True, 3: False}
bad = {1: False, 2: True, 3: False}
sneaky = {1: True, 2: False, 3: False}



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
    
if __name__ == "__main__":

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

    # for n in [10, 14, 18, 22]:
    #     hard = make_puzzle(n, round(4.2 * n))
    #     start = time.time()
    #     answer, tries = brute_force(hard, n)
    #     seconds = time.time() - start
    #     print(n, "switches:", tries, "tries,", round(seconds, 2), "seconds")

    print(broken_rules(puzzle, good)) 
    print(broken_rules(puzzle, bad))
    print(broken_rules(puzzle, sneaky))
