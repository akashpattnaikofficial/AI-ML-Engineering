import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2025, 2026, 2027])
y1 = np.array([15, 65, 85, 31])
y2 = np.array([45, 63, 96, 21])

line_style = dict(
    marker=".",
    markersize=30,
    markerfacecolor="green",
    markeredgecolor="black",
    linestyle="dashed",
    linewidth=5
)

text_style = dict(
    family="Sans-serif",
    fontweight="bold",
    color="blue"
)

plt.title("Class Size", fontsize=25, **text_style)
plt.xlabel("Year", fontsize=20, **text_style)
plt.ylabel("Number of Students", fontsize=20, **text_style)
plt.plot(x, y1, color="pink", **line_style)
plt.plot(x, y2, color="cyan", **line_style)
plt.tick_params(axis="both", colors = "red")

plt.xticks(x)
plt.show()