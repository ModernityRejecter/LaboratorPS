import numpy as np
import matplotlib.pyplot as plt

# subpunct a

N = 1000
f = lambda A, f, t, fi: A * np.sin(2 * np.pi * f * t + fi)
t = np.linspace(start = 0, stop = 1, num = N)

trend = lambda x:  3 * (x ** 2) - 7 * x + 12
variatii = np.random.normal(size = N)
sezon = f(3, 69, t, 0) + f(5, 42, t, 5.3)
St = trend(t) + variatii + sezon

fig, axs = plt.subplots(4, figsize = (10, 10))

axs[0].plot(t, trend(t))
axs[0].set_title('Trend')

axs[1].plot(t, sezon)
axs[1].set_title('Sezon')

axs[2].plot(t, variatii)
axs[2].set_title('Variatii')

axs[3].plot(t, St)
axs[3].set_title('S(t)')

plt.savefig("ex1a.pdf")
plt.show()

# subpunctul b

R = np.zeros(N)
for k in range(N):

    R[k] = np.sum(St[:N - k] * St[k:])

# sau cu functia np.correlate

# R = np.correlate(St, St, mode = "full")

R = R / R[0] # normalizat
plt.figure()

plt.plot(R)
plt.savefig("ex1b.pdf")
plt.show()