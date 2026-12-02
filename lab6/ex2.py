import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

N = 100
x = np.random.uniform(size = N)
bloc = np.concatenate(np.ones(N // 3), np.zeros((N // 3) * 2))
for i in range(3):
    x = np.sum(np.resize(x, (1, len(x))) * x, axis = 0)

fig, axs = plt.subplots(4, figsize = (10, 10))

for ax in axs:
    ax.set_ylim(0, 1)
    ax.plot(x)
    x = np.sum(np.resize(x, (1, len(x))) * x, axis = 0)

plt.show()


for ax in axs:
    ax.set_ylim(0, 1)
    ax.plot(bloc)
    bloc = np.sum(np.resize(bloc, (1, len(bloc))) * bloc, axis = 0)

plt.show()