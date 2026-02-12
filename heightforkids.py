heights = np.array([150,155,160,165,170,175,180,185,190,195])

print("Population Mean:", heights.mean())

means = []

for i in range(1000):
    sample = np.random.choice(heights, 4, replace=True)
    means.append(sample.mean())

means = np.array(means)

print("\nSampling Distribution n=4")
print("Mean:", means.mean())
print("Std:", means.std())
means25 = []

for i in range(1000):
    sample = np.random.choice(heights, 25, replace=True)
    means25.append(sample.mean())

means25 = np.array(means25)

print("\nSampling Distribution n=25")
print("Mean:", means25.mean())
print("Std:", means25.std())
