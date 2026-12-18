from ex1 import N, t, x
import numpy as np
import matplotlib.pyplot as plt

def med_exp(alpha):
    s = np.zeros(N)
    s[0] = x[0]
    err = 0
    for i in range(1, N):
        err += (x[i] - s[i - 1]) ** 2
        s[i] = alpha * x[i] + (1 - alpha) * s[i - 1]
    return s, err / (N - 1)


def med_exp_dubla(alpha, beta):
    s = np.zeros(N)
    b = np.zeros(N)
    s[0] = x[0]
    err = 0
    for i in range(1, N):
        err += (x[i] - (s[i - 1] + b[i - 1])) ** 2
        s[i] = alpha * x[i] + (1 - alpha) * (s[i - 1] + b[i - 1])
        b[i] = beta * (s[i] - s[i - 1]) + (1 - beta) * b[i - 1]
    return s, err / (N - 1)

L = 333 # 69 Hz si 42 Hz se repeta impreuna la 1/3 s = 333 esantioane

def med_exp_tripla(alpha, beta, gamma):
    s = np.zeros(N)
    b = np.zeros(N)
    c = np.zeros(N)
    s[:L] = np.mean(x[:L])
    c[:L] = x[:L] - s[:L]
    err = 0

    for i in range(L, N):
        err += (x[i] - (s[i - 1] + b[i - 1] + c[i - L])) ** 2
        s[i] = alpha * (x[i] - c[i - L]) + (1 - alpha) * (s[i - 1] + b[i - 1])
        b[i] = beta * (s[i] - s[i - 1]) + (1 - beta) * b[i - 1]
        c[i] = gamma * (x[i] - s[i]) + (1 - gamma) * c[i - L]
    return s + c, err / (N - L)


valori = np.arange(0.05, 1, 0.05)

# mediere simpla
alpha = 0.3
s_fix, err = med_exp(alpha)
print(f"simpla, alpha = {alpha}: eroare = {err:.3f}")

best_err = np.inf
for a in valori:
    s, err = med_exp(a)
    if err < best_err:
        best_err, best_alpha, s_simpla = err, a, s
print(f"simpla, alpha optim = {best_alpha:.2f}: eroare = {best_err:.3f}")

# mediere dubla
best_err = np.inf
for a in valori:
    for b in valori:
        s, err = med_exp_dubla(a, b)
        if err < best_err:
            best_err, best_param, s_dubla = err, (a, b), s
print(f"dubla, (alpha, beta) = {np.round(best_param, 2)}: eroare = {best_err:.3f}")

# mediere tripla
best_err = np.inf
for a in valori:
    for b in valori:
        for g in valori:
            s, err = med_exp_tripla(a, b, g)
            if err < best_err:
                best_err, best_param, s_tripla = err, (a, b, g), s
print(f"tripla, (alpha, beta, gamma) = {np.round(best_param, 2)}: eroare = {best_err:.3f}")

fig, axs = plt.subplots(3, 1, figsize = (10, 9))

axs[0].plot(t, x, label = "x")
axs[0].plot(t, s_fix, label = f"simpla, alpha = {alpha}")
axs[0].plot(t, s_simpla, label = f"simpla, alpha optim = {best_alpha:.2f}")
axs[1].plot(t, x, label = "x")
axs[1].plot(t, s_dubla, label = "dubla")
axs[2].plot(t, x, label = "x")
axs[2].plot(t, s_tripla, label = "tripla")

for ax in axs:
    ax.legend()
plt.tight_layout()
plt.savefig("ex2.pdf")
plt.show()
