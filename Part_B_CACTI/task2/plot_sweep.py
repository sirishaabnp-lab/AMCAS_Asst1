import csv
import math
import matplotlib.pyplot as plt

rows = []
with open("results.csv") as f:
    reader = csv.DictReader(f)
    for r in reader:
        rows.append((float(r["log2_capacity"]), float(r["access_time_ns"]), int(r["capacity_bytes"])))

rows.sort()
x = [r[0] for r in rows]
y = [r[1] for r in rows]
caps = [r[2] for r in rows]

SURFACE = "#fcfcfb"
TEXT_PRIMARY = "#0b0b0b"
TEXT_SECONDARY = "#52514e"
SERIES = "#2a78d6"
GRID = "#e3e2dd"

fig, ax = plt.subplots(figsize=(7.5, 5), dpi=150)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)

# Reference line: naive "one gate delay per doubling" -> constant slope
# anchored at the first two measured points, extended across the full range.
slope0 = y[1] - y[0]
ref_y = [y[0] + slope0 * (xi - x[0]) for xi in x]
ax.plot(x, ref_y, linestyle=(0, (4, 3)), linewidth=1.5, color=TEXT_SECONDARY,
         label="constant-slope reference (256KB→512KB rate)", zorder=2)

ax.plot(x, y, linewidth=2, color=SERIES, zorder=3, solid_capstyle="round")
ax.scatter(x, y, s=64, color=SERIES, zorder=4, edgecolors=SURFACE, linewidths=1.2)

def fmt_cap(b):
    if b < 1024 * 1024:
        return f"{b // 1024}KB"
    return f"{b // (1024*1024)}MB"

for xi, yi, c in zip(x, y, caps):
    ax.annotate(f"{fmt_cap(c)}\n{yi:.2f} ns", (xi, yi), textcoords="offset points",
                xytext=(0, 10), ha="center", fontsize=8.5, color=TEXT_SECONDARY)

ax.set_xlabel("log₂(capacity in bytes)", color=TEXT_PRIMARY, fontsize=11)
ax.set_ylabel("Access time (ns)", color=TEXT_PRIMARY, fontsize=11)
ax.set_title("CACTI access time vs. cache capacity (45nm, 8-way, 64B line, 4 banks)",
             color=TEXT_PRIMARY, fontsize=12, pad=14)

ax.grid(True, color=GRID, linewidth=0.8, zorder=0)
for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
for spine in ["left", "bottom"]:
    ax.spines[spine].set_color(GRID)

ax.tick_params(colors=TEXT_SECONDARY, labelsize=9)
ax.set_xticks(x)
ax.set_xticklabels([f"{int(xi)}" for xi in x])

ax.legend(frameon=False, fontsize=8.5, labelcolor=TEXT_SECONDARY, loc="upper left")
ax.set_ylim(top=max(y) * 1.12)

fig.tight_layout()
fig.savefig("access_time_vs_log2_capacity.png", facecolor=SURFACE)
print("saved access_time_vs_log2_capacity.png")
