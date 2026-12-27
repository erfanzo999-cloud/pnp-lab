import glob 
from puzzles import read_cnf
from flip_solver import smart_solver
from neuron_solver import neuron_solver, load_weights

weights, bias = load_weights()

puzzles = []
for path in sorted(glob.glob("satlib/*.cnf"))[:100]:
    puzzles.append(read_cnf(path))

for run in range(5):
    smart_flips = 0
    smart_solved = 0
    neuron_flips = 0
    neuron_solved = 0

    for puzzle in puzzles:
        answer, flips = smart_solver(puzzle, 50, 100000)
        smart_flips += flips
        if answer != None:
            smart_solved += 1

        answer, flips = neuron_solver(puzzle, 50, 100000, weights, bias)
        neuron_flips += flips
        if answer != None:
            neuron_solved += 1

    print("run", run + 1,
          "| my solver:", round(smart_flips / len(puzzles)), "flips, solved", smart_solved,
          "| neuron:", round(neuron_flips / len(puzzles)), "flips, solved", neuron_solved)