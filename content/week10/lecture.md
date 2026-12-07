![PHY2039](/static/images/phy2039-logo.png){style="width: 600px;"}

<h1 style="text-align: center;">Lecture 10 - Revision </h1>

---

## Exam information

* In-person invigilated exam in a campus computer cluster.
* Can consult hand-written or printed notes, [the lecture materials via chirun](https://lti.chirun.org.uk/media/chirun-packages/output/daf84705-b35e-4219-95a0-733823b1b1f6/), load and refer to previous code saved in your University OneDrive.
* Can access [Python Documentation](https://docs.python.org/3/library/index.html), [NumPy Documentation](https://numpy.org/doc/), [Matplotlib Documentation](https://matplotlib.org/stable/index.html) and [SciPy Documentation](https://docs.scipy.org/doc/scipy/) online.

Full information available on the "Preparing for the PHY2039 exam" page on Canvas.

---

## Advice: before the exam

Make sure you know the following **before** the exam:

* The location of the cluster you have been scheduled in. The exam will be split over a number of clusters, and you are unlikely to be scheduled in the Herschel cluster.
* How to log in to the cluster PCs and access Spyder. In particular, make sure you know your IT account password.
* Have transferred any files you may wish to consult during the exam to your University OneDrive.

---

Think carefully about how and where you will practise for the exams:

* Can you run Python and Spyder on your own computer? If not make sure you budget time to practise in the campus computer clusters.
* Recommend you do this anyway to get used to the environment you will be using in the exam.
* You can always run Python via the chirun notes (I will show example in a moment).

---

## Advice: during the exam

The exam is made up of 4 questions, each worth ~25 marks and of roughly equal length.

* The mock exams 1 and 2 are 5 questions (each worth ~ 20) marks, Mock Exam 3 is 4 questions (each worth ~25 marks).

You have two hours (plus any additional time as per an SSP) to complete the exam.

This suggests approximately 30 minutes per question, including checking your work.

---

## Advice: during the exam

Other suggestions:

* Have a pen and paper with you.

* Remember that you can complete the questions in any order, and move between questions e.g. complete Q1)a), then Q2)b)... Just make sure you have submitted all answers before changing questions

* Don't consider the exam complete until you have checked your work.

---

## How Numbas marks numerical answers

Each number box has a small range of accepted values around the correct answer.

* **Inside the range:** full marks. **Outside it:** zero marks. There is no partial credit for being nearly right, and no marks for method in number boxes.
* **The number of decimal places you type is not marked itself.** Extra decimal places, or leaving off trailing zeros (`2.75` instead of `2.750`), still get full marks.
* **The range is narrow**, roughly one unit in the last decimal place asked for. Rounding wrongly, rounding intermediate values, or giving *fewer* decimal places than asked can push you outside it.

**Safest approach:** copy and paste the full value Python prints, or round it correctly to the decimal places asked. Never retype long numbers by hand.

---

## Every part can be answered on its own

* No part of the exam needs the answer to an earlier part.
* Where parts share a set-up (e.g. write a function, then use the same formula to get a number), the question gives you everything you need to do the later part directly.
* Parts can share a *method*, so a bug in your code may affect both. But you are never locked out of a later part.

**So:** if you get stuck on a part, move on and come back to it. Don't let one part cost you the rest of the question.

---

## Questions Testing Python Knowledge

* Hard to have a prepared answer to look up.

* Relying on lecture notes will likely lead to a lot of time spent searching, make exam rushed.

* Basically the Python / Numpy foundations: defining variables, slicing arrays, loops, conditionals, defining functions, basic plotting.

* Mock Exam 1, Question 1, c on the "neighbouring" function is a good example of a question you should be able to answer through Python knowledge alone.

---

## Questions With Look Up Answer

* Lots of methods you can often look up the answer via the lecture notes, or even better via a prepared code snippet.

* Examples include, root finding, curve fitting, numerical integration, solving ODEs.

* Mock Exam 1, Question 3, a on the Trapezium Rule is a good example.

---

## Preparing snippet files

A *snippet file* is a short, saved piece of code for one method (e.g. curve fitting), which you open in the exam, adapt and run.

* A good snippet file saves you a lot of time. A bad one can cost you time, because you have to work out what your old code did.
* Save them to your University OneDrive so you can open them in the exam.

Next: a bad and a good snippet file for the same curve fitting task.

---

## A bad snippet file: `test2_final.py`

```python
from scipy.optimize import *
import numpy as np
x=np.array([0,1,2,3,4,5])
y=np.array([2.1,2.9,5.2,8.8,15.1,24.6])
def f(x,a,b):
    return a*np.exp(b*x)
p,c=curve_fit(f,x,y)
print(p)
```

---

## What is wrong with it?

* **The file name** doesn't say what it does, so you'll struggle to find it in the exam.
* **No comments:** what is being fitted? What are `p` and `c`?
* **Data is hard-coded** from one old question and mixed in with the method, so it's unclear what to change.
* **No starting guess `p0`:** non-linear fits (exponentials, sines) can fail or give nonsense without one.
* **No uncertainties**, even though the exam may ask for them.
* **No plot**, so there's no way to check the fit is sensible.
* `from scipy.optimize import *` hides where `curve_fit` comes from.

---

## A good snippet file: `curve_fit_template.py` (1/2)

```python
# Fit any model to data using scipy's curve_fit.
# To use: 1) edit DATA  2) edit MODEL  3) set starting guess p0  4) run.
import numpy as np
import matplotlib.pyplot as plt
import scipy.optimize as opt

# ---- 1) DATA: replace with the question's data (or use np.loadtxt) ----
x = np.array([0, 1, 2, 3, 4, 5])
y = np.array([2.1, 2.9, 5.2, 8.8, 15.1, 24.6])
u = None    # uncertainties in y, if given; otherwise leave as None

# ---- 2) MODEL: x first, then the parameters to fit ----
def model(x, a, b):
    return a * np.exp(b * x)    # y = a e^(bx)

# ---- 3) STARTING GUESS for the parameters (a, b) ----
p0 = [1, 0.5]
```

---

## A good snippet file: `curve_fit_template.py` (2/2)

```python
# ---- 4) FIT: popt = best-fit parameters, perr = their uncertainties ----
popt, pcov = opt.curve_fit(model, x, y, p0=p0, sigma=u)
perr = np.sqrt(np.diag(pcov))
print('Best-fit parameters:', popt)
print('Uncertainties:      ', perr)

# ---- 5) CHECK: always plot the fit over the data ----
x_smooth = np.linspace(x.min(), x.max(), 200)
plt.plot(x, y, 'o', label='data')
plt.plot(x_smooth, model(x_smooth, *popt), label='fit')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.show()
```

---

## What makes it good?

* **A clear file name and instructions** at the top, so you know what it does and how to use it.
* **Numbered sections** separate what you change (data, model, guess) from what you don't (fit, plot).
* **It is general:** to fit a sine or a straight line instead, change `model` and `p0` only.
* **It gives the extras exams ask for:** uncertainties, and `sigma=u` ready for error bars.
* **It checks itself:** the plot shows straight away if the fit has failed.
* **You've already tested it**, so you know it runs before the exam.
