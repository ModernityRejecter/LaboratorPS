import numpy as np
import matplotlib.pyplot as plt
import scipy as scp

def conv(x, h):
    N = len(x)
    M = len(h)
    
    y = np.zeros(N + M - 1)
    
    for n in range(len(y)):
        for k in range(M):
            if n - k >= 0 and n - k < N:
                y[n] += h[k] * x[n - k]
    
    return y

N = 10
p = np.random.randint(size = N + 1, low = -1000, high = 1000)
q = np.random.randint(size = N + 1, low = -1000, high = 1000)

r_conv = conv(p, q)
p_fft = np.fft.fft(p, len(p) + len(q) - 1)
q_fft = np.fft.fft(q, len(p) + len(q) - 1)

r_fft = np.round(np.real(np.fft.ifft(p_fft * q_fft)))

print("Conv:  ", r_conv)
print("fft:   ", r_fft)
print("Equal: ", np.array_equal(r_conv, r_fft))
