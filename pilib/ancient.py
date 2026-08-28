"""Era 1 (Measuring) and Era 2 (Geometry) methods.

- BabylonianEgyptian: ancient fixed approximations (no real algorithm)
- Archimedes: polygon squeeze, the first true algorithm
- ZuChongzhi: same polygon idea pushed to 355/113 by hand
"""

from __future__ import annotations

from mpmath import mp, mpf, sqrt

from .base import PiMethod


class BabylonianEgyptian(PiMethod):
    """Ancient approximations. The Babylonians used 25/8 = 3.125; the
    Rhind papyrus (Egypt) implies (16/9)^2 = 256/81 ~ 3.1605. There is no
    iteration here, just a value baked into practice. We return the better
    of the two (Egyptian) since it is closer, and treat 'iterations' as
    a no-op for interface consistency.
    """

    name = "Babylonian / Egyptian"
    era = 1
    year = "~1900-1650 BC"
    inventor = "Babylonian scribes / Ahmes (Rhind papyrus)"
    category = "measurement"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        # Egyptian Rhind papyrus value: (16/9)^2
        return mpf(256) / mpf(81)


class Archimedes(PiMethod):
    """Archimedes' polygon method (~250 BC).

    Start with a hexagon inscribed in a unit circle and double the number
    of sides each iteration. The perimeter of the inscribed polygon
    approaches the circumference (2*pi*r). We track the inscribed polygon
    half-perimeter, which approaches pi.

    Uses the side-doubling recurrence for the inscribed polygon.
    """

    name = "Archimedes' Polygons"
    era = 2
    year = "~250 BC"
    inventor = "Archimedes of Syracuse"
    category = "geometry"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        # Start: hexagon inscribed in unit circle, side length = 1, n = 6 sides.
        n = 6
        s = mpf(1)  # side length of inscribed hexagon in a unit circle
        for _ in range(iterations):
            # Side-doubling formula for inscribed polygon
            s = sqrt(2 - 2 * sqrt(1 - (s * s) / 4))
            n *= 2
        # Perimeter = n * s; pi ~ perimeter / 2 (since diameter = 2)
        return n * s / 2


class ZuChongzhi(PiMethod):
    """Zu Chongzhi (429-500 AD) computed pi to 355/113, correct to 6
    decimal places, and held the world record for roughly 900 years.

    He used a polygon method equivalent to Archimedes' but pushed to
    12288 sides by hand. We reproduce his famous rational approximation
    (Milu, 355/113) which is what he is remembered for.
    """

    name = "Zu Chongzhi (355/113)"
    era = 2
    year = "~480 AD"
    inventor = "Zu Chongzhi"
    category = "geometry"

    def estimate(self, iterations: int, dps: int = 60):
        mp.dps = dps + 10
        return mpf(355) / mpf(113)
