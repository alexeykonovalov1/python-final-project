# CIS-117 Final Project — Numerical Integration Lab
# Rounded Tkinter controls used by the desktop interface.

import base64
import math
import struct
import zlib
from functools import lru_cache
import tkinter as tk
from tkinter import ttk
from tkinter import font as tkfont


# Shared cool-blue palette for the entire interface.
BACKGROUND = "#e8eff5"
SURFACE = "#fbfdff"
HEADER = "#d3e0ec"
TEXT = "#172b40"
MUTED = "#526a80"
ACCENT = "#2465a3"
ACCENT_HOVER = "#1b5286"
DARK = "#24496b"
TRACK = "#dbe6ef"
CONTROL = "#e1eaf2"
CONTROL_HOVER = "#cedfeb"
BORDER = "#b8cadb"


def _png_chunk(kind, data):
    """Encode a PNG chunk with its length and checksum."""
    return (struct.pack(">I", len(data)) + kind + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff))


def _coverage(x, y, width, height, radius):
    """Estimate pixel coverage from the signed distance to a rounded edge."""
    dx = abs(x - width / 2) - (width / 2 - radius)
    dy = abs(y - height / 2) - (height / 2 - radius)
    distance = (math.hypot(max(dx, 0), max(dy, 0))
                + min(max(dx, dy), 0) - radius)
    return max(0.0, min(1.0, 0.5 - distance))


