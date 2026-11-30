![PHY2039](/static/images/phy2039-logo.png){style="width: 600px;"}

<h1 style="text-align: center;">Lecture 8 - Differential equations I</h1>

----

## Assessment 2

* Due on ***Wednesday 2nd December*** at 16:00.
* See Preparing for Assessment 2 page in module Canvas.
* Email me to ask questions or book office hours.

----

## Differential equations

A *differential equation* links a function to its own derivatives, e.g. Newton's second law

$$ F(t) = m\, s''(t) $$

A *solution* is a function that makes the equation true. E.g. $y(x) = e^{2x}$ is a solution to $y'(x) = 2 y(x)$.

Almost all of physics is written as differential equations: mechanics, electromagnetism, fluids, quantum mechanics, ...

----

## Maths vs computer, again

Last week: differentiation and integration. This week: **differential equations**, the same two routes.

| | We give it | We get back |
|:---|:---|:---|
| Maths | the equation, e.g. $\;y'(x) = 2y,\; y(0)=1$ | a formula, $y(x)=e^{2x}$, exact at every $x$ |
| Computer | a function for $y'$, and $y(0)$ | numbers: $y$ at a finite set of $x$ values |

* The maths only works for nice equations: most differential equations have **no formula** for the solution.
* The computer does not care: we only need to **evaluate** the right-hand side, so the same few lines of Python solve any of them.
* Today: one equation we **can** do by hand, solved both ways, so we can check the computer.

----

## Radioactive decay

A sample starts with $5$ thousand radioactive nuclei. The number left, $N(t)$, obeys

$$ \frac{dN}{dt} = -\lambda N, \qquad N(0) = 5, \qquad \lambda = 0.5 \text{ per hour} $$

**Think first, no Python yet:**

* How fast is $N$ falling at $t = 0$?
* Later on, is $N$ falling faster or slower? Why?
* Does $N$ ever reach $0$?
* Can you write down $N(t)$?

----

## Radioactive decay: the maths

The general solution of $\;dN/dt = -\lambda N\;$ is

$$ N(t) = N_0\, e^{-\lambda t} $$

* **Where does $N_0$ come from?** Put $t = 0$: $\;N(0) = N_0\, e^{0} = N_0$. So $N_0$ is just the starting value, $N(0) = 5$.
* **Where does the $/2$ come from?** The decay constant: $\;\lambda = 0.5$, so $\;e^{-\lambda t} = e^{-0.5\,t} = e^{-t/2}$.

$$ N(t) = 5\, e^{-t/2} $$

* At $t=0$: $\;dN/dt = -\lambda N(0) = -0.5 \times 5 = -2.5$ thousand per hour.
* Fewer nuclei left means fewer decays, so the decay **slows down**. $N$ gets closer and closer to $0$ but never reaches it.

----

## Your turn: solve it with `odeint`

Open the Python file on Canvas: it plots the maths solution. Add the `odeint` solution to the same plot.

```python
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
```

* Use the **SciPy documentation** for `scipy.integrate.odeint`, **not** the lecture notes or handout: search "scipy odeint".
* From the docs: what are the first three arguments? What must the function you pass in take, and return? What does `odeint` give back?

----

## Solving it with `odeint`: solution

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

lam = 0.5                    # decay constant, per hour
N0 = 5                       # thousands of nuclei at t = 0

t = np.linspace(0, 5, 11)    # the times we want N at

# The maths solution
N_maths = N0 * np.exp(-lam * t)
plt.plot(t, N_maths, label='maths')

# The odeint solution
def rhs(N, t):               # the right-hand side, dN/dt
    return -lam * N

N = odeint(rhs, N0, t)       # arguments: function, initial value, times
plt.plot(t, N, 'o', label='odeint')

plt.xlabel('t (hours)')
plt.ylabel('N(t) (thousands)')
plt.legend()
plt.show()
```

----

## `odeint` vs the maths

![odeint gives N at eleven values of t, all on the exact curve](/static/images/wk8/decay_odeint_vs_maths.png){width=75%}

* Every `odeint` point sits on the maths curve: `print(N[:, 0] - N_maths)` shows they agree to about 7 decimal places.
* But we never told `odeint` the answer $5e^{-t/2}$, only the ODE and $N(0)$. So how does it do it?

----

## How does `odeint` work? A first look

We know where we start, $N(0) = 5$, and the ODE tells us the **gradient** there: $N'(0) = -0.5 \times 5 = -2.5$.

![Start at N(0) = 5 with gradient -2.5 (y here is N)](/static/images/week6/explanation3.png){width=70%}

----

## Take one step

Follow the gradient for a **finite step** $h$, the same idea as Week 7:

$$ N(h) \approx N(0) + h\, N'(0) = 5 + 1 \times (-2.5) = 2.5 \qquad (h = 1) $$

![One step of size h = 1 along the gradient lands at 2.5](/static/images/week6/explanation6.png){width=70%}

----

## Your turn: one step in Python

Start from this code and add lines underneath it:

```runnable lang="python"
def rhs(N, t):
    return -0.5 * N

