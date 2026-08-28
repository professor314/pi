"""pilib — implementations of historical methods for calculating pi.

Grouped into five eras:
    1. Measuring   (ancient.py: Babylonian/Egyptian)
    2. Geometry    (ancient.py: Archimedes, Zu Chongzhi)
    3. Series      (series.py: Leibniz, Nilakantha, Machin, Euler)
    4. Probability & Iteration (probabilistic.py, iterative.py)
    5. The Crazy People (modern.py: Ramanujan, Chudnovsky)
"""

from .base import PiMethod, count_correct_digits, REFERENCE_PI
from .ancient import BabylonianEgyptian, Archimedes, ZuChongzhi
from .series import Leibniz, Nilakantha, Machin, EulerBasel
from .probabilistic import MonteCarlo
from .iterative import GaussLegendre
from .modern import Ramanujan, Chudnovsky

ALL_METHODS = [
    BabylonianEgyptian,
    Archimedes,
    ZuChongzhi,
    Leibniz,
    Nilakantha,
    Machin,
    EulerBasel,
    MonteCarlo,
    GaussLegendre,
    Ramanujan,
    Chudnovsky,
]

__all__ = [
    "PiMethod", "count_correct_digits", "REFERENCE_PI", "ALL_METHODS",
    "BabylonianEgyptian", "Archimedes", "ZuChongzhi",
    "Leibniz", "Nilakantha", "Machin", "EulerBasel",
    "MonteCarlo", "GaussLegendre", "Ramanujan", "Chudnovsky",
]
