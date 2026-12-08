# CIS-117 Final Project - Numerical Integration Lab
# Interactive geometry for fixed teaching examples, not numerical solvers.

import math
import random
from ui.plot_render import SmoothPlot


_rng = random.Random(117)
# Preserve the four example points from the lesson, then reveal a fixed sequence.
MONTE_POINTS = (0.10, 0.35, 0.70, 0.90) + tuple(_rng.random() for _ in range(96))


def diagram_controls(topic):
    """Return minimum, maximum, step, initial count and slider label."""
    if topic == "curve":
        return 1, 1, 1, 1, "Fixed introductory curve"
    if topic in ("simpson", "simpson_smooth"):
        return 2, 40, 2, 2, "Subintervals (even n)"
    if topic == "oscillation":
        return 1, 40, 1, 4, "Subintervals"
    if topic == "monte":
        return 4, 100, 1, 4, "Sample points"
    return 1, 40, 1, 2, "Subintervals"


def draw_lesson(canvas, topic, n=None):
    """Redraw a fixed teaching example at the chosen resolution."""
    minimum, maximum, step, initial, _ = diagram_controls(topic)
    n = initial if n is None else n
    if not isinstance(n, int) or not minimum <= n <= maximum or (n - minimum) % step:
        raise ValueError("Invalid diagram count.")
    canvas.delete("all")
    corner = topic == "simpson"
    # Use up to 150% of the original graph size, shrinking only to fit the card.
    available = canvas.winfo_width()
    if available <= 1:
        available = int(canvas.cget("width"))
    canvas_height = canvas.winfo_height()
    if canvas_height <= 1:
        canvas_height = int(canvas.cget("height"))
    width = max(40, min(480, available - 74, (canvas_height - 45)*320/125))
    height = width * 125 / 320
    left, top = (available-width)/2, 15
    canvas = SmoothPlot(canvas, available, canvas_height)
    y_max = 0.6 if corner else 1.1

    def point(x, y):
        """Convert example coordinates to canvas coordinates."""
        return left + width * x, top + height * (1 - y / y_max)

    def curve(x):
        """Return the displayed example function value."""
        if corner:
            return abs(x - 0.5)
        if topic == "turning":
            return 4 * x * (1 - x)
        if topic == "curvature":
            return 0.5 + 0.4 * math.sin(2 * math.pi * x)
        if topic == "oscillation":
            return math.sin(4 * math.pi * x) ** 2
        return x * x

    def line(points, **style):
        """Draw a line through example coordinates."""
        coords = [coord for x, y in points for coord in point(x, y)]
        canvas.create_line(*coords, **style)

    # Draw geometry only; no numerical integration totals are calculated.
    if topic in ("left", "right", "midpoint", "turning", "curvature"):
        offset = {"left": 0, "right": 1, "midpoint": 0.5,
                  "turning": 0, "curvature": 0.5}[topic]
        for i in range(n):
            x0, y0 = point(i / n, curve((i + offset) / n))
            x1, y1 = point((i + 1) / n, 0)
            canvas.create_rectangle(x0, y0, x1, y1, fill="#fce2ba", outline="#ad6414")
    elif topic in ("trapezoid", "oscillation"):
        for i in range(n):
            a, b = i / n, (i + 1) / n
            coords = [coord for x, y in [(a, 0), (a, curve(a)), (b, curve(b)), (b, 0)]
                      for coord in point(x, y)]
            canvas.create_polygon(*coords, fill="#fce2ba", outline="#ad6414", width=1)
    elif corner or topic == "simpson_smooth":
        for i in range(2, n, 2):
            x = i / n
            line([(x, 0), (x, y_max)], fill="#cbd5e1", dash=(2, 3))
    elif topic == "curve":
        coords = [coord for x, y in [(0, 0)] + [(i / 100, (i / 100)**2)
                  for i in range(101)] + [(1, 0)] for coord in point(x, y)]
        canvas.create_polygon(*coords, fill="#dbeafe", outline="")

    line([(0, 0), (1, 0)], fill="#64748b")
    line([(0, 0), (0, y_max)], fill="#64748b")
    for x in (0, 0.5, 1):
        px, py = point(x, 0)
        canvas.create_text(px, py + 12, text=str(x), fill="#334155", font=("Segoe UI", 11))
    for y in (0.25, 0.5) if corner else (0.5, 1):
        px, py = point(0, y)
        canvas.create_text(px - 7, py, text=str(y), anchor="e", fill="#334155", font=("Segoe UI", 11))

    xs = [i / 400 for i in range(401)]
    line([(x, curve(x)) for x in xs], fill="#2563eb", width=3)

    if corner:
        # Special-case geometry for the fixed V-shaped function, not a solver.
        # Only a panel straddling the corner needs a non-linear interpolant.
        h = 1 / n
        for i in range(0, n, 2):
            a, b = i / n, (i + 2) / n
            if i < n // 2 < i + 2:
                panel_x = [a + (b - a) * j / 30 for j in range(31)]
                line([(x, (x - 0.5)**2 / h) for x in panel_x],
                     fill="#ad6414", width=2, dash=(5, 3))
            else:
                line([(a, curve(a)), (b, curve(b))],
                     fill="#ad6414", width=2, dash=(5, 3))
        for i in range(n + 1):
            px, py = point(i / n, curve(i / n))
            canvas.create_oval(px - 2, py - 2, px + 2, py + 2,
                               fill="#ad6414", outline="")
        if n % 4 == 0:
            caption = f"n = {n}: corner is a panel boundary; both methods match the V."
        else:
            caption = f"n = {n}: dashed Simpson curve misses the V; trapezoidal is exact."
    elif topic == "simpson_smooth":
        # The fixed quadratic is its own interpolant on every panel.
        line([(x, curve(x)) for x in xs], fill="#ad6414", width=2, dash=(5, 3))
        for i in range(n + 1):
            px, py = point(i / n, curve(i / n))
            canvas.create_oval(px - 2, py - 2, px + 2, py + 2,
                               fill="#ad6414", outline="")
        caption = f"x²: the Simpson panels match the curve exactly, n = {n}"
    elif topic == "turning":
        caption = f"Blue: 4x(1-x) | Orange: left rectangles, n = {n}"
    elif topic == "curvature":
        caption = f"Blue: 0.5 + 0.4 sin(2πx) | Orange: midpoint rectangles, n = {n}"
    elif topic == "oscillation":
        for i in range(n + 1):
            px, py = point(i / n, curve(i / n))
            canvas.create_oval(px - 2, py - 2, px + 2, py + 2,
                               fill="#ad6414", outline="")
        caption = f"Blue: sin²(4πx) | Orange: trapezoidal grid, n = {n}"
    elif topic == "monte":
        for x in MONTE_POINTS[:n]:
            line([(x, 0), (x, curve(x))], fill="#ad6414", dash=(3, 3))
            px, py = point(x, curve(x))
            canvas.create_oval(px - 4, py - 4, px + 4, py + 4, fill="#ad6414", outline="")
        caption = f"Blue: x² | Orange: {n} fixed-sequence sample locations"
    elif topic in ("left", "right", "midpoint", "trapezoid"):
        caption = f"Blue: x² | Orange: approximation, n = {n}"
    else:
        caption = "Blue: f(x) = x² on [0, 1] | Shaded area = 1/3"

    canvas.finish()
    return caption


def diagram_legend(topic, n):
    """Return the original example's curve label, approximation label and count."""
    curves = {"turning": "4x(1 − x)", "curvature": "0.5 + 0.4 sin(2πx)",
              "oscillation": "sin²(4πx)", "simpson": "|x − 0.5|"}
    labels = {"turning": "Left rectangles", "curvature": "Midpoint rectangles",
              "oscillation": "Trapezoidal grid", "monte": "Sample locations",
              "simpson": "Simpson panels", "simpson_smooth": "Simpson panels",
              "curve": "Shaded area = 1/3"}
    return (curves.get(topic, "x²"), labels.get(topic, "Approximation"),
            "" if topic == "curve" else f"n = {n}")
