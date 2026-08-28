"""Convergence comparison utilities and plot generation."""

from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .base import PiMethod
from . import ALL_METHODS


def convergence_table(iteration_budget: dict[str, int] | None = None, dps: int = 120):
    """Return a list of dicts summarizing each method's performance."""
    default_budget = {
        "Babylonian / Egyptian": 1,
        "Archimedes' Polygons": 25,
        "Zu Chongzhi (355/113)": 1,
        "Madhava-Leibniz": 100000,
        "Nilakantha": 2000,
        "Machin's Formula": 60,
        "Euler (Basel Problem)": 100000,
        "Monte Carlo": 1000000,
        "Gauss-Legendre (AGM)": 8,
        "Ramanujan's Series": 12,
        "Chudnovsky Algorithm": 12,
    }
    budget = iteration_budget or default_budget

    rows = []
    for MethodCls in ALL_METHODS:
        m = MethodCls()
        n = budget.get(m.name, 20)
        digits = m.correct_digits(n, dps=dps)
        rows.append({
            "name": m.name,
            "era": m.era,
            "year": m.year,
            "category": m.category,
            "iterations": n,
            "correct_digits": digits,
            "digits_per_iter": digits / n if n else 0,
        })
    return rows


def print_table(rows=None):
    """Print a readable convergence table."""
    rows = rows or convergence_table()
    print(f"{'Method':<26}{'Era':<5}{'Year':<16}{'Iters':>10}{'Digits':>8}{'Dig/iter':>12}")
    print("-" * 80)
    for r in rows:
        print(f"{r['name']:<26}{r['era']:<5}{r['year']:<16}"
              f"{r['iterations']:>10}{r['correct_digits']:>8}{r['digits_per_iter']:>12.4f}")


def plot_convergence(save_path: str, dps: int = 120):
    """Generate the money-shot log-scale convergence plot.

    For a representative subset, plot correct digits vs iterations so the
    dramatic difference between slow series and fast hypergeometric methods
    is visible on one chart.
    """
    # Methods worth plotting a curve for (skip the fixed-value ancient ones)
    from .series import Leibniz, Nilakantha, Machin
    from .iterative import GaussLegendre
    from .modern import Ramanujan, Chudnovsky
    from .ancient import Archimedes

    specs = [
        (Leibniz(), range(1, 201, 10), "tab:red"),
        (Archimedes(), range(1, 26), "tab:brown"),
        (Nilakantha(), range(1, 201, 10), "tab:orange"),
        (Machin(), range(1, 51, 2), "tab:green"),
        (GaussLegendre(), range(1, 9), "tab:blue"),
        (Ramanujan(), range(1, 13), "tab:purple"),
        (Chudnovsky(), range(1, 13), "black"),
    ]

    plt.figure(figsize=(11, 7))
    for method, iters, color in specs:
        xs, ys = [], []
        for n in iters:
            xs.append(n)
            ys.append(method.correct_digits(n, dps=dps))
        plt.plot(xs, ys, marker="o", markersize=3, label=method.name, color=color)

    plt.xlabel("Iterations (terms)")
    plt.ylabel("Correct digits of pi")
    plt.title("How fast each method finds pi\n(more digits per term = further right in history)")
    plt.legend(loc="upper left", fontsize=9)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=140)
    plt.close()
    return save_path
