import numpy as np
import matplotlib.pyplot as plt
import scipy as scp
import scipy.signal as sig

# subpunctul a
start = 6969
stop = start + 24 * 3 # 3 zile
x = np.genfromtxt("Train.csv", delimiter=',', skip_header = 1, usecols = 2)[start : stop]

plt.figure(figsize = (12, 8))

# subpunctul b
plt.plot(x)
for i, w in enumerate([5, 9, 13, 17]):
    y = np.convolve(x, np.ones(w), 'valid') / w
    plt.plot(y)

plt.savefig("ex6b.pdf")
plt.show()

# subpunctul c

# se esantioneaza o data la o ora deci Fs = 1 / 3600 hz
# Frecventa nyquist va fi pe jumatate deci Fn = 1 / 3600 * 1 / 2 = 1 / 7200
# Pentru un filtru trece jos ar fi ideal sa alegem o frecventa care sa nu
# afecteze componentele utile determinate de ciclul zilelor si orele de varf care se repeta, astfel putem alege
# o perioada de 6 ore adica fc = 1 / 3600 * 1 / 6 = 1 / 21600
# normalizand avem Wn = fc / Fn = (1 / 21600) / (1 / 7200) = 7200 / 21600 = 1 / 3 care
# apartine intervalului [0, 1]

# subpunctul d
N = 5
Wn = 1 / 3
rp = 5
b1, a1 = scp.signal.butter(N, Wn, btype = 'low')
b2, a2 = scp.signal.cheby1(N, rp, Wn, btype = 'low')
print("Butterworth b:", b1)
print("Butterworth a:", a1)
print("Chebyshev b:  ", b2)
print("Chebyshev a:  ", a2)

# subpunctul e

x_butter = sig.filtfilt(b1, a1, x)
x_cheby = sig.filtfilt(b2, a2, x)

plt.figure(figsize = (12, 5))
plt.plot(x, label = 'Semnal brut', alpha = 0.6)
plt.plot(x_butter, label='Butterworth', linewidth = 2)
plt.plot(x_cheby, label='Chebyshev', linewidth = 2)

plt.title('Date filtrate')
plt.xlabel('ore')
plt.ylabel('Nr vehicule')
plt.legend()
plt.grid(True, alpha = 0.4)

plt.savefig("ex6e.pdf")
plt.show()

# alegem filtrul butterworth deoarece pastreaza mai bine amplitudinea reala
# a semnalului fata de chebyshev care atenueaza varfurile

# subpunctul f

fig, axs = plt.subplots(3, 1, figsize = (12, 12))

axs[0].plot(x)
for ordin in [2, 5, 9]:
    b, a = sig.butter(ordin, Wn, btype = 'low')
    axs[0].plot(sig.filtfilt(b, a, x), label = f'Butterworth ordin = {ordin}', linewidth = 2)
axs[0].set_title('Efectul ordinului asupra filtrului Butterworth')
axs[0].legend()
axs[0].grid(True, alpha = 0.4)

axs[1].plot(x)
for ordin in [2, 5, 9]:
    b, a = sig.cheby1(ordin, 5, Wn, btype = 'low')
    axs[1].plot(sig.filtfilt(b, a, x), label = f'Chebyshev ordin = {ordin}, rp = 5 dB', linewidth = 2)
axs[1].set_title('Efectul ordinului asupra filtrului Chebyshev')
axs[1].legend()
axs[1].grid(True, alpha = 0.4)

axs[2].plot(x)
for rp in [0.5, 5, 15]:
    b, a = sig.cheby1(5, rp, Wn, btype = 'low')
    axs[2].plot(sig.filtfilt(b, a, x), label = f'Chebyshev ordin = 5, rp = {rp} dB', linewidth = 2)
axs[2].set_title('Efectul parametrului rp asupra filtrului Chebyshev')
axs[2].legend()
axs[2].grid(True, alpha = 0.4)

plt.tight_layout()
plt.savefig("ex6f.pdf")
plt.show()

# Un ordin mai mic lasa sa treaca mai mult zgomot, iar un ordin mai mare taie mai abrupt
# dar la ordine foarte mari pot aparea oscilatii la capete.
# La Chebyshev, un rp mare atenueaza puternic amplitudinea si introduce ondulatii;
# un rp mic il face sa se comporte aproape ca Butterworth.
# Parametri optimi: filtru Butterworth de ordin 4-5 cu Wn = 1/3 elimina zgomotul orar
# fara sa distorsioneze amplitudinea traficului.