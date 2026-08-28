"""Era 4 (Probability) method: Monte Carlo / Buffon's needle.

Pi from pure randomness. Drop darts in a unit square, count how many land
inside the quarter circle. The ratio approaches pi/4. This is the "pi from
chance" idea, spiritually the same as Buffon's needle (1777).
"""

from __future__ import annotations

import random

from mpmath import mp, mpf

from .base import PiMethod


class MonteCarlo(PiMethod):
    """Monte Carlo estimation of pi.

    Throw `iterations` random points into the unit square [0,1]x[0,1].
    The fraction landing inside the quarter unit circle approaches pi/4.
    Being random, it converges slowly and noisily (error ~ 1/sqrt(N)),
    which is the point: it is a completely different KIND of method.
    """

    name = "Monte Carlo"
    era = 4
    year = "1777 (Buffon) / 1940s (Monte Carlo)"
    inventor = "Buffon / Ulam-era physicists"
    category = "probabilistic"

    def estimate(self, iterations: int, dps: int = 60, seed: int = 42):
        mp.dps = dps + 10
        rng = random.Random(seed)
        inside = 0
        for _ in range(iterations):
            x = rng.random()
            y = rng.random()
            if x * x + y * y <= 1.0:
                inside += 1
        if iterations == 0:
            return mpf(0)
        return mpf(4) * inside / iterations
