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

# R = np.correlate(St, St, mode = "full")[N - 1:]

R = R / R[0] # normalizat
plt.figure()

plt.plot(R)
plt.savefig("ex1b.pdf")
plt.show()


# subpunctul c

def ar(p, y, m):
    N = len(y)
    y_target = y[N - m : N][::-1]
    Y = []

    for i in range(m):
        Y.append(y[N - p - 1 - i : N - 1 - i][::-1])

    Y = np.array(Y)
    x = np.linalg.lstsq(Y, y_target)[0] # [0] este tuplul ce contine valorile lui x
    y_pred = Y @ x

    return y_pred, y_target, x

y_pred, y_target, _ = ar(8, St, N - 8)

plt.figure()
plt.plot(y_target[::-1])
plt.plot(y_pred[::-1], color = 'red')
plt.savefig("ex1c.pdf")
plt.show()

# subpunctul d

min_err = float('inf')
curr_err = 0
best_m = 0
best_p = 0
best_preds = []

start = N - 100

for p in range(2, 50, 2):
    for m in range(10, 400, 10):

        if m < p or start < m + p:
            continue

        erori = []
        preds = []
        for i in range(start, N):
            fereastra = St[i - m - p : i]
            
            _, _, x = ar(p, fereastra, m)
            
            y_next = St[i - p : i][::-1] @ x
            preds.append(y_next)
            
            erori.append((St[i] - y_next) ** 2)

        curr_err = np.mean(erori)

        if curr_err < min_err:
            min_err = curr_err
            best_p = p
            best_m = m
            best_preds = preds

print("Best p:", best_p)
print("Best m:", best_m)
print("Min MSE:", min_err)


plt.figure(figsize = (10, 4))
plt.plot(t[start:], St[start:], label = 'Seria originala')
plt.plot(t[start:], best_preds, color = 'red', linestyle='--')
plt.title(f'Predictie (MSE = {min_err:.4f})')
plt.xlabel('Timp')
plt.grid(True)
plt.savefig("ex1d.pdf")
plt.show()

        
    