# CIS-117 Final Project - Numerical Integration Lab
# Shared rounded tables and input controls.
# I used ChatGPT to help implement custom list and table displays, dropdowns, and input controls beyond the course material.

import tkinter as tk
from tkinter import ttk, font as tkfont
from ui.ui_widgets import (PillButton, RoundedScrollbar, rounded, clear_rounded,
                        SURFACE, TEXT, MUTED, ACCENT, CONTROL, TRACK, BORDER)


class RoundedChoice(PillButton):
    """A rounded dropdown with the same menu behavior as Learn."""

    def __init__(self, parent, variable, choices, width=150):
        """Display the selected value and build its menu."""
        self.variable = variable
        super().__init__(parent, variable.get() + "   ▾", self.open_menu,
                         SURFACE, width=width, height=38, selected=False,
                         inactive=CONTROL)
        self.menu = tk.Menu(self, tearoff=False, bg=SURFACE, fg=TEXT,
                            activebackground=TRACK, activeforeground=TEXT,
                            font=("Segoe UI", 11), borderwidth=1, relief="flat")
        for choice in choices:
            self.menu.add_command(label=choice,
                                  command=lambda value=choice: self.choose(value))

    def choose(self, value):
        """Update the control and its bound variable."""
        self.variable.set(value)
        self.set_text(value + "   ▾")

    def open_menu(self):
        """Open the catalog below the rounded control."""
        try:
            self.menu.tk_popup(self.winfo_rootx(),
                               self.winfo_rooty() + self.winfo_height())
        finally:
            self.menu.grab_release()


class RoundedEntry(tk.Canvas):
    """A borderless text input inside a rounded, themed field."""

    def __init__(self, parent, variable, width=110):
        """Keep native text editing inside a custom rounded surface."""
        super().__init__(parent, width=width, height=38, bg=SURFACE,
                         highlightthickness=0, bd=0)
        self.entry = tk.Entry(self, textvariable=variable, bg=CONTROL, fg=TEXT,
                              insertbackground=TEXT, relief="flat", bd=0,
                              highlightthickness=0, font=("Segoe UI", 11),
                              selectbackground=ACCENT, selectforeground="white")
        self.entry.place(x=13, rely=.5, relwidth=1, width=-26, anchor="w")
        self.bind("<Configure>", self.redraw)
        self.bind("<Button-1>", lambda event: self.entry.focus_set())
        self.entry.bind("<FocusIn>", self.redraw)
        self.entry.bind("<FocusOut>", self.redraw)

    def redraw(self, event=None):
        """Redraw the field and focus indicator."""
        clear_rounded(self)
        w, h = self.winfo_width(), self.winfo_height()
        if w > 2 and h > 2:
            rounded(self, 1, 1, w-1, h-1, 14, fill=CONTROL,
                    outline=ACCENT if self.focus_get() == self.entry else "")


