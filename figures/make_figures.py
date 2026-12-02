# Builds report figures from the recorded results (seed 0) in ISAC_Project_Plan.md
import os, numpy as np, matplotlib
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # outputs go next to this script
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#666666",
                     "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666"})
BLUE, GRAY, TXT = "#257de0", "#8a8a8a", "#191919"
N_TEST_LAB = 1104   # 20% of 5,520
base = 92.21
def ci(acc, n=N_TEST_LAB):      # 95% binomial (normal approx) half width in %
    p = acc / 100; return 196 * np.sqrt(p * (1 - p) / n)

sweeps = [("Subcarriers kept", [30, 15, 8, 4, 2], [92.2, 92.1, 93.5, 94.8, 96.4]),
          ("Antennas kept", [3, 2, 1], [92.2, 70.6, 84.8]),
          ("Time steps kept", [200, 100, 50, 25], [92.2, 90.1, 85.3, 79.2])]
fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.2), sharey=True)
for ax, (lab, xs, ys) in zip(axs, sweeps):
    pos = np.arange(len(xs))
    ax.axhspan(base - 5, base, color="#e8f1fc", zorder=0)
    ax.axhline(base, color=GRAY, lw=1, ls="--", zorder=1)
    ax.errorbar(pos, ys, yerr=[ci(y) for y in ys], color=BLUE, lw=2, marker="o", ms=5,
                capsize=2, elinewidth=1, zorder=3)
    for p, y in zip(pos, ys):
        ax.annotate(f"{y:.1f}", (p, y), textcoords="offset points", xytext=(0, 7),
                    ha="center", fontsize=7, color=TXT)
    ax.set_xticks(pos, [str(x) for x in xs]); ax.set_xlabel(lab)
    ax.grid(axis="y", color="#e6e6e6", lw=0.6); ax.set_axisbelow(True)
axs[0].set_ylabel("Lab test accuracy (%)"); axs[0].set_ylim(65, 101)
axs[0].text(0.02, base - 4.2, "within 5 pts of full CSI", fontsize=6.5, color="#666666")
plt.tight_layout(); plt.savefig("budget_sweeps.pdf"); plt.savefig("budget_sweeps.png", dpi=200)

# accuracy vs input size
pts = [("full", 36000, 92.2), ("15 sub", 18000, 92.1), ("8 sub", 9600, 93.5), ("4 sub", 4800, 94.8),
       ("2 sub", 2400, 96.4), ("2 ant", 24000, 70.6), ("1 ant", 12000, 84.8),
       ("100 t", 18000, 90.1), ("50 t", 9000, 85.3), ("25 t", 4500, 79.2)]
fig, ax = plt.subplots(figsize=(3.4, 2.4))
groups = {"sub": ("Subcarriers", BLUE, "o"), "ant": ("Antennas", "#5a5a5a", "s"), " t": ("Time steps", "#b0b0b0", "^")}
ax.axhline(base - 5, color=GRAY, lw=0.8, ls=":")
for key, (name, col, mk) in groups.items():
    g = [p for p in pts if key in p[0]]
    if key == "sub": g = [pts[0]] + g
    ax.scatter([p[1] for p in g], [p[2] for p in g], color=col, marker=mk, s=28, label=name,
               edgecolor="white", linewidth=0.8, zorder=3)
for n, x, y in pts:
    ax.annotate(n, (x, y), textcoords="offset points", xytext=(4, -3), fontsize=6, color="#666666")
ax.set_xscale("log"); ax.set_xticks([2400, 4800, 9600, 18000, 36000], ["2.4k", "4.8k", "9.6k", "18k", "36k"]); ax.minorticks_off(); ax.set_xlabel("Input values per sample (log scale)")
ax.set_ylabel("Lab test accuracy (%)"); ax.grid(color="#e6e6e6", lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=7, loc="lower left")
plt.tight_layout(); plt.savefig("acc_vs_size.pdf"); plt.savefig("acc_vs_size.png", dpi=200)

# generalization
fig, ax = plt.subplots(figsize=(3.4, 2.0))
names = ["Train lab,\ntest home", "Train home,\ntest home", "Train lab,\ntest lab"]
vals = [0.72, 89.5, 92.21]
cols = [GRAY, BLUE, BLUE]
b = ax.barh(names, vals, color=cols, height=0.55)
for rect, v in zip(b, vals):
    ax.text(v + 1.5, rect.get_y() + rect.get_height() / 2, f"{v:.2f}%  (chance is 0.36%)" if v < 1 else f"{v:.1f}%",
            va="center", fontsize=7, color=TXT)
ax.axvline(100 / 276, color="#c0392b", lw=0.8)
ax.set_xlim(0, 105); ax.set_xlabel("Test accuracy (%)"); ax.invert_yaxis()
plt.tight_layout(); plt.savefig("generalization.pdf"); plt.savefig("generalization.png", dpi=200)
print("ok")
