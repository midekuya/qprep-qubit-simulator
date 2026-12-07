def prob_distribution(state):
    probs = []
    for i in state:
        probs.append(i ** 2)
    return probs


print(prob_distribution([0.6, 0.8]))

plus_state = [1 / (2 ** 0.5), 1 / (2 ** 0.5)]
probs = prob_distribution(plus_state)

t = 0
for i in range(len(probs)):
    t += probs[i]

if round(t, 5) == 1:
    print("Normalize")
