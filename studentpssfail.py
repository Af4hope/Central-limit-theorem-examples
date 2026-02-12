students = np.array([1,1,0,1,0,1,1,0,1,0])

print("Population Mean:", students.mean())
sample_means = []

for i in range(1000):
    sample = np.random.choice(students, 3, replace=True)
    sample_means.append(sample.mean())

sample_means = np.array(sample_means)

print("\nSampling Distribution n=3")
print("Mean:", sample_means.mean())
print("Std:", sample_means.std())
sample_means15 = []

for i in range(1000):
    sample = np.random.choice(students, 15, replace=True)
    sample_means15.append(sample.mean())

sample_means15 = np.array(sample_means15)

print("\nSampling Distribution n=15")
print("Mean:", sample_means15.mean())
print("Std:", sample_means15.std())
