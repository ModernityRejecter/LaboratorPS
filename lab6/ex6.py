import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

# subpunctul a
start = 69
stop = start + 24 * 3 # 3 zile
x = np.genfromtxt("Train.csv", delimiter=',', skip_header = 1, usecols = 2)[start : stop]

fig, axs = plt.subplots(4, figsize = (12, 8))

# subpunctul b
for i, w in enumerate([5, 9, 13, 17]):
    y = np.convolve(x, np.ones(w), 'valid') / w
    axs[i].plot(y)

plt.show()

# subpunctul c
