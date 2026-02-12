import numpy as np

# population of coin toss (1=head, 0=tail)
coins = np.array([1,0,1,1,0,1,0,1,0,1])

# Population stats
print("Population Mean:", coins.mean())
print("Population Std:", coins.std())
sample_props = []

for i in range(1000):
    sample = np.random.choice(coins, 5, replace=True)
    sample_props.append(sample.mean())

sample_props = np.array(sample_props)

print("\nSampling Distribution (n=5)")
print("Mean:", sample_props.mean())
print("Std:", sample_props.std())
print("Var:", sample_props.var())
