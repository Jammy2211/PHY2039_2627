# PHY2039 Week 8: a skydiver with air drag
#
#     dv/dt = g - (k/m) v^2,    v(0) = 0
#
# odeint already solves the ODE below. Your job is the plots: see YOUR TASKS at the end.

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

g = 9.81    # m/s^2
m = 80      # kg
k = 0.25    # kg/m

def rhs(v, t):
    return g - (k/m) * v**2

t = np.linspace(0, 30, 31)    # 0 to 30 seconds
v = odeint(rhs, 0, t)

print(v[:, 0])

# YOUR TASKS
# 1. Plot v against t, with axis labels and units.
# 2. Work out the terminal velocity v_T from the ODE (the speed where dv/dt = 0),
#    and add it to the plot as a dashed line: plt.axhline(v_T, linestyle='--')
#    Does v level off there?
# 3. Add a second line at 0.95 * v_T. Roughly when does the skydiver reach 95% of v_T?
# 4. Parachute: it opens at v_T, and k becomes 30. Solve again starting from
#    v(0) = v_T over 5 seconds, and plot it on a new figure (plt.figure()).
#    What is the new terminal velocity?
