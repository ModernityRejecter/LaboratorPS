import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

x = np.random.uniform(size = 100)

def conv(x, h):
    N = len(x)
    M = len(h)
    
    y = np.zeros(N + M - 1)
    
    for n in range(len(y)):
        for k in range(M):
            if n - k >= 0 and n - k < N:
                y[n] += h[k] * x[n - k]
    
    return y

# x <- x * x
fig, axs = plt.subplots(4, figsize = (10, 10))

for ax in axs:
    ax.plot(x)
    x = conv(x, x)
    
plt.savefig("ex2a.pdf")
plt.show()

# bloc <- bloc * bloc

N = M = 100
bloc = np.concatenate((np.ones(N // 3), np.zeros((N // 3) * 2)))

fig2, axs2 = plt.subplots(4, figsize = (10, 10))

for ax in axs2:

    ax.plot(bloc)
    bloc = conv(bloc, bloc)

plt.savefig("ex2b.pdf")
plt.show()