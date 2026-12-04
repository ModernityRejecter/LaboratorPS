import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

Nw = 200
f = 100
A = 1
t = np.linspace(0, 0.1, num = Nw)

def hanning(N):
    w = np.zeros(N)

    for n in range(N):
        w[n] = 0.5 * (1 - np.cos((2 * np.pi * n) / N))

    return w

def rectangular(N):
    w = np.ones(N)
    return w 

x = lambda A, t, phi, f0: A * np.sin(2 * np.pi * f0 * t + phi)

han = hanning(Nw)
rect = rectangular(Nw)

xn = x(A, t, 0, f)
han_x = han * xn
rect_x = rect * xn

fig, axs = plt.subplots(3, figsize = (10, 10))

# for ax in axs:

axs[0].plot(t, xn)
axs[0].set_title("Sinusoida Simpla")
axs[1].plot(t, han_x)
axs[1].set_title("Sinusoida x Hanning")
axs[2].plot(t, rect_x)
axs[2].set_title("Sinusoida x Rectangular")

plt.savefig("ex5.pdf")
plt.show()
