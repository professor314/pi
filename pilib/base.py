"""Base class for pi-calculation methods.

Every historical method implements the same interface so we can compare
their convergence on equal footing.
"""

from __future__ import annotations

from mpmath import mp, mpf, fabs, floor, log10


# Reference pi at high precision for verifying correctness.
mp.dps = 1050
REFERENCE_PI = mp.pi


def count_correct_digits(estimate, dps: int = 1000) -> int:
    """Count how many leading decimal digits of `estimate` match true pi.

    Compares the decimal expansions and returns the number of matching
    digits (including the leading 3).
    """
    ref = mp.nstr(REFERENCE_PI, dps, strip_zeros=False).replace(".", "")
    est_str = mp.nstr(estimate, dps, strip_zeros=False).replace(".", "")
    matched = 0
    for a, b in zip(ref, est_str):
        if a == b:
            matched += 1
        else:
            break
    return matched


class PiMethod:
    """Base class for a single approach to computing pi."""

    name: str = "Unnamed"
    era: int = 0
    year: str = "?"
    inventor: str = "?"
    category: str = "?"

    def estimate(self, iterations: int, dps: int = 60):
        """Return an mpmath estimate of pi after `iterations` steps.

        Subclasses must set precision via `mp.dps = dps` and return an mpf.
        """
        raise NotImplementedError

    def correct_digits(self, iterations: int, dps: int = 60) -> int:
        """How many leading digits match true pi after N iterations."""
        old_dps = mp.dps
        try:
            mp.dps = dps + 10
            est = self.estimate(iterations, dps)
            return count_correct_digits(est, dps=dps)
        finally:
            mp.dps = old_dps

    def convergence_curve(self, max_iter: int, dps: int = 60, step: int = 1):
        """Return [(iteration, correct_digits), ...] for plotting."""
        curve = []
        i = 1
        while i <= max_iter:
            curve.append((i, self.correct_digits(i, dps)))
            i += step
        return curve
