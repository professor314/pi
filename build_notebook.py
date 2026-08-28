"""Build the history_of_pi.ipynb notebook programmatically, then it will be
executed with nbconvert to render outputs."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

md("""# It's Time for Pi (the code)

The blog post told the story. This is where the code lives.

Every method humanity has used to calculate pi, in chronological order, actually running. You can see how many digits each one earns you per term. Spoiler: the old ways are slow (like, "compute 100,000 terms to get 5 digits" slow) and the new ways are absurd (like, "10 terms for over 100 digits" absurd).

If you want the story, the people, the Chudnovsky brothers building a supercomputer in their apartment, go read the [blog post](https://imadestuff.com/posts/its-time-for-pi/). If you want to see how the sausage gets made, keep scrolling.

We use `mpmath` for arbitrary-precision arithmetic, because at some point `float` gives up and you need real digits.""")

code("""import sys
from mpmath import mp, mpf, sqrt, factorial, atan

# Set a high working precision. Everything downstream respects this.
mp.dps = 120
TRUE_PI = mp.pi
print("True pi to 60 digits:")
print(mp.nstr(TRUE_PI, 60))""")

code("""def correct_digits(estimate, dps=110):
    \"\"\"How many leading decimal digits of `estimate` match true pi.\"\"\"
    ref = mp.nstr(TRUE_PI, dps, strip_zeros=False).replace('.', '')
    est = mp.nstr(estimate, dps, strip_zeros=False).replace('.', '')
    matched = 0
    for a, b in zip(ref, est):
        if a == b:
            matched += 1
        else:
            break
    return matched""")

# Era 1
md("""## Era 1: Measuring (before ~250 BC)

The oldest era. There is no algorithm here, just people wrapping string around circles and writing down what they got. The Babylonians used 25/8 (3.125). The Egyptians, in the Rhind papyrus (around 1650 BC), used (16/9)^2, which works out to about 3.1605.

Not bad for people who had no concept of a decimal point.""")

code("""egyptian = mpf(256) / mpf(81)  # (16/9)^2 from the Rhind papyrus
print("Egyptian (Rhind papyrus):", mp.nstr(egyptian, 10))
print("Correct digits:", correct_digits(egyptian))""")

# Era 2
md("""## Era 2: Geometry (Archimedes to the Renaissance)

Archimedes had the first real idea (around 250 BC): you can't measure a circle directly, but you can trap it. Draw a polygon inside the circle and one outside it. The circle's perimeter is somewhere between the two. Then double the number of sides. And double again. The polygons squeeze pi from both directions.

Here we track the inscribed polygon, starting from a hexagon and doubling sides each step.""")

code("""def archimedes(iterations):
    s = mpf(1)   # side length of inscribed hexagon in a unit circle
    n = 6
    for _ in range(iterations):
        s = sqrt(2 - 2 * sqrt(1 - (s * s) / 4))
        n *= 2
    return n * s / 2

for it in [1, 5, 10, 20, 25]:
    est = archimedes(it)
    print(f"{it:3d} doublings ({6 * 2**it:>12,} sides): {correct_digits(est):3d} digits")""")

md("""Zu Chongzhi, a Chinese astronomer around 480 AD, pushed this exact method to a 12,288-sided polygon by hand and got 355/113. That approximation was so good it held the world record for about 900 years.""")

code("""zu = mpf(355) / mpf(113)
print("Zu Chongzhi 355/113:", mp.nstr(zu, 10))
print("Correct digits:", correct_digits(zu))""")

# Era 3
md("""## Era 3: Infinite Series (the calculus explosion)

Then calculus showed up and changed everything. Pi stopped being something you measured and became something you summed. An infinite sum. You could compute it forever, one term at a time.

The most famous is the Madhava-Leibniz series:

$$\\frac{\\pi}{4} = 1 - \\frac{1}{3} + \\frac{1}{5} - \\frac{1}{7} + \\cdots$$

It is gorgeous. It is also painfully, hilariously slow.""")

code("""def leibniz(terms):
    total = mpf(0)
    for k in range(terms):
        total += mpf((-1)**k) / (2*k + 1)
    return 4 * total

for t in [10, 100, 1000, 10000, 100000]:
    print(f"{t:>7,} terms: {correct_digits(leibniz(t)):2d} digits")""")

md("""One hundred thousand terms for five digits. That is the definition of diminishing returns.

Nilakantha (around 1500) found a faster alternating series. And then Machin (1706) found the formula that actually got used for real record attempts for the next 250 years:

$$\\frac{\\pi}{4} = 4\\arctan\\frac{1}{5} - \\arctan\\frac{1}{239}$$""")

code("""def arctan_inv(x_inv, terms):
    total = mpf(0)
    x2 = mpf(1) / (x_inv * x_inv)
    power = mpf(1) / x_inv
    for k in range(terms):
        total += mpf((-1)**k) * power / (2*k + 1)
        power *= x2
    return total

def machin(terms):
    return 4 * (4 * arctan_inv(5, terms) - arctan_inv(239, terms))

for t in [5, 10, 25, 50]:
    print(f"{t:3d} terms: {correct_digits(machin(t)):3d} digits")""")

md("""Machin gets you 72 digits in 50 terms. That is the difference between a formula that converges and one that just politely trends in the right direction.

And then there's Euler. In 1734 he solved the Basel problem:

$$\\frac{\\pi^2}{6} = 1 + \\frac{1}{4} + \\frac{1}{9} + \\frac{1}{16} + \\cdots$$

Look at that. Add up the reciprocals of the square numbers and pi falls out. There are no circles here. None. Just the counting numbers, squared, flipped over, and summed. This is the thing about pi that keeps people up at night (I would know). It shows up in places that have nothing to do with circles.""")

code("""def euler_basel(terms):
    total = mpf(0)
    for n in range(1, terms + 1):
        total += mpf(1) / (n * n)
    return sqrt(6 * total)

for t in [100, 1000, 10000, 100000]:
    print(f"{t:>7,} terms: {correct_digits(euler_basel(t)):2d} digits")""")

# Era 4
md("""## Era 4: Probability and Iteration (the strange and the fast)

Two completely different ideas landed in this era.

The first is unhinged: you can find pi by throwing things. Drop random darts into a square with a quarter circle in it. Count how many land inside the curve. The ratio approaches pi/4. Pi, from pure randomness. This is the Monte Carlo method (spiritually the same as Buffon's needle from 1777).""")

code("""import random

def monte_carlo(n, seed=42):
    rng = random.Random(seed)
    inside = sum(1 for _ in range(n) if (lambda x, y: x*x + y*y <= 1)(rng.random(), rng.random()))
    return mpf(4) * inside / n

for n in [1000, 100000, 1000000]:
    print(f"{n:>9,} darts: {mp.nstr(monte_carlo(n), 8)}  ({correct_digits(monte_carlo(n))} digits)")""")

md("""Random methods converge like `1/sqrt(N)`, which means to get one more digit you need a hundred times more darts. It will never win a race. But it is beautiful that it works at all.

The second idea is the opposite of random: the Gauss-Legendre algorithm (1976). It uses the arithmetic-geometric mean, and each iteration roughly DOUBLES the number of correct digits. Eight steps gets you a hundred digits.""")

code("""def gauss_legendre(iterations):
    a = mpf(1); b = mpf(1)/sqrt(2); t = mpf(1)/4; p = mpf(1)
    for _ in range(iterations):
        a_old = a
        a = (a + b) / 2
        b = sqrt(a_old * b)
        t = t - p * (a_old - a)**2
        p = 2 * p
    return (a + b)**2 / (4 * t)

for it in range(1, 9):
    print(f"{it} iterations: {correct_digits(gauss_legendre(it)):3d} digits")""")

# Era 5
md("""## Era 5: The Crazy People

Okay. You read this far. Now you get the real crazy pi people.

### Ramanujan

Srinivasa Ramanujan was a self-taught clerk in Madras with almost no formal mathematical training. He filled notebooks with thousands of formulas. Many had no proof. He said the goddess Namagiri wrote them on his tongue while he slept.

In 1914 he published this:

$$\\frac{1}{\\pi} = \\frac{2\\sqrt{2}}{9801} \\sum_{k=0}^{\\infty} \\frac{(4k)!\\,(1103 + 26390k)}{(k!)^4\\, 396^{4k}}$$

Nobody could prove it worked for another 73 years. But it does. Each term gives you about eight correct digits.

Is he crazy? Is he right? Does it matter? A formula that works is a formula that works, whether it came from rigor or from a dream.""")

code("""def ramanujan(terms):
    total = mpf(0)
    for k in range(terms):
        num = factorial(4*k) * (1103 + 26390*k)
        den = (factorial(k)**4) * (396**(4*k))
        total += mpf(num) / mpf(den)
    total *= 2 * sqrt(2) / mpf(9801)
    return 1 / total

for t in range(1, 8):
    print(f"{t} terms: {correct_digits(ramanujan(t)):3d} digits")""")

md("""### The Chudnovsky brothers

Ramanujan's dream had heirs. David and Gregory Chudnovsky, two brothers in New York City, took his style of formula and made it converge even faster:

$$\\frac{1}{\\pi} = 12 \\sum_{k=0}^{\\infty} \\frac{(-1)^k (6k)!\\,(545140134k + 13591409)}{(3k)!\\,(k!)^3\\, 640320^{3k + 3/2}}$$

About fourteen correct digits per term. This is the algorithm behind essentially every pi world record since the late 1980s.

They ran it on a supercomputer they built themselves, from mail-order parts, in a cramped Manhattan apartment. They called it "m zero." Their landlord was not thrilled. In the early 1990s it computed over two billion digits of pi.

Let's watch it work.""")

code("""def chudnovsky(terms):
    C = 426880 * sqrt(10005)
    total = mpf(0)
    for k in range(terms):
        num = factorial(6*k) * (545140134*k + 13591409)
        den = factorial(3*k) * (factorial(k)**3) * ((-262537412640768000)**k)
        total += mpf(num) / mpf(den)
    return C / total

for t in range(1, 9):
    print(f"{t} terms: {correct_digits(chudnovsky(t)):3d} digits")""")

md("""Look at the difference. Leibniz needed a hundred thousand terms to get five digits. Chudnovsky gets over a hundred digits in eight terms. That is roughly four thousand years of mathematical progress on one screen.

Let's actually compute a few hundred digits and look at them.""")

code("""mp.dps = 520
pi_500 = chudnovsky(40)
digits = mp.nstr(pi_500, 505).replace('3.', '3.')
print("Pi to 500 digits (via Chudnovsky):")
print(digits[:502])
mp.dps = 120""")

# The comparison plot
md("""## The whole story on one chart

Here is every method that converges, plotted together. Correct digits versus how many terms you compute. The slow series crawl along the bottom. The Chudnovsky and Gauss-Legendre lines shoot straight up.""")

code("""import matplotlib.pyplot as plt

specs = [
    (leibniz,        range(1, 201, 10), "Leibniz",        "tab:red"),
    (lambda n: archimedes(n), range(1, 26),      "Archimedes",     "tab:brown"),
    (machin,         range(1, 51, 2),   "Machin",         "tab:green"),
    (gauss_legendre, range(1, 9),       "Gauss-Legendre", "tab:blue"),
    (ramanujan,      range(1, 13),      "Ramanujan",      "tab:purple"),
    (chudnovsky,     range(1, 13),      "Chudnovsky",     "black"),
]

plt.figure(figsize=(11, 7))
for fn, iters, label, color in specs:
    xs = list(iters)
    ys = [correct_digits(fn(n)) for n in xs]
    plt.plot(xs, ys, marker="o", markersize=3, label=label, color=color)
plt.xlabel("Iterations (terms)")
plt.ylabel("Correct digits of pi")
plt.title("How fast each method finds pi")
plt.legend(loc="upper left", fontsize=9)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()""")

md("""## Go further

Past a billion digits, none of this is useful anymore. Forty digits of pi is enough to compute the circumference of the observable universe to within the width of a hydrogen atom. A billion digits is not about accuracy. It is about the climb.

That is the whole point.

- Blog post (the story): [imadestuff.com/posts/its-time-for-pi](https://imadestuff.com/posts/its-time-for-pi/)
- Source code: [github.com/professor314/pi](https://github.com/professor314/pi)
- The companion piece on creativity in math: [imadestuff.com/posts/creativity-in-mathematics](https://imadestuff.com/posts/creativity-in-mathematics/)""")

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12"},
}

with open(r"c:\Users\profe\OneDrive\Desktop\Sean Obsidian\Projects\pi\notebook\history_of_pi.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Notebook built.")
