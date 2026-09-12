import matplotlib.pyplot as plt

objectives = ["Pure delay", "Pure area", "ED²P"]
access_time = [2.89231, 4.23094, 2.90184]
area = [10.96953, 9.21901, 11.47421]

SURFACE = "#fcfcfb"
TEXT_PRIMARY = "#0b0b0b"
TEXT_SECONDARY = "#52514e"
GRID = "#e3e2dd"
# categorical slots 1-3, fixed order
COLORS = ["#2a78d6", "#eb6834", "#1baf7a"]

fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.6), dpi=150)
fig.patch.set_facecolor(SURFACE)

def bar_chart(ax, values, ylabel, title, fmt):
    ax.set_facecolor(SURFACE)
    bars = ax.bar(objectives, values, color=COLORS, width=0.55,
                   edgecolor=SURFACE, linewidth=1.5, zorder=3)
    for rect, v in zip(bars, values):
        ax.annotate(fmt.format(v), (rect.get_x() + rect.get_width() / 2, v),
                    textcoords="offset points", xytext=(0, 6), ha="center",
                    fontsize=9.5, color=TEXT_PRIMARY)
    ax.set_ylabel(ylabel, color=TEXT_PRIMARY, fontsize=10.5)
    ax.set_title(title, color=TEXT_PRIMARY, fontsize=11.5, pad=12)
    ax.set_ylim(top=max(values) * 1.18)
    ax.grid(True, axis="y", color=GRID, linewidth=0.8, zorder=0)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax.spines[spine].set_color(GRID)
    ax.tick_params(colors=TEXT_SECONDARY, labelsize=9.5)
    ax.tick_params(axis="x", colors=TEXT_PRIMARY)

bar_chart(axes[0], access_time, "Access time (ns)", "Access time by objective", "{:.2f}")
bar_chart(axes[1], area, "Area (mm²)", "Area by objective", "{:.2f}")

fig.suptitle("CACTI 2MB cache: effect of design objective (Ndwl/Ndbl re-optimized per run)",
             color=TEXT_PRIMARY, fontsize=12.5, y=1.02)
fig.tight_layout()
fig.savefig("objective_comparison.png", facecolor=SURFACE, bbox_inches="tight")
print("saved objective_comparison.png")
