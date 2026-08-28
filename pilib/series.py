"""Era 3 (Infinite Series) methods.

- Leibniz: pi/4 = 1 - 1/3 + 1/5 - ... (beautiful, agonizingly slow)
- Nilakantha: faster-converging alternating series
- Machin: arctangent formula, the workhorse for 250 years
- EulerBasel: pi^2/6 = sum 1/n^2 (pi with no circles, the mystique)
"""

from __future__ import annotations

from mpmath import mp, mpf, sqrt, atan

from .base import PiMethod


class Leibniz(PiMethod):
    """Madhava-Leibniz series: pi/4 = 1 - 1/3 + 1/5 - 1/7 + ...

    Discovered by Madhava of Sangamagrama (~1400) and rediscovered by
    Leibniz (1676). Famous and elegant, but converges painfully slowly:
    roughly 0.6 correct digits per 10x more terms.
    """

    name = "Madhava-Leibniz"
    era = 3
    year = "~1400 / 1676"
    inventor = "Madhava / Leibniz"
    category = "series"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        total = mpf(0)
        for k in range(iterations):
            total += mpf((-1) ** k) / (2 * k + 1)
        return 4 * total


class Nilakantha(PiMethod):
    """Nilakantha series (~1500):
        pi = 3 + 4/(2*3*4) - 4/(4*5*6) + 4/(6*7*8) - ...

    Converges much faster than Leibniz.
    """

    name = "Nilakantha"
    era = 3
    year = "~1500"
    inventor = "Nilakantha Somayaji"
    category = "series"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        total = mpf(3)
        sign = 1
        for k in range(1, iterations + 1):
            n = 2 * k
            total += sign * mpf(4) / (n * (n + 1) * (n + 2))
            sign = -sign
        return total


class Machin(PiMethod):
    """Machin's formula (1706):
        pi/4 = 4 * arctan(1/5) - arctan(1/239)

    Each arctan is computed by its Taylor series to `iterations` terms.
    The workhorse for hand-computed pi records for 250 years.
    """

    name = "Machin's Formula"
    era = 3
    year = "1706"
    inventor = "John Machin"
    category = "series"

    @staticmethod
    def _arctan_inv(x_inv: int, terms: int):
        """Compute arctan(1/x_inv) via Taylor series to `terms` terms."""
        total = mpf(0)
        x2 = mpf(1) / (x_inv * x_inv)
        power = mpf(1) / x_inv
        for k in range(terms):
            total += mpf((-1) ** k) * power / (2 * k + 1)
            power *= x2
        return total

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        return 4 * (4 * self._arctan_inv(5, iterations) - self._arctan_inv(239, iterations))


class EulerBasel(PiMethod):
    """Euler's solution to the Basel problem (1734):
        pi^2/6 = 1 + 1/4 + 1/9 + 1/16 + ... = sum 1/n^2

    So pi = sqrt(6 * sum). Pi appears from summing reciprocal squares,
    a problem with no circles anywhere in sight. This is the mystique.
    Converges slowly (like 1/n), included for the wonder, not the speed.
    """

    name = "Euler (Basel Problem)"
    era = 3
    year = "1734"
    inventor = "Leonhard Euler"
    category = "series"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        total = mpf(0)
        for n in range(1, iterations + 1):
            total += mpf(1) / (n * n)
        return sqrt(6 * total)