N0 = 5      # N at the start
t0 = 0      # the start time
h = 1       # the step size
```

1. Work out the gradient at the start: `gradient = rhs(N0, t0)`. You should get **$-2.5$**.
2. Take one step: `N1 = N0 + h * gradient`.
3. Print `N1`. You should get **$2.5$**, the point at $t = 1$ on the previous slide.

**Then keep going:** take more steps the same way, each one starting from where the last one landed:

| Step | lands at $t$ | gradient used | $N$ (one step at a time) | maths, $5e^{-t/2}$ |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 1 | $-2.5$ | $2.5$ | $3.03$ |
| 2 | 2 | $-1.25$ | $1.25$ | $1.84$ |
| 3 | 3 | $-0.625$ | $0.625$ | $1.12$ |

----

## One step, then more: solution

```runnable lang="python"
def rhs(N, t):
    return -0.5 * N

N0 = 5
t0 = 0
h = 1

gradient = rhs(N0, t0)        # step 1
N1 = N0 + h * gradient
print(N1)                     # 2.5

gradient = rhs(N1, t0 + h)    # step 2
N2 = N1 + h * gradient
print(N2)                     # 1.25

gradient = rhs(N2, t0 + 2*h)  # step 3
N3 = N2 + h * gradient
print(N3)                     # 0.625
```

Each step lands **below** the maths curve, and the gap grows: big steps, big errors.

----

## Keep stepping

Repeat: work out the new gradient at the new point, and take another step.

![Each step follows the gradient at the current point](/static/images/week6/euler.gif){style="margin: 0; width: 80%;"}

----

## Smaller steps, better answer

![As h shrinks the steps follow the exact curve more closely](/static/images/week6/euler_animation.gif){style="margin: 0; width: 80%;"}

* This is the **Euler method**. `odeint` uses a cleverer version of the same idea, and chooses its own step sizes.
* How these methods work in more detail, and why the step size matters, is in **Handout 9**, which you will work through in the **Week 9 workshop** (Euler and Runge–Kutta).

----

## Final challenge: a skydiver

A skydiver of mass $m = 80$ kg jumps from rest. Gravity pulls down, air drag pushes up:

$$ \frac{dv}{dt} = g - \frac{k}{m} v^2, \qquad v(0) = 0, \qquad g = 9.81, \quad k = 0.25 $$

**Think first, no Python yet:**

* What is $dv/dt$ at $t = 0$? What happens to $dv/dt$ as $v$ grows?
* At some speed $dv/dt = 0$ and the skydiver stops speeding up. Find this **terminal velocity** $v_T$ from the ODE.

----

## The skydiver in Python

Open the skydiver Python file on Canvas: `odeint` already solves the ODE. **Your job is the plots.**

```runnable lang="python"
import numpy as np
from scipy.integrate import odeint

g = 9.81    # m/s^2
m = 80      # kg
k = 0.25    # kg/m

def rhs(v, t):
    return g - (k/m) * v**2

t = np.linspace(0, 30, 31)    # 0 to 30 seconds
v = odeint(rhs, 0, t)

print(v[:, 0])
```

1. Plot `v` against `t`, with axis labels and units.
2. Add your terminal velocity $v_T$ as a dashed line: `plt.axhline(v_T, linestyle='--')`. Does `v` level off there?
3. Add a second line at $0.95\,v_T$. Roughly when does the skydiver reach 95% of $v_T$?
4. **Parachute:** it opens at $v_T$, and $k$ becomes $30$. Solve again from `v(0)` $= v_T$ over 5 seconds, and plot it on a new figure (`plt.figure()`). What is the new terminal velocity?

----

## The skydiver: solution

![Free fall levels off at 56 m/s; with the parachute open the speed drops to 5.1 m/s within about a second](/static/images/wk8/skydiver_solution.png){width=95%}

* $v_T = \sqrt{mg/k} \approx 56$ m/s (about 200 km/h), and 95% of it after about $10.5$ s.
* Parachute: $v_T \approx 5.1$ m/s. Just after opening, $dv/dt \approx -1170$ m/s$^2$, about $120g$! Real parachutes open gradually, so $k$ grows over a few seconds.

----

## Also this week, in Handout 8

* **Direction fields** with `plt.quiver`: see how solutions behave without solving.
* **Systems of ODEs**, e.g. the SI model of an epidemic: several functions, several equations.
* **Higher-order ODEs**: turn them into systems of first-order ODEs so `odeint` can solve them.

----

![The Herschel Cluster](/static/images/intro/cluster.jpg){width="60%"}

The material sketched in this lecture is covered in greater detail in Handout 8.
