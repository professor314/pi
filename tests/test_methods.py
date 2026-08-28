"""Tests for pilib: verify each method earns the expected number of correct
digits, and that deterministic methods converge monotonically."""

import os
import sys

import pytest
from hypothesis import given, settings, strategies as st

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pilib import (
    BabylonianEgyptian, Archimedes, ZuChongzhi,
    Leibniz, Nilakantha, Machin, EulerBasel,
    MonteCarlo, GaussLegendre, Ramanujan, Chudnovsky,
    count_correct_digits, REFERENCE_PI, ALL_METHODS,
)


# --- Era 1 & 2: ancient / geometry ---

def test_egyptian_gets_two_digits():
    # (16/9)^2 = 3.1604... matches "3.1"
    assert BabylonianEgyptian().correct_digits(1, dps=20) == 2


def test_archimedes_converges():
    m = Archimedes()
    # 25 doublings should give well over a dozen correct digits
    assert m.correct_digits(25, dps=40) >= 13


def test_zu_chongzhi_six_places():
    # 355/113 is correct to 6 decimal places (7 leading digits with the 3)
    assert ZuChongzhi().correct_digits(1, dps=20) == 7


# --- Era 3: series ---

def test_leibniz_is_slow():
    # 100k terms earns about 5 digits. Assert it's in that neighborhood.
    d = Leibniz().correct_digits(100_000, dps=20)
    assert 4 <= d <= 6


def test_nilakantha_beats_leibniz():
    n = Nilakantha().correct_digits(1000, dps=30)
    l = Leibniz().correct_digits(1000, dps=30)
    assert n > l


def test_machin_gets_many_digits():
    # 50 terms of Machin earns roughly 70 digits
    assert Machin().correct_digits(50, dps=90) >= 70


def test_euler_basel_recovers_pi():
    # Slow, but 100k terms should give at least 4 digits
    assert EulerBasel().correct_digits(100_000, dps=20) >= 4


# --- Era 4: probability / iteration ---

def test_monte_carlo_ballpark():
    # Random and slow, but a million darts should land within ~0.01 of pi
    est = MonteCarlo().estimate(1_000_000, dps=20)
    assert abs(float(est) - float(REFERENCE_PI)) < 0.01


def test_gauss_legendre_doubles():
    m = GaussLegendre()
    # digits roughly double each step; 6 iterations >= ~100 digits
    assert m.correct_digits(6, dps=120) >= 100


# --- Era 5: the crazy people ---

def test_ramanujan_eight_digits_per_term():
    # ~8 digits/term; 5 terms should clear 35 digits
    assert Ramanujan().correct_digits(5, dps=60) >= 35


def test_chudnovsky_fourteen_digits_per_term():
    # ~14 digits/term; 10 terms should clear 130 digits
    assert Chudnovsky().correct_digits(10, dps=160) >= 130


def test_chudnovsky_hundreds_of_digits():
    est = Chudnovsky().estimate(40, dps=500)
    assert count_correct_digits(est, dps=500) >= 400


# --- Convergence ordering (digits per term ranking) ---

def test_convergence_ordering():
    # At a fixed small term count, digits-per-term should rank as expected.
    leibniz = Leibniz().correct_digits(20, dps=60)
    machin = Machin().correct_digits(20, dps=60)
    ramanujan = Ramanujan().correct_digits(20, dps=200)
    chudnovsky = Chudnovsky().correct_digits(20, dps=300)
    assert leibniz < machin < ramanujan < chudnovsky


# --- Property test: deterministic methods are non-decreasing in iterations ---

DETERMINISTIC = [Archimedes, Machin, GaussLegendre, Ramanujan, Chudnovsky]


@pytest.mark.parametrize("method_cls", DETERMINISTIC)
@settings(max_examples=15, deadline=None)
@given(data=st.data())
def test_monotonic_convergence(method_cls, data):
    m = method_cls()
    n1 = data.draw(st.integers(min_value=1, max_value=8))
    n2 = data.draw(st.integers(min_value=1, max_value=8))
    lo, hi = min(n1, n2), max(n1, n2)
    d_lo = m.correct_digits(lo, dps=120)
    d_hi = m.correct_digits(hi, dps=120)
    assert d_hi >= d_lo


def test_all_methods_have_metadata():
    for cls in ALL_METHODS:
        m = cls()
        assert m.name and m.era in (1, 2, 3, 4, 5) and m.year and m.inventor
