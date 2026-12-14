import glob
import time
from puzzles import read_cnf
from flip_solver import flip_solver, smart_solver, walksat_solver
from neuron_solver import neuron_solver, load_weights
weights, bias = load_weights()

files = sorted(glob.glob("satlib/*.cnf"))[:100]

random_flips = 0
random_secs = 0
random_solved = 0
smart_flips = 0
smart_secs = 0
smart_solved = 0
walk_flips = 0
walk_secs = 0
walk_solved = 0
neuron_flips = 0
neuron_secs = 0
neuron_solved = 0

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
    start = time.time()
    answer, flips = walksat_solver(puzzle, 50, 100000)
    walk_secs += time.time() - start
    walk_flips += flips
    if answer != None:
        walk_solved += 1
    start = time.time()
    answer, flips = neuron_solver(puzzle, 50, 100000, weights, bias)
    neuron_secs += time.time() - start
    neuron_flips += flips
    if answer != None:
        neuron_solved += 1
runs = len(files)
print("SATLIB uf50-218,", runs, "puzzles")
print(" random:", round(random_flips / runs), "flips,", round(random_secs / runs, 3), "sec, solved", random_solved)
print(" smart: ", round(smart_flips / runs), "flips,", round(smart_secs / runs, 3), "sec, solved", smart_solved)
print(" walksat:", round(walk_flips / runs), "flips,", round(walk_secs / runs, 3), "sec, solved", walk_solved)
print(" neuron: ", round(neuron_flips / runs), "flips,", round(neuron_secs / runs, 3), "sec, solved", neuron_solved)                                                          