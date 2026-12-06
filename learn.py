from neuron import neuron

examples = [
    ([0, 1], 1),     # breaks 0, fixes 1: right score is 1
    ([3, 1], -2),    # breaks 3, fixes 1: right score is -2
    ([1, 2], 1),
    ([2, 0], -2),
    ([0, 3], 3),
    ([4, 2], -2),
]

weights = [0, 0]
bias = 0
learning_rate = 0.02

for round_number in range(200):
    total_loss = 0
    for inputs, target in examples:
        guess = neuron(inputs, weights, bias)
        error = guess - target
        total_loss += error * error
        for i in range(len(weights)):
            weights[i] -= learning_rate * error * inputs[i]
        bias -= learning_rate * error

    if round_number % 20 == 0:
        print("round", round_number, "loss", round(total_loss, 3),
              "weights", round(weights[0], 2), round(weights[1], 2))