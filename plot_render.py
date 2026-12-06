# CIS-117 Final Project — Numerical Integration Lab
# Supersampled diagram geometry, using only Python's standard library.

import base64
import math
import struct
import tkinter as tk
import zlib
from ui_widgets import _png_chunk


class SmoothPlot:
    """Render shapes at 3x resolution, then average pixels for smooth edges."""

    def __init__(self, canvas, width, height):
        """Allocate an indexed-color raster; keep axis labels as native text."""
        self.canvas = canvas
        self.width, self.height = width, height
        self.scale = 3
        self.w, self.h = width * self.scale, height * self.scale
        self.colors = []
        self.color_ids = {}
        self._color_rows = []
        self.min_y, self.max_y = self.h, -1
        background = self.color(canvas.cget("bg"))
        self.pixels = bytearray([background]) * (self.w * self.h)
        self.background_row = b"\x00" + bytes(self.colors[background]) * width

    def color(self, value):
        """Convert a Tk color to a compact palette index."""
        if value not in self.color_ids:
            self.color_ids[value] = len(self.colors)
            self.colors.append(tuple(v // 257 for v in self.canvas.winfo_rgb(value)))
            self._color_rows.append(memoryview(bytes([self.color_ids[value]]) * self.w))
        return self.color_ids[value]

    def span(self, y, left, right, color):
        """Fill the covered high-resolution pixel centers in one scanline."""
        a = max(0, math.ceil(left - 0.5))
        b = min(self.w, math.ceil(right - 0.5))
        if 0 <= y < self.h and b > a:
            start = y * self.w + a
            self.pixels[start:start+b-a] = self._color_rows[color][:b-a]
            self.min_y = min(self.min_y, y)
            self.max_y = max(self.max_y, y)

    def polygon(self, points, color):
        """Fill a polygon using scanline intersections."""
        points = [(x*self.scale, y*self.scale) for x, y in points]
        edges = [(x0, y0, min(y0,y1), max(y0,y1), (x1-x0)/(y1-y0))
                 for (x0,y0),(x1,y1) in zip(points, points[1:] + points[:1])
                 if y0 != y1]
        first = max(0, math.ceil(min(y for _, y in points)-0.5))
        last = min(self.h, math.ceil(max(y for _, y in points)-0.5))
        for y in range(first, last):
            cy = y + 0.5
            crossings = sorted(x0+(cy-y0)*slope
                               for x0,y0,lo,hi,slope in edges if lo <= cy < hi)
            for a,b in zip(crossings[::2], crossings[1::2]):
                self.span(y, a, b, color)

    def disk(self, x, y, radius, color):
        """Fill a small circle, including stroke joins and sample dots."""
        x, y, radius = x*self.scale, y*self.scale, radius*self.scale
        radius_squared = radius*radius
        for row in range(max(0, math.ceil(y-radius-0.5)),
                         min(self.h, math.ceil(y+radius-0.5))):
            half = math.sqrt(max(0, radius_squared-(row+0.5-y)**2))
            self.span(row, x-half, x+half, color)

    def segment(self, a, b, radius, color, start_cap=True):
        """Draw one line segment with rounded ends."""
        x0,y0 = a
        x1,y1 = b
        dx,dy = x1-x0,y1-y0
        length = math.hypot(dx,dy)
        if length:
            nx,ny = -dy*radius/length,dx*radius/length
            self.polygon([(x0+nx,y0+ny),(x1+nx,y1+ny),
                          (x1-nx,y1-ny),(x0-nx,y0-ny)],color)
        if start_cap:
            self.disk(x0,y0,radius,color)
        self.disk(x1,y1,radius,color)

    def create_line(self, *coords, fill, width=1, dash=None):
        """Draw solid or continuously dashed polylines."""
        points = list(zip(coords[::2],coords[1::2]))
        color = self.color(fill)
        radius = width / 2
        if not dash:
            for i,(a,b) in enumerate(zip(points,points[1:])):
                self.segment(a,b,radius,color,start_cap=(i == 0))
            return
        if any(not math.isfinite(value) or value <= 0 for value in dash):
            raise ValueError("Dash lengths must be positive and finite.")
        index, remaining = 0, dash[0]
        for a,b in zip(points,points[1:]):
            dx,dy = b[0]-a[0],b[1]-a[1]
            length = math.hypot(dx,dy)
            position = 0.0
            while position < length - 1e-9:
                step = min(remaining,length-position)
                if index % 2 == 0:
                    p = (a[0]+dx*position/length,a[1]+dy*position/length)
                    q = (a[0]+dx*(position+step)/length,
                         a[1]+dy*(position+step)/length)
                    self.segment(p,q,radius,color)
                position += step
                remaining -= step
                if remaining <= 1e-9:
                    index = (index+1)%len(dash)
                    remaining = dash[index]

    def create_polygon(self, *coords, fill, outline="", width=1):
        """Draw a filled polygon and optional antialiased border."""
        points = list(zip(coords[::2],coords[1::2]))
        if fill:
            self.polygon(points,self.color(fill))
        if outline:
            self.create_line(*coords,*coords[:2],fill=outline,width=width)

    def create_rectangle(self, x0,y0,x1,y1, **style):
        """Draw the rectangular panels used by Riemann sums."""
        self.create_polygon(x0,y0,x1,y0,x1,y1,x0,y1,**style)

    def create_oval(self, x0,y0,x1,y1, fill, outline=""):
        """Draw the circular markers used by the teaching examples."""
        self.disk((x0+x1)/2,(y0+y1)/2,(x1-x0)/2,self.color(fill))

    def create_text(self, *args, **kwargs):
        """Use native Tk font rendering for crisp, readable labels."""
        self.canvas.create_text(*args, **kwargs)

    def finish(self):
        """Average each 3x3 block, encode the RGB image, and show it."""
        colors = [bytes(c) for c in self.colors]
        mixed = {}
        rows = []
        for y in range(self.height):
            if (y+1)*self.scale <= self.min_y or y*self.scale > self.max_y:
                rows.append(self.background_row)
                continue
            start = y*self.scale*self.w
            strips = [self.pixels[start+i*self.w+j:start+(i+1)*self.w:self.scale]
                      for i in range(self.scale) for j in range(self.scale)]
            row = bytearray()
            for block in zip(*strips):
                if block.count(block[0]) == 9:
                    row.extend(colors[block[0]])
                else:
                    if block not in mixed:
                        mixed[block] = bytes((sum(colors[i][c] for i in block)+4)//9
                                             for c in range(3))
                    row.extend(mixed[block])
            rows.append(b"\x00"+row)
        header = struct.pack(">IIBBBBB",self.width,self.height,8,2,0,0,0)
        png = (b"\x89PNG\r\n\x1a\n"+_png_chunk(b"IHDR",header)
               +_png_chunk(b"IDAT",zlib.compress(b"".join(rows),1))
               +_png_chunk(b"IEND",b""))
        image = tk.PhotoImage(master=self.canvas,
                              data=base64.b64encode(png).decode("ascii"),format="png")
        self.canvas._plot_image = image
        item = self.canvas.create_image(0,0,image=image,anchor="nw")
        self.canvas.tag_lower(item)
