# It's Time for Pi

Every method humanity has used to calculate pi, in code, in chronological order, with convergence tracking. From wrapping string around a circle to the Chudnovsky algorithm that runs on supercomputers.

This is the companion code to the blog post [It's Time for Pi](https://imadestuff.com/posts/its-time-for-pi/).

[![Launch in Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/professor314/pi/main?labpath=notebook%2Fhistory_of_pi.ipynb)

## The five eras

1. **Measuring** (before ~250 BC): Babylonian/Egyptian approximations. No algorithm, just a good guess.
2. **Geometry** (Archimedes to the Renaissance): trap pi between polygons. Archimedes, Zu Chongzhi.
3. **Infinite series** (calculus): pi becomes a sum. Leibniz, Nilakantha, Machin, Euler.
4. **Probability and iteration**: pi from randomness (Monte Carlo) or digit-doubling (Gauss-Legendre).
5. **The crazy people**: Ramanujan and the Chudnovsky brothers. A dozen-plus correct digits per term.

Ten methods, five eras.

## Install

```bash
pip install -e .
```

Everything uses `mpmath` for arbitrary-precision arithmetic, because `float` gives up long before pi does.

## Use

```python
from pilib import Chudnovsky, Leibniz

# How many correct digits does Chudnovsky earn in 10 terms?
print(Chudnovsky().correct_digits(10, dps=160))   # 130+

# Watch Leibniz crawl
print(Leibniz().correct_digits(100_000, dps=20))  # 5

# Compute pi to 500 digits
from mpmath import mp
print(mp.nstr(Chudnovsky().estimate(40, dps=520), 505))
```

Every method implements the same interface:

- `estimate(iterations, dps)` returns an `mpmath` value of pi
- `correct_digits(iterations, dps)` returns how many leading digits match true pi
- `convergence_curve(max_iter, dps, step)` returns `[(iteration, correct_digits), ...]` for plotting

## The notebook

`notebook/history_of_pi.ipynb` runs every method live, prints the digits it earns, and plots them all on one convergence chart. Rendered outputs are committed so it displays on GitHub, and it's launchable on Binder (badge above).

## Tests

```bash
pip install -e ".[dev]"
pytest tests/ -q
```

Unit tests check the known digit count per method. A Hypothesis property test verifies deterministic methods converge monotonically (more terms never loses digits).

## License

MIT.