class RoundedTable(ttk.Frame):
    """A compact table with rounded rows, fixed headings and optional selection."""

    def __init__(self, parent, columns, weights, visible_rows=6,
                 alignments=None, on_select=None, row_height=32, font_size=10):
        """Create a fixed header, scrollable rows and accessible keyboard controls."""
        super().__init__(parent, style="Card.TFrame")
        self.columns = columns
        self.weights = weights
        self.alignments = alignments or ["w"] * len(columns)
        self.on_select = on_select
        self.row_height = row_height
        self.visible_rows = visible_rows
        self.rows = []
        self.highlights = set()
        self.selected = None
        self.hovered = None
        self._scroll_region = None
        self._row_items = {}
        self._row_images = {}
        self.body_font = tkfont.Font(family="Segoe UI", size=font_size)
        self.header_font = tkfont.Font(family="Segoe UI", size=font_size, weight="bold")
        self.header = tk.Canvas(self, bg=SURFACE, height=32, width=1,
                                bd=0, highlightthickness=0)
        self.header.grid(row=0, column=0, sticky="ew")
        self.body = tk.Canvas(self, bg=SURFACE, height=row_height*visible_rows,
                              width=1, bd=0, highlightthickness=0,
                              takefocus=bool(on_select), yscrollincrement=row_height)
        self.body.grid(row=1, column=0, sticky="nsew")
        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=1)
        if on_select:
            scroll = RoundedScrollbar(self, SURFACE, width=18)
            scroll.grid(row=1, column=1, sticky="ns", padx=(3,0))
            self.scrollbar = scroll
            scroll.command = self.body.yview
            self.body.config(yscrollcommand=scroll.set, cursor="hand2")
            self.body.bind("<Button-1>", self.click)
            self.body.bind("<Motion>", self.hover)
            self.body.bind("<Leave>", self.leave)
            self.body.bind("<Up>", lambda event: self.move(-1))
            self.body.bind("<Down>", lambda event: self.move(1))
            self.body.bind("<MouseWheel>", self.wheel)
            self.body.bind("<Button-4>", lambda event: self.body.yview_scroll(-1,"units"))
            self.body.bind("<Button-5>", lambda event: self.body.yview_scroll(1,"units"))
        self.header.bind("<Configure>", self.draw_header)
        self.body.bind("<Configure>", self.draw_rows)

    def set_rows(self, rows, highlights=()):
        """Replace the records with (key, values) pairs."""
        self.rows = list(rows)
        self.highlights = set(highlights)
        self.selected = None
        self.hovered = None
        self.draw_rows()
        self.body.yview_moveto(0)

    def cell_positions(self, width):
        """Return proportional column boundaries."""
        total = sum(self.weights)
        positions = [0]
        for weight in self.weights:
            positions.append(positions[-1] + width*weight/total)
        return positions

    def fit(self, value, width, font):
        """Truncate a cell only when its available width is insufficient."""
        text = str(value)
        if font.measure(text) <= width:
            return text
        while text and font.measure(text + "…") > width:
            text = text[:-1]
        return text + "…" if text else ""

    def draw_cells(self, canvas, values, y, font, color):
        """Draw text aligned consistently with column headings."""
        positions = self.cell_positions(canvas.winfo_width())
        items = []
        for i, value in enumerate(values):
            left, right = positions[i:i+2]
            anchor = self.alignments[i]
            x = right-9 if anchor == "e" else left+9
            items.append(canvas.create_text(x,y,anchor=anchor,
                               text=self.fit(value,max(1,right-left-18),font),
                               font=font,fill=color))
        return items

    def draw_header(self, event=None):
        """Draw a single rounded header instead of native borders."""
        clear_rounded(self.header)
        w = self.header.winfo_width()
        if w > 2:
            rounded(self.header,0,1,w,30,10,fill=TRACK)
            self.draw_cells(self.header,self.columns,15,self.header_font,MUTED)

    def draw_rows(self, event=None):
        """Paint separated rounded rows and selection/accuracy highlights."""
        clear_rounded(self.body)
        self._row_items = {}
        self._row_images = {}
        w = self.body.winfo_width()
        height = max(self.body.winfo_height(),len(self.rows)*self.row_height)
        region = (0,0,w,height)
        if region != self._scroll_region:
            self._scroll_region = region
            self.body.config(scrollregion=region)
        if w < 3:
            return
        if not self.rows:
            self.body.create_text(10,18,anchor="w",text="No results yet",
                                  fill=MUTED,font=self.body_font)
        # Build the canvas once per data/size change. Native canvas scrolling
        # moves existing items without regenerating PNGs or measuring text.
        for i,(key,values) in enumerate(self.rows):
            y = i*self.row_height
            color = self.row_color(key,i)
            image = self.row_image(color,w)
            background = self.body.create_image(0,y+2,image=image,anchor="nw")
            self.body.tag_lower(background)
            cells = self.draw_cells(self.body,values,y+self.row_height/2,self.body_font,
                                    "white" if key == self.selected else TEXT)
            self._row_items[key] = (i,background,cells)

    def row_color(self,key,index):
        """Return the background color for a row's current state."""
        if key == self.selected:
            return ACCENT
        if key in self.highlights:
            return "#dceee7"
        if key == self.hovered:
            return TRACK
        return "#f0f5f9" if index%2==0 else SURFACE

    def row_image(self,color,width):
        """Reuse one antialiased row image per color at the current width."""
        if color not in self._row_images:
            item = rounded(self.body,0,0,width,self.row_height-4,9,fill=color)
            self._row_images[color] = self.body._rounded_images[-1]
            self.body.delete(item)
        return self._row_images[color]

    def update_row(self,key):
        """Change only the affected row, preserving its geometry and text."""
        if key not in self._row_items:
            return
        index,background,cells = self._row_items[key]
        self.body.itemconfigure(background,image=self.row_image(
            self.row_color(key,index),self.body.winfo_width()))
        for item in cells:
            self.body.itemconfigure(item,fill="white" if key == self.selected else TEXT)

    def key_at(self, event):
        """Find the record under the pointer."""
        i = int(self.body.canvasy(event.y)//self.row_height)
        return self.rows[i][0] if 0<=i<len(self.rows) else None

    def click(self, event):
        """Select a record and open its details."""
        self.body.focus_set()
        key = self.key_at(event)
        if key is not None:
            self.select(key)

    def hover(self, event):
        """Highlight the row under the pointer."""
        key = self.key_at(event)
        if key != self.hovered:
            previous = self.hovered
            self.hovered = key
            self.update_row(previous)
            self.update_row(key)

    def leave(self, event):
        """Remove hover highlighting when the pointer leaves."""
        if self.hovered is not None:
            previous = self.hovered
            self.hovered = None
            self.update_row(previous)

    def select(self, key):
        """Select a row and notify the parent screen."""
        previous = self.selected
        self.selected = key
        self.update_row(previous)
        self.update_row(key)
        if self.on_select:
            self.on_select(key)

    def move(self, direction):
        """Navigate records with the arrow keys and keep selection visible."""
        keys = [key for key,_ in self.rows]
        if not keys:
            return "break"
        index = keys.index(self.selected) if self.selected in keys else -1
        index = max(0,min(len(keys)-1,index+direction))
        self.select(keys[index])
        y = index*self.row_height
        top = self.body.canvasy(0)
        h = self.body.winfo_height()
        total = max(h,len(keys)*self.row_height)
        if y < top:
            self.body.yview_moveto(y/total)
        elif y+self.row_height > top+h:
            self.body.yview_moveto((y+self.row_height-h)/total)
        return "break"

    def wheel(self, event):
        """Scroll through history with the mouse wheel."""
        if event.delta:
            steps = max(1,abs(event.delta)//120)
            self.body.yview_scroll((-1 if event.delta>0 else 1)*steps,"units")
        return "break"
