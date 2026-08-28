"""Era 4 (Iteration) method: Gauss-Legendre (AGM).

The arithmetic-geometric mean algorithm. Each iteration roughly DOUBLES
the number of correct digits, so a handful of steps gives you hundreds of
digits. This is the first "modern fast" method and was used for early
computer-era records.
"""

from __future__ import annotations

from mpmath import mp, mpf, sqrt

from .base import PiMethod


class GaussLegendre(PiMethod):
    """Gauss-Legendre algorithm.

    Initialize:
        a0 = 1, b0 = 1/sqrt(2), t0 = 1/4, p0 = 1
    Iterate:
        a = (a+b)/2
        b = sqrt(a*b)
        t = t - p*(a_old - a)^2
        p = 2p
    Then pi ~ (a+b)^2 / (4t). Quadratic convergence (digits double each step).
    """

    name = "Gauss-Legendre (AGM)"
    era = 4
    year = "1976"
    inventor = "Gauss / Brent / Salamin"
    category = "iterative"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        a = mpf(1)
        b = mpf(1) / sqrt(2)
        t = mpf(1) / 4
        p = mpf(1)
        for _ in range(iterations):
            a_old = a
            a = (a + b) / 2
            b = sqrt(a_old * b)
            t = t - p * (a_old - a) ** 2
            p = 2 * p
        return (a + b) ** 2 / (4 * t)
