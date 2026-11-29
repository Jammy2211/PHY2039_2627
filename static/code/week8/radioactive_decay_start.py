# PHY2039 Week 8: radioactive decay, dN/dt = -lambda * N, N(0) = 5
#
# This file plots the maths solution N(t) = 5 exp(-t/2).
# Your task: use the SciPy documentation for scipy.integrate.odeint
# (not the lecture notes or handout) to solve the same ODE numerically,
# and plot the odeint solution on the same axes.

import numpy as np
import matplotlib.pyplot as plt

lam = 0.5                    # decay constant, per hour
N0 = 5                       # thousands of nuclei at t = 0

t = np.linspace(0, 5, 11)    # the times we want N at

# The maths solution
N_maths = N0 * np.exp(-lam * t)
plt.plot(t, N_maths, label='maths')

# YOUR TASK: solve dN/dt = -lam * N with scipy.integrate.odeint,
# and plot it on the same axes with plt.plot(t, ..., 'o', label='odeint')

plt.xlabel('t (hours)')
plt.ylabel('N(t) (thousands)')
plt.legend()
plt.show()
