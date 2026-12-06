import glob
import time
from puzzles import read_cnf
from flip_solver import flip_solver, smart_solver

files = sorted(glob.glob("satlib/*.cnf"))[:100]

random_flips = 0
random_secs = 0
random_solved = 0
smart_flips = 0
smart_secs = 0
smart_solved = 0

for path in files:
    puzzle = read_cnf(path)

    start = time.time()
    answer, flips = flip_solver(puzzle, 50, 100000)
    random_secs += time.time() - start
    random_flips += flips
    if answer != None:
        random_solved += 1

    start = time.time()
    answer, flips = smart_solver(puzzle, 50, 100000)
    smart_secs += time.time() - start
    smart_flips += flips
    if answer != None:
        smart_solved += 1

runs = len(files)
print("SATLIB uf50-218,", runs, "puzzles")
print(" random:", round(random_flips / runs), "flips,", round(random_secs / runs, 3), "sec, solved", random_solved)
print(" smart: ", round(smart_flips / runs), "flips,", round(smart_secs / runs, 3), "sec, solved", smart_solved)