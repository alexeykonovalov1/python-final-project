# CIS-117 Final Project — Numerical Integration Lab
# Rounded Tkinter controls used by the desktop interface.

import tkinter as tk
from tkinter import ttk
from tkinter import font as tkfont


ACCENT = "#087eae"
TRACK = "#d1dce3"
DARK = "#143e59"
TEXT = "#132638"


def rounded(canvas, x0, y0, x1, y1, radius, **options):
    """Draw a rounded rectangle on a Tkinter canvas."""
    r = max(0, min(radius, (x1 - x0) / 2, (y1 - y0) / 2))
    points = (x0+r, y0, x1-r, y0, x1, y0, x1, y0+r,
              x1, y1-r, x1, y1, x1-r, y1, x0+r, y1,
              x0, y1, x0, y1-r, x0, y0+r, x0, y0)
    return canvas.create_polygon(points, smooth=True, splinesteps=24, **options)


class PillButton(tk.Canvas):
    """A rounded button with mouse and keyboard support."""

    def __init__(self, parent, text, command, bg, width=None, height=42,
                 selected=True, radius=None, fill=ACCENT, inactive="#dce3e8",
                 outline="", font_size=11):
        """Set up a button and its visual states."""
        self.label = text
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
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        if w < 3 or h < 3:
            return
        color = self.fill if self.selected else self.inactive
        if not self.enabled:
            color = "#dce3e8"
        elif self.hover:
            color = "#126a90" if self.selected else "#cbd7df"
        border = DARK if self.focused and self.enabled else self.outline
        rounded(self, 1, 1, w-1, h-1, self.radius,
                fill=color, outline=border, width=1)
        self.create_text(w/2, h/2, text=self.label, font=self.label_font,
                         fill="white" if self.selected and self.enabled else TEXT)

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
        self.delete("all")
        h = self.winfo_height()
        w = sum(self.widths)
        if h < 3:
            return
        rounded(self, 0, 0, w, h, h/2, fill="#dce2e6",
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
        self.content.pack(fill="both", expand=True, padx=padding, pady=padding)
        self.surface.tk.call("lower", self.surface._w)

    def redraw(self, event=None):
        """Resize the rounded background with the panel."""
        self.surface.delete("all")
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
        self.delete("all")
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
        self.delete("all")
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
        self.create_oval(x-8, y-8, x+8, y+8,
                         fill="white" if self.enabled else "#e7edf0",
                         outline=DARK if self.focus_get() == self else "#a7b9c6", width=1)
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