@lru_cache(maxsize=64)
def _rounded_png(width, height, radius, fill, outline, border):
    """Create a transparent PNG with antialiased corners and optional outline."""
    radius = max(0, min(radius, width / 2, height / 2))
    border = max(0, min(border, width / 2, height / 2)) if outline else 0
    inner_radius = max(0, radius - border)

    def pixel(x, y):
        """Blend the fill and border according to their subpixel coverage."""
        outer = _coverage(x, y, width, height, radius)
        if outer <= 0:
            return b"\x00\x00\x00\x00"
        if border:
            inner = min(outer, _coverage(x-border, y-border,
                        width-2*border, height-2*border, inner_radius))
            colors = tuple(round((f*inner + o*(outer-inner))/outer)
                           for f, o in zip(fill, outline))
        else:
            colors = fill
        return bytes((*colors, round(255*outer)))

    # The rounded shape is symmetric; build each edge once and repeat
    # the flat center of each row instead of processing every pixel.
    edge = min(width // 2, math.ceil(radius + border) + 2)
    rows = []
    middle = None
    for y in range((height + 1) // 2):
        if y >= math.ceil(radius + border) + 1 and middle is not None:
            rows.append(middle)
            continue
        left = [pixel(x + 0.5, y + 0.5) for x in range(edge)]
        center = pixel(width / 2, y + 0.5) * (width - 2*edge)
        row = b"\x00" + b"".join(left) + center + b"".join(reversed(left))
        if y >= math.ceil(radius + border) + 1:
            middle = row
        rows.append(row)
    rows += rows[:height // 2][::-1]
    header = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + _png_chunk(b"IHDR", header)
            + _png_chunk(b"IDAT", zlib.compress(b"".join(rows)))
            + _png_chunk(b"IEND", b""))


def clear_rounded(canvas):
    """Clear the canvas and release images from the previous drawing."""
    canvas.delete("all")
    canvas._rounded_images = []


def rounded(canvas, x0, y0, x1, y1, radius, **options):
    """Draw a smooth rounded shape using an alpha-blended PNG."""
    x0, y0, x1, y1 = map(round, (x0, y0, x1, y1))
    width, height = x1-x0, y1-y0
    if width <= 0 or height <= 0:
        return
    fill = tuple(value // 257 for value in canvas.winfo_rgb(options["fill"]))
    outline = options.get("outline")
    outline = (tuple(value // 257 for value in canvas.winfo_rgb(outline))
               if outline else None)
    data = _rounded_png(width, height, radius, fill, outline,
                        options.get("width", 1))
    image = tk.PhotoImage(master=canvas, data=base64.b64encode(data).decode("ascii"),
                          format="png")
    if not hasattr(canvas, "_rounded_images"):
        canvas._rounded_images = []
    canvas._rounded_images.append(image)
    return canvas.create_image(x0, y0, image=image, anchor="nw")


class PillButton(tk.Canvas):
    """A rounded button with mouse and keyboard support."""

    def __init__(self, parent, text, command, bg, width=None, height=42,
                 selected=True, radius=None, fill=ACCENT, inactive=CONTROL,
                 outline="", font_size=11, wrap_text=False):
        """Set up a button and its visual states."""
        self.label = text
        self.wrap_text = wrap_text
        self.action = command
        self.selected = selected
        self.enabled = True
        self.hover = False
        self.focused = False
        self.fill = fill
        self.inactive = inactive
        self.outline = outline
        self.radius = height / 2 if radius is None else radius
        self.label_font = tkfont.Font(family="Segoe UI", size=font_size)
        self.fixed_width = width
        super().__init__(parent, bg=bg, width=width or self.label_font.measure(text)+32,
                         height=height, bd=0, highlightthickness=0,
                         takefocus=True, cursor="hand2")
        self.bind("<Configure>", self.redraw)
        self.bind("<Enter>", lambda e: self.set_hover(True))
        self.bind("<Leave>", lambda e: self.set_hover(False))
        self.bind("<Button-1>", lambda e: self.focus_set() if self.enabled else None)
        self.bind("<ButtonRelease-1>", self.click)
        self.bind("<space>", self.activate)
        self.bind("<Return>", self.activate)
        self.bind("<FocusIn>", lambda e: self.set_focus(True))
        self.bind("<FocusOut>", lambda e: self.set_focus(False))

    def redraw(self, event=None):
        """Paint the button using its current state."""
        clear_rounded(self)
        w, h = self.winfo_width(), self.winfo_height()
        if w < 3 or h < 3:
            return
        color = self.fill if self.selected else self.inactive
        if not self.enabled:
            color = CONTROL
        elif self.hover:
            color = ACCENT_HOVER if self.selected else CONTROL_HOVER
        border = DARK if self.focused and self.enabled else self.outline
        rounded(self, 1, 1, w-1, h-1, self.radius,
                fill=color, outline=border, width=1)
        self.create_text(w/2, h/2, text=self.label, font=self.label_font,
                         fill="white" if self.selected and self.enabled else TEXT,
                         width=max(1, w-28) if self.wrap_text else 0)

    def set_hover(self, hover):
        """Update the hover state."""
        self.hover = hover
        self.redraw()

    def set_focus(self, focused):
        """Update the keyboard focus indicator."""
        self.focused = focused
        self.redraw()

    def set_selected(self, selected):
        """Show whether this button is selected."""
        self.selected = selected
        self.redraw()

    def set_enabled(self, enabled):
        """Enable or disable the button."""
        self.enabled = enabled
        self.configure(cursor="hand2" if enabled else "arrow", takefocus=enabled)
        self.redraw()

    def set_text(self, text):
        """Change the displayed label."""
        self.label = text
        if self.fixed_width is None:
            self.configure(width=self.label_font.measure(text)+32)
        self.redraw()

    def click(self, event):
        """Activate only when the mouse is released inside the button."""
        if 0 <= event.x < self.winfo_width() and 0 <= event.y < self.winfo_height():
            self.activate()

    def activate(self, event=None):
        """Run the button callback when enabled."""
        if self.enabled:
            self.action()
        return "break"


class SegmentedNav(tk.Canvas):
    """A single rounded navigation strip with a blue selected segment."""

    def __init__(self, parent, names, command, bg):
        """Create the navigation strip."""
        self.names = names
        self.action = command
        self.selected = 0
        self.label_font = tkfont.Font(family="Segoe UI", size=11)
        self.widths = [self.label_font.measure(name)+46 for name in names]
        super().__init__(parent, bg=bg, width=sum(self.widths), height=40,
                         bd=0, highlightthickness=0, takefocus=True, cursor="hand2")
        self.bind("<Configure>", self.redraw)
        self.bind("<Button-1>", self.click)
        self.bind("<Left>", lambda e: self.select((self.selected-1) % len(self.names)))
        self.bind("<Right>", lambda e: self.select((self.selected+1) % len(self.names)))
        self.bind("<Home>", lambda e: self.select(0))
        self.bind("<End>", lambda e: self.select(len(self.names)-1))
        self.bind("<FocusIn>", self.redraw)
        self.bind("<FocusOut>", self.redraw)

    def redraw(self, event=None):
        """Draw the gray track and selected blue pill."""
        clear_rounded(self)
        h = self.winfo_height()
        w = sum(self.widths)
        if h < 3:
            return
        rounded(self, 0, 0, w, h, h/2, fill=CONTROL,
                outline=DARK if self.focus_get() == self else "")
        x = 0
        for i, (name, width) in enumerate(zip(self.names, self.widths)):
            if i == self.selected:
                rounded(self, x, 0, x+width, h, h/2, fill=ACCENT, outline="")
            self.create_text(x+width/2, h/2, text=name, font=self.label_font,
                             fill="white" if i == self.selected else TEXT)
            x += width

    def click(self, event):
        """Select the segment under the pointer."""
        self.focus_set()
        x = 0
        for i, width in enumerate(self.widths):
            if x <= event.x < x+width:
                self.select(i)
                break
            x += width

    def select(self, index):
        """Switch the displayed page and update the selected segment."""
        self.selected = index
        self.redraw()
        self.action(index)
        return "break"


class RoundedCard(tk.Frame):
    """A rounded background surrounding a normal content frame."""

    def __init__(self, parent, bg, color, padding=16):
        """Build a rounded panel with room for standard Tkinter widgets."""
        super().__init__(parent, bg=bg, bd=0, highlightthickness=0)
        self.color = color
        self.surface = tk.Canvas(self, bg=bg, bd=0, highlightthickness=0)
        self.surface.place(x=0, y=0, relwidth=1, relheight=1)
        self.surface.bind("<Configure>", self.redraw)
        self.content = ttk.Frame(self, style="Card.TFrame")
        pad_x, pad_y = (padding, padding) if isinstance(padding, int) else padding
        self.content.pack(fill="both", expand=True, padx=pad_x, pady=pad_y)
        self.surface.tk.call("lower", self.surface._w)

    def redraw(self, event=None):
        """Resize the rounded background with the panel."""
        clear_rounded(self.surface)
        w, h = self.surface.winfo_width(), self.surface.winfo_height()
        if w > 2 and h > 2:
            rounded(self.surface, 0, 0, w, h, 16, fill=self.color, outline="")


class RoundedProgress(tk.Canvas):
    """A slim rounded progress track with a blue fill."""

    def __init__(self, parent, bg, maximum, width=340):
        """Create the progress indicator."""
        super().__init__(parent, bg=bg, width=width, height=10,
                         bd=0, highlightthickness=0)
        self.maximum = maximum
        self.value = 0
        self.bind("<Configure>", self.redraw)

    def set(self, value):
        """Update progress using the current lesson number."""
        self.value = min(self.maximum, max(0, value))
        self.redraw()

    def redraw(self, event=None):
        """Draw the track and proportional fill."""
        clear_rounded(self)
        w, h = self.winfo_width(), self.winfo_height()
        if w < 2 or h < 2:
            return
        rounded(self, 0, 1, w, h-1, h/2, fill=TRACK, outline="")
        length = w*self.value/self.maximum
        if length > 0:
            rounded(self, 0, 1, length, h-1, h/2, fill=DARK, outline="")


class RoundedSlider(tk.Canvas):
    """A discrete slider with a rounded track and a circular handle."""

    def __init__(self, parent, bg, variable, command):
        """Set up slider drawing and input bindings."""
        super().__init__(parent, bg=bg, height=42, bd=0, highlightthickness=0,
                         takefocus=True, cursor="hand2")
        self.variable = variable
        self.action = command
        self.minimum, self.maximum, self.step = 1, 40, 1
        self.enabled = True
        self.bind("<Configure>", self.redraw)
        self.bind("<Button-1>", self.drag)
        self.bind("<B1-Motion>", self.drag)
        self.bind("<Left>", lambda e: self.adjust(-1))
        self.bind("<Right>", lambda e: self.adjust(1))
        self.bind("<FocusIn>", self.redraw)
        self.bind("<FocusOut>", self.redraw)

    def set_range(self, minimum, maximum, step, value, enabled=True):
        """Set the permitted sample counts without invoking the callback."""
        self.minimum, self.maximum, self.step = minimum, maximum, step
        self.enabled = enabled
        self.variable.set(value)
        self.configure(takefocus=enabled, cursor="hand2" if enabled else "arrow")
        self.redraw()

    def redraw(self, event=None):
        """Paint the track, value label and handle."""
        clear_rounded(self)
        w = self.winfo_width()
        if w < 26:
            return
        start, end, y = 12, w-12, 29
        fraction = ((self.variable.get()-self.minimum)/(self.maximum-self.minimum)
                    if self.maximum > self.minimum else 0)
        x = start+(end-start)*max(0, min(1, fraction))
        rounded(self, start, y-4, end, y+4, 4, fill=TRACK, outline="")
        if x > start:
            rounded(self, start, y-4, x, y+4, 4, fill=ACCENT, outline="")
        rounded(self, x-8, y-8, x+8, y+8, 8,
                fill="white" if self.enabled else CONTROL,
                outline=DARK if self.focus_get() == self else BORDER, width=1)
        self.create_text(max(14, min(w-14, x)), 10, text=str(self.variable.get()),
                         font=("Segoe UI", 10), fill=TEXT)

    def set_value(self, value):
        """Snap to an allowed value and redraw the diagram."""
        if not self.enabled:
            return
        value = self.minimum + round((value-self.minimum)/self.step)*self.step
        value = max(self.minimum, min(self.maximum, value))
        if value != self.variable.get():
            self.variable.set(value)
            self.redraw()
            self.action()

    def drag(self, event):
        """Convert pointer position to an allowed count."""
        if not self.enabled:
            return
        self.focus_set()
        fraction = max(0, min(1, (event.x-12)/max(1, self.winfo_width()-24)))
        self.set_value(self.minimum+fraction*(self.maximum-self.minimum))

    def adjust(self, direction):
        """Change the sample count with the arrow keys."""
        self.set_value(self.variable.get()+direction*self.step)
        return "break"


class RoundedScrollbar(tk.Canvas):
    """A slim vertical scrollbar with a rounded, draggable thumb."""

    def __init__(self, parent, bg, width=14):
        """Create the scrollbar and bind pointer and keyboard controls."""
        super().__init__(parent, bg=bg, width=width, bd=0, highlightthickness=0,
                         takefocus=True)
        self.first, self.last = 0.0, 1.0
        self.command = None
        self.drag_offset = None
        self.hover = False
        self._paint_signature = None
        self._thumb_item = None
        self.bind("<Configure>", self.redraw)
        self.bind("<Enter>", lambda e: self.set_hover(True))
        self.bind("<Leave>", lambda e: self.set_hover(False))
        self.bind("<Button-1>", self.press)
        self.bind("<B1-Motion>", self.drag)
        self.bind("<ButtonRelease-1>", self.release)
        self.bind("<MouseWheel>", self.wheel)
        self.bind("<Button-4>", lambda e: self.scroll(-1, "units"))
        self.bind("<Button-5>", lambda e: self.scroll(1, "units"))
        self.bind("<Up>", lambda e: self.scroll(-1, "units"))
        self.bind("<Down>", lambda e: self.scroll(1, "units"))
        self.bind("<Prior>", lambda e: self.scroll(-1, "pages"))
        self.bind("<Next>", lambda e: self.scroll(1, "pages"))
        self.bind("<Home>", lambda e: self.move_to(0))
        self.bind("<End>", lambda e: self.move_to(1))
        self.bind("<FocusIn>", self.redraw)
        self.bind("<FocusOut>", self.redraw)

    def set(self, first, last):
        """Receive the visible text fractions from Text.yscrollcommand."""
        self.first = max(0.0, min(1.0, float(first)))
        self.last = max(self.first, min(1.0, float(last)))
        self.redraw()

    def geometry_values(self):
        """Map text fractions to a track and a minimum-size thumb."""
        track = max(0, self.winfo_height() - 4)
        fraction = self.last - self.first
        thumb = min(track, max(24, fraction * track))
        travel = track - thumb
        ratio = max(0.0, min(1.0, self.first / (1 - fraction))) if fraction < 1 else 0
        top = 2 + travel * ratio
        return top, thumb, travel

    def redraw(self, event=None):
        """Draw the quiet track and the thumb; omit them when all text fits."""
        if self.last - self.first >= 0.999999 or self.winfo_height() < 6:
            if self._paint_signature is not None:
                clear_rounded(self)
                self._paint_signature = None
                self._thumb_item = None
            return
        h = self.winfo_height()
        top, thumb, _ = self.geometry_values()
        left, right = 3, max(4, self.winfo_width()-3)
        radius = (right-left)/2
        color = ACCENT if self.hover or self.drag_offset is not None else "#8eaac1"
        outline = DARK if self.focus_get() == self else ""
        signature = (h,left,right,round(thumb),color,outline)
        if signature == self._paint_signature and self._thumb_item is not None:
            self.coords(self._thumb_item,left,round(top))
            return
        clear_rounded(self)
        rounded(self, left, 2, right, h-2, radius, fill=TRACK)
        self._thumb_item = rounded(self, left, round(top), right,
                                   round(top)+round(thumb), radius,
                                   fill=color, outline=outline)
        self._paint_signature = signature

    def set_hover(self, hover):
        """Highlight the thumb while the pointer is over the scrollbar."""
        self.hover = hover
        self.redraw()

    def scroll(self, amount, units):
        """Forward wheel, keyboard and page clicks to the text widget."""
        if self.command is not None:
            self.command("scroll", amount, units)
        return "break"

    def move_to(self, fraction):
        """Move the text view to the requested scroll fraction."""
        if self.command is not None:
            self.command("moveto", max(0.0, min(1.0, fraction)))
        return "break"

    def press(self, event):
        """Start dragging the thumb or page toward the click."""
        if self.last - self.first >= 0.999999:
            return
        self.focus_set()
        top, thumb, _ = self.geometry_values()
        if top <= event.y <= top + thumb:
            self.drag_offset = event.y - top
            self.redraw()
        else:
            self.scroll(-1 if event.y < top else 1, "pages")

    def drag(self, event):
        """Convert thumb movement into the corresponding text position."""
        if self.drag_offset is None:
            return
        _, _, travel = self.geometry_values()
        if travel > 0:
            ratio = (event.y - 2 - self.drag_offset) / travel
            ratio = max(0.0, min(1.0, ratio))
            self.move_to(ratio * (1 - (self.last - self.first)))

    def release(self, event):
        """Finish a scrollbar drag."""
        self.drag_offset = None
        self.redraw()

    def wheel(self, event):
        """Scroll text using the mouse wheel over the scrollbar."""
        if event.delta:
            steps = max(1, abs(event.delta) // 120)
            return self.scroll(-steps * 3 if event.delta > 0 else steps * 3, "units")
        return "break"
