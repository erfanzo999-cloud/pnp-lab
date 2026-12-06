def neuron(inputs, weights, bias):
    total = bias
    for i in range(len(inputs)):
        total += inputs[i] * weights[i]
    return total

if __name__ == "__main__":
    switch_a = [0, 1]   # breaks 0 rules, fixes 1
    switch_b = [3, 1]   # breaks 3 rules, fixes 1

    weights = [1, 1]
    bias = 0

    print("Switch A score:", neuron(switch_a, weights, bias))
    print("Switch B score:", neuron(switch_b, weights, bias))
