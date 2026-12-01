# CIS-117 Final Project — Numerical Integration Lab
# Fixed teaching diagrams. These do not implement numerical integration.

import tkinter as tk


def draw_lesson(canvas, topic):
    """Draw a fixed conceptual diagram on the learning canvas."""
    canvas.delete("all")
    corner = topic == "simpson"
    left, top, width, height = 48, 14, 320, 125
    y_max = 0.6 if corner else 1.1

    def point(x, y):
        """Convert example coordinates to canvas coordinates."""
        return left + width * x, top + height * (1 - y / y_max)

    def curve(x):
        """Return the displayed example function value."""
        return abs(x - 0.5) if corner else x * x

    def line(points, **style):
        """Draw a line through example coordinates."""
        coords = [coord for x, y in points for coord in point(x, y)]
        canvas.create_line(*coords, **style)

    # These are fixed visual examples with two subdivisions, not solvers.
    if topic in ("left", "right", "midpoint"):
        heights = {"left": (0, 0.25), "right": (0.25, 1),
                   "midpoint": (0.0625, 0.5625)}[topic]
        for i, value in enumerate(heights):
            x0, y0 = point(i / 2, value)
            x1, y1 = point((i + 1) / 2, 0)
            canvas.create_rectangle(x0, y0, x1, y1, fill="#fce2ba", outline="#ad6414")
    elif topic == "trapezoid":
        coords = [coord for x, y in [(0, 0), (0.5, 0.25), (1, 1), (1, 0)]
                  for coord in point(x, y)]
        canvas.create_polygon(*coords, fill="#fce2ba", outline="#ad6414", width=2)

    line([(0, 0), (1, 0)], fill="#64748b")
    line([(0, 0), (0, y_max)], fill="#64748b")
    for x in (0, 0.5, 1):
        px, py = point(x, 0)
        canvas.create_text(px, py + 12, text=str(x), fill="#334155")
    for y in (0.25, 0.5) if corner else (0.5, 1):
        px, py = point(0, y)
        canvas.create_text(px - 7, py, text=str(y), anchor="e", fill="#334155")

    xs = [i / 100 for i in range(101)]
    line([(x, curve(x)) for x in xs], fill="#2563eb", width=3)

    if corner:
        line([(x, 2 * (x - 0.5) ** 2) for x in xs],
             fill="#ad6414", width=2, dash=(5, 3))
        caption = "Blue: exact V-shape (also trapezoid) | Dashed: Simpson parabola"
    elif topic == "monte":
        for x in (0.10, 0.35, 0.70, 0.90):
            line([(x, 0), (x, curve(x))], fill="#ad6414", dash=(3, 3))
            px, py = point(x, curve(x))
            canvas.create_oval(px - 4, py - 4, px + 4, py + 4, fill="#ad6414", outline="")
        caption = "Blue: f(x) = x² | Orange: four sample locations"
    elif topic in ("left", "right", "midpoint", "trapezoid"):
        caption = "Blue: f(x) = x² | Orange: approximation, n = 2"
    else:
        caption = "Blue: f(x) = x² on [0, 1]"

    canvas.create_text(205, 174, text=caption, width=398, fill="#334155",
                       font=("Arial", 9))
