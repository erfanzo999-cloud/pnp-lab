import json
import random
from neuron import neuron

random.seed(1)

with open("examples.json") as f:
    examples = json.load(f)

weights = [0, 0]
bias = 0
learning_rate = 0.0001

for round_number in range(200):
    random.shuffle(examples)
    total_loss = 0
    for inputs, target in examples:
        guess = neuron(inputs, weights, bias)
        error = guess - target
        total_loss += error * error
        for i in range(len(weights)):
           weights[i] -= learning_rate * error * inputs[i] 
        bias -= learning_rate * error
        
    if round_number % 20 == 0 or round_number == 199:
        print("round", round_number, "loss", round(total_loss / len(examples), 4),
              "weights", round(weights[0], 3), round(weights[1], 3), "bias", round(bias, 3))

with open("weights.json", "w") as f:
    json.dump({"weights": weights, "bias": bias}, f)
print("Saved weights.json")