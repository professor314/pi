"""Generate all matplotlib graphics for the blog post and notebook."""
import sys
sys.path.insert(0, r"c:\Users\profe\OneDrive\Desktop\Sean Obsidian\Projects\pi")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from pilib.compare import plot_convergence

BLOG = r"c:\Users\profe\OneDrive\Desktop\Sean Obsidian\Projects\web-page\imadestuff-blog\content\posts\its-time-for-pi"

# 1. The money-shot convergence plot
plot_convergence(f"{BLOG}/convergence.png", dps=120)
print("convergence.png done")

# 2. Circle / diameter diagram
fig, ax = plt.subplots(figsize=(6, 6))
circle = plt.Circle((0, 0), 1, fill=False, linewidth=2, color="black")
ax.add_patch(circle)
ax.plot([-1, 1], [0, 0], "r-", linewidth=2)  # diameter
ax.annotate("diameter (d)", xy=(0, 0), xytext=(-0.4, 0.1), color="red", fontsize=12)
ax.annotate("", xy=(1, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="red"))
# Arc annotation for circumference
theta = np.linspace(0, np.pi/2, 50)
ax.plot(1.08*np.cos(theta), 1.08*np.sin(theta), "b-", linewidth=2)
ax.annotate("circumference (C)", xy=(0.76, 0.76), xytext=(0.3, 1.15), color="blue", fontsize=12)
ax.text(0, -1.35, r"$\pi = C / d$", ha="center", fontsize=18)
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect("equal")
ax.axis("off")
plt.title("What pi is")
plt.tight_layout()
plt.savefig(f"{BLOG}/circle-diameter.png", dpi=140)
plt.close()
print("circle-diameter.png done")

# 3. Archimedes polygon squeeze
fig, ax = plt.subplots(figsize=(6, 6))
circle = plt.Circle((0, 0), 1, fill=False, linewidth=1.5, color="black", linestyle="--")
ax.add_patch(circle)
for n, color, r in [(6, "tab:red", 1), (12, "tab:orange", 1)]:
    angles = np.linspace(0, 2*np.pi, n+1)
    xs = np.cos(angles)
    ys = np.sin(angles)
    ax.plot(xs, ys, color=color, linewidth=1.5, label=f"{n}-gon (inscribed)")
ax.set_xlim(-1.3, 1.3)
ax.set_ylim(-1.3, 1.3)
ax.set_aspect("equal")
ax.axis("off")
ax.legend(loc="lower center", fontsize=9)
plt.title("Archimedes: trap pi between polygons")
plt.tight_layout()
plt.savefig(f"{BLOG}/archimedes-polygons.png", dpi=140)
plt.close()
print("archimedes-polygons.png done")

# 4. Monte Carlo / darts
fig, ax = plt.subplots(figsize=(6, 6))
rng = np.random.default_rng(42)
pts = rng.random((2000, 2))
inside = pts[:, 0]**2 + pts[:, 1]**2 <= 1
ax.scatter(pts[inside, 0], pts[inside, 1], s=4, color="tab:blue", alpha=0.6)
ax.scatter(pts[~inside, 0], pts[~inside, 1], s=4, color="tab:red", alpha=0.6)
theta = np.linspace(0, np.pi/2, 100)
ax.plot(np.cos(theta), np.sin(theta), "black", linewidth=2)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_aspect("equal")
frac_in = inside.sum() / len(pts)
ax.set_title(f"Monte Carlo: pi from randomness\n4 x {inside.sum()}/{len(pts)} = {4*frac_in:.4f}")
plt.tight_layout()
plt.savefig(f"{BLOG}/monte-carlo.png", dpi=140)
plt.close()
print("monte-carlo.png done")

print("\nAll graphics generated.")
