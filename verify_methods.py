"""Quick verification that all methods produce correct pi digits."""
import sys
sys.path.insert(0, r"c:\Users\profe\OneDrive\Desktop\Sean Obsidian\Projects\pi")

from pilib import ALL_METHODS

print(f"{'Method':<28} {'Year':<22} {'Iters':<8} {'Digits':<8}")
print("-" * 70)

# Reasonable iteration counts per method for a quick check
iters = {
    "Babylonian / Egyptian": 1,
    "Archimedes' Polygons": 25,
    "Zu Chongzhi (355/113)": 1,
    "Madhava-Leibniz": 100000,
    "Nilakantha": 1000,
    "Machin's Formula": 50,
    "Euler (Basel Problem)": 100000,
    "Monte Carlo": 1000000,
    "Gauss-Legendre (AGM)": 8,
    "Ramanujan's Series": 10,
    "Chudnovsky Algorithm": 10,
}

for MethodCls in ALL_METHODS:
    m = MethodCls()
    n = iters.get(m.name, 20)
    digits = m.correct_digits(n, dps=100)
    print(f"{m.name:<28} {m.year:<22} {n:<8} {digits:<8}")
