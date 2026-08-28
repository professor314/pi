"""Era 5 (The Crazy People): Ramanujan and Chudnovsky.

These hypergeometric series produce many correct digits PER TERM. Ramanujan
(~8 digits/term) came from a self-taught clerk who said a goddess gave him
the formulas in dreams. Chudnovsky (~14 digits/term) is the rigorous
descendant, used for world-record computations on a homemade supercomputer.
"""

from __future__ import annotations

from mpmath import mp, mpf, sqrt, factorial

from .base import PiMethod


class Ramanujan(PiMethod):
    """Ramanujan's 1/pi series (1914):

        1/pi = (2*sqrt(2)/9801) * sum_{k=0}^inf
                   (4k)! (1103 + 26390k) / ((k!)^4 * 396^(4k))

    Each term adds roughly 8 correct digits. Ramanujan published it with
    no proof; it was not rigorously proven until 1987 (the Borweins).
    """

    name = "Ramanujan's Series"
    era = 5
    year = "1914"
    inventor = "Srinivasa Ramanujan"
    category = "hypergeometric"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 15
        total = mpf(0)
        for k in range(iterations):
            num = factorial(4 * k) * (1103 + 26390 * k)
            den = (factorial(k) ** 4) * (396 ** (4 * k))
            total += mpf(num) / mpf(den)
        total *= 2 * sqrt(2) / mpf(9801)
        return 1 / total


class Chudnovsky(PiMethod):
    """The Chudnovsky algorithm (1988):

        1/pi = 12 * sum_{k=0}^inf
                   (-1)^k (6k)! (545140134k + 13591409)
                   / ((3k)! (k!)^3 * 640320^(3k + 3/2))

    Each term adds roughly 14 correct digits. This is the algorithm behind
    essentially every pi world record since the late 1980s, including the
    Chudnovsky brothers' runs on 'm zero', the supercomputer they built by
    hand in a Manhattan apartment.
    """

    name = "Chudnovsky Algorithm"
    era = 5
    year = "1988"
    inventor = "David & Gregory Chudnovsky"
    category = "hypergeometric"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 15
        C = 426880 * sqrt(10005)
        total = mpf(0)
        for k in range(iterations):
            num = factorial(6 * k) * (545140134 * k + 13591409)
            den = factorial(3 * k) * (factorial(k) ** 3) * ((-262537412640768000) ** k)
            total += mpf(num) / mpf(den)
        return C / total
