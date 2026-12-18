from ex1 import t, x
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

best_aic = np.inf
best_order = (0, 0, 0)
best_model = None

for p in range(1, 21, 4): #pas mai mare
    for q in range(1, 21, 4):
        try:
            fit = ARIMA(x, order = (p, 0, q)).fit()
            if np.mean((x - fit.fittedvalues) ** 2) > np.var(x): # model stricat, mai prost decat media
                continue
            if fit.aic < best_aic:
                best_aic = fit.aic
                best_order = (p, 0, q)
                best_model = fit
        except:
            continue

print(f"p, d, q: {best_order}, AIC: {best_aic:.2f}")

plt.plot(t, x, label = "x", alpha = 0.5)
plt.plot(t, best_model.fittedvalues, label = f"ARMA ({best_order[0]}, {best_order[2]})")
plt.legend()
plt.savefig("ex4.pdf")
plt.show()