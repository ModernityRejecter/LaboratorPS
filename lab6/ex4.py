import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

n = 20
f0 = 330
t = np.linspace(start = 0, stop = 1, num = n)
x = np.exp(np.sin(t))

d = 7
y = np.concatenate((x[d:], x[:d]))

recv_x1 = np.fft.ifft(np.conj(np.fft.fft(x)) * np.fft.fft(y))
corr1 = np.real(recv_x1)
rec_d1 = (n - np.argmax(corr1)) % n

recv_x2 = np.fft.ifft(np.fft.fft(y) / np.fft.fft(x))
corr2 = np.real(recv_x2)
rec_d2 = (n - np.argmax(corr2)) % n

fig, axs = plt.subplots(2, 1, figsize = (10, 10))

axs[0].stem(corr1)
axs[1].stem(corr2)
plt.savefig("ex4.pdf")
plt.show()

print("d original:", d)
print("d recuperat (inmultire):", rec_d1)
print("d recuperat (impartire):", rec_d2)

print("\nVector corelatie:", np.round(corr1, 2))
print("Vector impartire:", np.round(corr2, 2))