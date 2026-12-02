import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

t = np.linspace(start = -3, stop = 3, num = 100000)

x = lambda t: np.sinc(1 * t) ** 2

x_rec = lambda t, xn, n, Ts: np.sum(np.resize(xn, (len(xn), 1)) * np.sinc((t - np.arange(0, n - 1) * Ts) / Ts))

frecvente = np.array([1, 1.5, 2, 4])

Ts = 1 / frecvente

fig, axs = plt.subplots(2, 2, figsize = (10, 10))
axs = axs.flat

for i, ax in enumerate(axs):
    ax.plot(t, x(t), color = 'black', linewidth = 1)

    N = int(np.floor(3 / Ts[i]))
    T = np.arange(-N, N + 1) * Ts[i]

    ax.stem(T, x(T))
    ax.plot(t, x_rec(t, x(T), len(x(T)), Ts[i]))

plt.show()

