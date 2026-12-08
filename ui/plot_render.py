# CIS-117 Final Project - Numerical Integration Lab
# Draw lesson graphs with Pillow and display them on a Tkinter canvas.
# I used ChatGPT to help implement anti-aliasing for smoother graphs.

import math
from PIL import Image, ImageDraw, ImageTk


class SmoothPlot:
    """Draw at three times the display size for smoother edges."""

    def __init__(self, canvas, width, height):
        """Create a blank image and a Pillow drawing object."""
        self.canvas = canvas
        self.width = width
        self.height = height
        self.scale = 3
        self.image = Image.new("RGB", (width * self.scale, height * self.scale),
                               canvas.cget("bg"))
        self.draw = ImageDraw.Draw(self.image)

    def scaled_points(self, coords):
        """Convert canvas coordinates to positions on the larger image."""
        points = []
        for i in range(0, len(coords), 2):
            points.append((coords[i] * self.scale, coords[i + 1] * self.scale))
        return points

    def create_line(self, *coords, fill, width=1, dash=None):
        """Draw solid or dashed lines using Pillow."""
        points = self.scaled_points(coords)
        thickness = max(1, round(width * self.scale))
        if len(points) < 2:
            return
        if not dash:
            self.draw.line(points, fill=fill, width=thickness, joint="curve")
            return

        # Keep the same dash pattern across consecutive curve segments.
        if any(not math.isfinite(length) or length <= 0 for length in dash):
            raise ValueError("Dash lengths must be positive and finite.")
        pattern = [length * self.scale for length in dash]
        if len(pattern) % 2:
            pattern = pattern * 2
        index = 0
        remaining = pattern[0]
        for i in range(len(points) - 1):
            x0, y0 = points[i]
            x1, y1 = points[i + 1]
            length = math.hypot(x1 - x0, y1 - y0)
            distance = 0
            while distance < length - 1e-9:
                step = min(remaining, length - distance)
                if index % 2 == 0:
                    start = distance / length
                    end = (distance + step) / length
                    a = (x0 + (x1 - x0) * start, y0 + (y1 - y0) * start)
                    b = (x0 + (x1 - x0) * end, y0 + (y1 - y0) * end)
                    self.draw.line([a, b], fill=fill, width=thickness)
                distance += step
                remaining -= step
                if remaining <= 1e-9:
                    index = (index + 1) % len(pattern)
                    remaining = pattern[index]

    def create_polygon(self, *coords, fill, outline="", width=1):
        """Draw a filled polygon with an optional border."""
        points = self.scaled_points(coords)
        self.draw.polygon(points, fill=fill or None)
        if outline:
            self.create_line(*coords, *coords[:2], fill=outline, width=width)

    def create_rectangle(self, x0, y0, x1, y1, **style):
        """Draw a Riemann rectangle."""
        self.create_polygon(x0, y0, x1, y0, x1, y1, x0, y1, **style)

    def create_oval(self, x0, y0, x1, y1, fill, outline=""):
        """Draw a sample point."""
        box = (x0 * self.scale, y0 * self.scale,
               x1 * self.scale, y1 * self.scale)
        self.draw.ellipse(box, fill=fill, outline=outline or None)

    def create_text(self, *args, **kwargs):
        """Use Tkinter for the graph's text labels."""
        self.canvas.create_text(*args, **kwargs)

    def finish(self):
        """Shrink the image and place it behind the labels."""
        image = self.image.resize((self.width, self.height), Image.Resampling.LANCZOS)
        self.canvas._plot_image = ImageTk.PhotoImage(image, master=self.canvas)
        item = self.canvas.create_image(0, 0, image=self.canvas._plot_image, anchor="nw")
        self.canvas.tag_lower(item)
