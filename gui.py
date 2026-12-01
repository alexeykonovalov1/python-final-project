# CIS-117 Final Project — Numerical Integration Lab
# Tkinter interface scaffold.

import tkinter as tk
from tkinter import ttk


class Window:
    """Main application window."""

    def __init__(self):
        """Create the placeholder window."""
        self.window = tk.Tk()
        self.window.title("Numerical Integration Lab")
        self.window.geometry("720x440")

        ttk.Label(
            self.window,
            text="Numerical Integration Lab",
            font=("Arial", 20, "bold"),
        ).pack(pady=24)
        ttk.Label(
            self.window,
            text="Project scaffold — numerical methods not implemented yet.",
            wraplength=640,
        ).pack(pady=10)

        # TODO: Add function selection, bounds and subdivision/sample inputs.
        # TODO: Add comparison table, plots, history and Gemini controls.

    def run(self):
        """Start the Tkinter event loop."""
        self.window.mainloop()
