from ex1 import N, t, x
import numpy as np
import matplotlib.pyplot as plt

q = 15

medii = np.zeros(N)
eps = np.zeros(N)

for i in range(N):
    start = max(0, i - q)
    if i == 0:
        medii[i] = x[0]
    else:
        medii[i] = np.mean(x[start:i])
    eps[i] = x[i] - medii[i]

m = N - q
X_mat = np.zeros((m, q))
Y = np.zeros(m)

for i in range(m):

    idx = i + q
    Y[i] = x[idx] - medii[idx]
    X_mat[i] = eps[idx - q:idx][::-1]

theta, _, _, _ = np.linalg.lstsq(X_mat, Y, rcond = None)

x_ma = np.zeros(N)
x_ma[:q] = x[:q]

for i in range(q, N):
    termeni_eps = eps[i - q:i][::-1]
    x_ma[i] = medii[i] + np.dot(theta, termeni_eps)

plt.figure(figsize = (10, 4))
plt.plot(t, x, label = "x")
plt.plot(t, x_ma, label = f"MA (q = {q})")
plt.legend()
plt.savefig("ex3.pdf")
plt.show()