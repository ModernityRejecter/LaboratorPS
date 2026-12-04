import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

t = np.linspace(start = -3, stop = 3, num = 100000)

x = lambda t: np.sinc(1 * t) ** 2

frecvente = np.array([1, 1.5, 2, 4])

Ts = 1 / frecvente

fig, axs = plt.subplots(2, 2, figsize = (10, 10))
axs = axs.flat

for i, ax in enumerate(axs):
    # primul subpunct
    ax.plot(t, x(t), color = 'black', linewidth = 1)
    ax.set_title(f"Fs = {frecvente[i]} hz")
    # al doilea subpunct
    N = int(np.floor(3 / Ts[i]))
    Tn = np.arange(-N, N + 1) * Ts[i]
    ax.stem(Tn, x(Tn))
    
    # al treilea subpunct
    x_rec = np.zeros(len(t))
    for k in range(len(t)):
        x_rec[k] = np.sum(x(Tn) * np.sinc((t[k] - Tn) / Ts[i]))
    ax.plot(t, x_rec, color = 'lime', linestyle = '--')
    
    # al 4-lea subpunct:
    # cand B depaseste jumatate din frecventa de esantionare a una din functiilor x[n]
    # reconstructia acesteia nu se mai suprapune functiei x(t)
    # testat cu B = 2 si B = 2.1 (diferenta e minora dar se observa reconstructia gresita a functiei)
plt.savefig("ex1.pdf")
plt.show()

