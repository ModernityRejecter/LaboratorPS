import numpy as np
import matplotlib.pyplot as plt

N = 1000
f = lambda A, f, t, fi: A * np.sin(2 * np.pi * f * t + fi)
t = np.linspace(start = 0, stop = 1, num = N)

trend = lambda x:  3 * (x ** 2) - 7 * x + 12
variatii = np.random.normal(size = N)
sezon = f(3, 69, t, 0) + f(5, 42, t, 5.3)

x = trend(t) + variatii + sezon
