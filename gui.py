# CIS-117 Final Project — Numerical Integration Lab
# Tkinter learning, experiment, quiz and history screens.

import tkinter as tk
from tkinter import ttk
from lessons import LESSONS, PART_ONE, PART_TWO, get_lesson
from lesson_diagrams import draw_lesson, diagram_controls, diagram_legend
from quiz import DEMO_QUESTIONS, grade_quiz
from ui_widgets import (PillButton, SegmentedNav, RoundedCard, RoundedProgress,
                        RoundedSlider, RoundedScrollbar, BACKGROUND, SURFACE,
                        HEADER, TEXT, MUTED, ACCENT, ACCENT_HOVER, DARK,
                        TRACK, CONTROL, CONTROL_HOVER, BORDER)


BG = BACKGROUND
CARD = SURFACE
NAV = HEADER
INK = TEXT
BLUE = ACCENT
HOVER = ACCENT_HOVER


class Window:
    """Main application window."""

    def __init__(self):
        """Create the window, theme and four tabs."""
        self.window = tk.Tk()
        self.window.title("Numerical Integration Lab")
        self.window.geometry("1100x780")
        self.window.minsize(860, 690)
        self.window.configure(bg=BG)
        self.configure_styles()

        header = ttk.Frame(self.window, style="Header.TFrame", padding=(28, 14))
        header.pack(fill="x")
        ttk.Label(header, text="Numerical Integration Lab",
                  style="Brand.TLabel").pack(side="left")
        ttk.Label(header, text="CIS-117  /  Fall 2026",
                  style="Header.TLabel").pack(side="right")

        navigation = ttk.Frame(self.window, style="Page.TFrame")
        navigation.pack(fill="x", padx=28, pady=(16, 10))
        self.nav = SegmentedNav(navigation, ["Learn", "Experiment", "Quiz", "History"],
                                self.show_page, BG)
        self.nav.pack(anchor="w")
        self.tabs = ttk.Frame(self.window, style="Page.TFrame")
        self.tabs.pack(fill="both", expand=True, padx=28, pady=(0, 24))
        self.tabs.rowconfigure(0, weight=1)
        self.tabs.columnconfigure(0, weight=1)
        self.learn_tab = ttk.Frame(self.tabs, style="Page.TFrame")
        self.experiment_tab = ttk.Frame(self.tabs, style="Page.TFrame")
        self.quiz_tab = ttk.Frame(self.tabs, style="Page.TFrame")
        self.history_tab = ttk.Frame(self.tabs, style="Page.TFrame")
        self.pages = [self.learn_tab, self.experiment_tab, self.quiz_tab, self.history_tab]
        for page in self.pages:
            page.grid(row=0, column=0, sticky="nsew")
        self.show_page(0)

        self.build_learn_tab()
        self.build_experiment_tab()
        self.build_quiz_tab()
        self.build_history_tab()

    def show_page(self, index):
        """Raise the selected application page."""
        for i, page in enumerate(self.pages):
            if i == index:
                page.grid()
            else:
                page.grid_remove()

    def configure_styles(self):
        """Set the shared colors, fonts and widget styles."""
        style = ttk.Style(self.window)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 11), foreground=INK,
                        background=BG)
        style.configure("Page.TFrame", background=BG)
        style.configure("Card.TFrame", background=CARD)
        style.configure("Header.TFrame", background=NAV)
        style.configure("Brand.TLabel", background=NAV,
                        font=("Segoe UI", 17, "bold"), foreground=INK)
        style.configure("Header.TLabel", background=NAV, foreground=INK)
        style.configure("Title.TLabel", background=BG,
                        font=("Segoe UI", 21, "bold"), foreground=INK)
        style.configure("Muted.TLabel", background=BG, foreground=MUTED)
        style.configure("Card.TLabel", background=CARD, foreground=INK)
        style.configure("CardMuted.TLabel", background=CARD, foreground=MUTED)
        style.configure("CardTitle.TLabel", background=CARD, foreground=INK,
                        font=("Segoe UI", 16, "bold"))
        style.configure("Question.TLabel", background=CARD, foreground=INK,
                        font=("Segoe UI", 19, "bold"))
        style.configure("Correct.TLabel", background=CARD, foreground="#176344")
        style.configure("Incorrect.TLabel", background=CARD, foreground="#9c3838")
        style.configure("Primary.TButton", background=BLUE, foreground=CARD,
                        borderwidth=0, padding=(20, 11), font=("Segoe UI", 11, "bold"))
        style.map("Primary.TButton",
                  background=[("disabled", BORDER), ("pressed", DARK), ("active", HOVER)],
                  foreground=[("disabled", MUTED), ("!disabled", CARD)])
        style.configure("Secondary.TButton", background=CONTROL, foreground=BLUE,
                        borderwidth=0, padding=(15, 10))
        style.map("Secondary.TButton",
                  background=[("disabled", BG), ("active", NAV)],
                  foreground=[("disabled", MUTED)])
        style.configure("Answer.TRadiobutton", background="#f1f6fa",
                        foreground=INK, padding=(14, 11), font=("Segoe UI", 12))
        style.map("Answer.TRadiobutton",
                  background=[("selected", CONTROL_HOVER), ("active", CONTROL)])
        style.configure("App.TNotebook", background=BG, borderwidth=0,
                        tabmargins=(0, 0, 0, 10))
        style.configure("App.TNotebook.Tab", background=TRACK, foreground=MUTED,
                        padding=(25, 11), font=("Segoe UI", 11, "bold"), borderwidth=0)
        style.map("App.TNotebook.Tab",
                  background=[("selected", BLUE), ("active", NAV)],
                  foreground=[("selected", CARD), ("active", INK)])
        style.configure("TCombobox", fieldbackground=CARD, padding=7,
                        selectbackground=CARD, selectforeground=INK)
        style.map("TCombobox", fieldbackground=[("readonly", CARD)],
                  foreground=[("readonly", INK)])
        style.configure("Horizontal.TProgressbar", background=BLUE,
                        troughcolor=TRACK, borderwidth=0, thickness=5)

    def make_card(self, parent, padding=22):
        """Create a white panel with consistent internal spacing."""
        return ttk.Frame(parent, style="Card.TFrame", padding=padding)

    def build_learn_tab(self):
        """Build the lesson selector, diagram and scrollable reading card."""
        ttk.Label(self.learn_tab, text="Learn numerical integration",
                  style="Title.TLabel").pack(anchor="w", pady=(4, 8))
        parts = ttk.Frame(self.learn_tab, style="Page.TFrame")
        parts.pack(fill="x", pady=(0, 12))
        self.techniques_button = PillButton(parts, "Part I: Techniques",
                    lambda: self.jump_to_part(PART_ONE), BG, height=32, fill=DARK)
        self.techniques_button.pack(side="left", padx=(0, 8))
        self.limitations_button = PillButton(parts, "Part II: Limitations and exceptions",
                    lambda: self.jump_to_part(PART_TWO), BG, height=32, fill=DARK,
                    selected=False)
        self.limitations_button.pack(side="left")

        selector_card = RoundedCard(self.learn_tab, BG, CARD, padding=(18, 12))
        selector_card.pack(fill="x", pady=(0, 12))
        top = selector_card.content
        self.part_heading = ttk.Label(top, style="CardMuted.TLabel")
        self.part_heading.pack(anchor="w")
        self.method = tk.StringVar(value=next(iter(LESSONS)))
        self.lesson_selector = PillButton(top, self.method.get()+"   ▾",
                    self.open_lesson_menu, CARD, width=430, height=36, radius=18,
                    selected=False, inactive="#f1f6fa", outline=BORDER)
        self.lesson_selector.pack(anchor="w", pady=(5, 0))
        self.lesson_menu = tk.Menu(self.lesson_selector, tearoff=False,
                                   bg=CARD, fg=INK, activebackground=CONTROL_HOVER,
                                   activeforeground=INK, font=("Segoe UI", 11),
                                   borderwidth=1, relief="flat")
        for name in LESSONS:
            self.lesson_menu.add_command(label=name,
                         command=lambda name=name: self.select_lesson(name))

        content = ttk.Frame(self.learn_tab, style="Page.TFrame")
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=1, minsize=320)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        reading_card = RoundedCard(content, BG, CARD, padding=16)
        reading_card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        reading = reading_card.content
        ttk.Label(reading, text="Explanation", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 8))
        text_frame = ttk.Frame(reading, style="Card.TFrame")
        text_frame.pack(fill="both", expand=True)
        scrollbar = RoundedScrollbar(text_frame, CARD)
        scrollbar.pack(side="right", fill="y", padx=(5, 0))
        self.lesson_text = tk.Text(text_frame, wrap="word", font=("Segoe UI", 11),
                                   bg=CARD, fg=INK, relief="flat", borderwidth=0,
                                   padx=2, pady=2, width=28, height=6,
                                   yscrollcommand=scrollbar.set)
        self.lesson_text.pack(side="left", fill="both", expand=True)
        scrollbar.command = self.lesson_text.yview
        self.lesson_text.tag_configure("heading", font=("Segoe UI", 12, "bold"),
                                       foreground=BLUE, spacing1=9, spacing3=4)
        self.lesson_text.tag_configure("body", spacing3=6)

        diagram_card = RoundedCard(content, BG, CARD, padding=14)
        diagram_card.grid(row=0, column=1, sticky="nsew")
        diagram = diagram_card.content
        diagram.columnconfigure(0, weight=1)
        diagram.rowconfigure(1, weight=1)
        ttk.Label(diagram, text="Interactive example", style="CardTitle.TLabel").grid(
            row=0, column=0, sticky="w")
        self.lesson_canvas = tk.Canvas(diagram, width=360, height=242, bg=CARD,
                                       highlightthickness=0)
        self.lesson_canvas.grid(row=1, column=0, sticky="nsew", pady=(8, 4))
        self.lesson_canvas.bind("<Configure>", self.schedule_plot_resize)
        self.plot_resize_job = None
        legend = ttk.Frame(diagram, style="Card.TFrame")
        legend.grid(row=2, column=0, sticky="ew", pady=(0, 12))
        legend.columnconfigure(0, weight=1)
        self.curve_legend = tk.Label(legend, bg=CARD, fg="#2563eb",
                                     font=("Segoe UI", 11, "bold"), anchor="w")
        self.curve_legend.grid(row=0, column=0, sticky="w")
        self.approx_legend = tk.Label(legend, bg=CARD, fg="#ad6414",
                                      font=("Segoe UI", 11, "bold"), anchor="w")
        self.approx_legend.grid(row=1, column=0, sticky="w")
        self.n_legend = tk.Label(legend, bg=TRACK, fg=DARK, padx=10, pady=4,
                                 font=("Segoe UI", 11, "bold"))
        self.n_legend.grid(row=0, column=1, rowspan=2, sticky="e", padx=(8, 0))
        self.count_label = ttk.Label(diagram, style="CardMuted.TLabel")
        self.count_label.grid(row=3, column=0, sticky="w")
        self.diagram_count = tk.IntVar(value=2)
        self.count_slider = RoundedSlider(diagram, CARD, self.diagram_count,
                                          self.refresh_diagram)
        self.count_slider.grid(row=4, column=0, sticky="ew")
        self.diagram_tip = ttk.Label(diagram, style="CardMuted.TLabel",
                                     wraplength=395, justify="left")
        self.diagram_tip.grid(row=5, column=0, sticky="ew", pady=(6, 0))

        navigation = ttk.Frame(self.learn_tab, style="Page.TFrame")
        navigation.pack(fill="x", pady=(12, 0))
        self.previous_lesson = PillButton(navigation, "← Previous",
                            lambda: self.move_lesson(-1), BG, width=150, height=42)
        self.previous_lesson.pack(side="left")
        progress = ttk.Frame(navigation, style="Page.TFrame")
        progress.pack(side="left", expand=True, padx=20)
        self.lesson_progress = ttk.Label(progress, style="Muted.TLabel")
        self.lesson_progress.pack()
        self.lesson_bar = RoundedProgress(progress, BG, len(LESSONS))
        self.lesson_bar.pack(pady=(5, 0))
        self.next_lesson = PillButton(navigation, "Next →",
                            lambda: self.move_lesson(1), BG, width=150, height=42)
        self.next_lesson.pack(side="right")
        self.show_lesson()

    def open_lesson_menu(self):
        """Open the lesson list below the selector."""
        x = self.lesson_selector.winfo_rootx()
        y = self.lesson_selector.winfo_rooty()+self.lesson_selector.winfo_height()
        try:
            self.lesson_menu.tk_popup(x, y)
        finally:
            self.lesson_menu.grab_release()

    def select_lesson(self, name):
        """Show a lesson chosen from the list."""
        self.method.set(name)
        self.show_lesson()

    def jump_to_part(self, part):
        """Open the first lesson of the selected curriculum part."""
        self.method.set(next(name for name, lesson in LESSONS.items()
                             if lesson["part"] == part))
        self.show_lesson()

    def move_lesson(self, step):
        """Navigate to the previous or next lesson."""
        topics = list(LESSONS)
        index = topics.index(self.method.get()) + step
        if 0 <= index < len(topics):
            self.method.set(topics[index])
            self.show_lesson()

    def show_lesson(self, event=None):
        """Refresh the diagram, lesson text and navigation."""
        lesson = get_lesson(self.method.get())
        self.part_heading.config(text=lesson["part"])
        self.techniques_button.set_selected(lesson["part"] == PART_ONE)
        self.limitations_button.set_selected(lesson["part"] == PART_TWO)
        self.lesson_selector.set_text(self.method.get()+"   ▾")
        topic = lesson["plot"]
        minimum, maximum, step, initial, label = diagram_controls(topic)
        self.count_slider.set_range(minimum, maximum, step, initial, enabled=topic != "curve")
        self.count_label.config(text=label)
        self.refresh_diagram()
        self.lesson_text.config(state="normal")
        self.lesson_text.delete("1.0", "end")
        for title, text in lesson["sections"]:
            self.lesson_text.insert("end", title + "\n", "heading")
            self.lesson_text.insert("end", text + "\n\n", "body")
        self.lesson_text.config(state="disabled")
        self.lesson_text.yview_moveto(0)
        index = list(LESSONS).index(self.method.get())
        part_topics = [name for name, data in LESSONS.items()
                       if data["part"] == lesson["part"]]
        part_index = part_topics.index(self.method.get()) + 1
        self.lesson_progress.config(
            text=f"Part lesson {part_index}/{len(part_topics)} | Overall {index + 1}/{len(LESSONS)}")
        self.lesson_bar.set(index + 1)
        self.previous_lesson.set_enabled(index != 0)
        self.next_lesson.set_enabled(index != len(LESSONS) - 1)

    def schedule_plot_resize(self, event=None):
        """Debounce graph redraws while the window is being resized."""
        if self.plot_resize_job is not None:
            self.window.after_cancel(self.plot_resize_job)
        self.plot_resize_job = self.window.after(80, self.redraw_resized_plot)

    def redraw_resized_plot(self):
        """Render the diagram once its new size has settled."""
        self.plot_resize_job = None
        self.refresh_diagram()

    def refresh_diagram(self, value=None):
        """Update the current diagram and conceptual feedback."""
        topic = get_lesson(self.method.get())["plot"]
        minimum, maximum, step, initial, _ = diagram_controls(topic)
        n = self.diagram_count.get()
        if not minimum <= n <= maximum or (n - minimum) % step:
            n = initial
        draw_lesson(self.lesson_canvas, topic, n)
        curve_label, approximation, count = diagram_legend(topic, n)
        self.curve_legend.config(text="━  " + curve_label)
        self.approx_legend.config(text="■  " + approximation,
                                  fg="#2465a3" if topic == "curve" else "#ad6414")
        self.n_legend.config(text=count)
        if count:
            self.n_legend.grid()
        else:
            self.n_legend.grid_remove()
        tips = {
            "curve": "The function and integration interval stay fixed.",
            "left": "Increase n: thinner rectangles reduce underestimation for this increasing curve.",
            "right": "Increase n: thinner rectangles reduce overestimation for this increasing curve.",
            "midpoint": "Increase n: midpoint rectangles fit this convex curve more closely.",
            "trapezoid": "Increase n: shorter chords fit this convex curve more closely.",
            "simpson_smooth": "The quadratic panels match x² for every allowed even n.",
            "turning": "The curve rises and falls. Equal left and right sums need not be exact.",
            "curvature": "The midpoint errors can cancel when curvature changes sign.",
            "oscillation": "Try n = 4 or 8, then n = 5: a grid can miss peaks entirely.",
            "monte": "Reveal more sample points. Typical statistical error decreases, but any one estimate can get worse.",
        }
        if topic == "simpson":
            tip = ("The corner is a panel boundary. Simpson and trapezoidal are both exact here."
                   if n % 4 == 0 else
                   "A Simpson panel straddles the corner. Trapezoidal is exact here, Simpson is not.")
        else:
            tip = tips[topic]
        self.diagram_tip.config(text=tip)

    def build_experiment_tab(self):
        """Show the current status of the numerical calculator."""
        ttk.Label(self.experiment_tab, text="Experiment", style="Title.TLabel").pack(anchor="w", pady=(4, 12))
        card = self.make_card(self.experiment_tab, padding=28)
        card.pack(fill="x", pady=8)
        ttk.Label(card, text="Numerical integration calculator",
                  style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(card, text="The calculator is not implemented yet. This section will compare numerical methods.",
                  style="CardMuted.TLabel", wraplength=650).pack(anchor="w", pady=(10, 20))
        ttk.Separator(card).pack(fill="x", pady=(0, 14))
        for label in ("Function and interval", "Integration method and subdivisions", "Approximation and error"):
            ttk.Label(card, text=label, style="Card.TLabel").pack(anchor="w", pady=6)

    def build_quiz_tab(self):
        """Display the existing quiz question in a centered card."""
        bar = ttk.Frame(self.quiz_tab, style="Header.TFrame", padding=(18, 10))
        bar.pack(fill="x")
        ttk.Label(bar, text="Quiz: Numerical Integration", style="Header.TLabel").pack(side="left")
        ttk.Label(bar, text="Offline demo", style="Header.TLabel").pack(side="right")

        center = ttk.Frame(self.quiz_tab, style="Page.TFrame")
        center.pack(fill="both", expand=True)
        card = self.make_card(center, padding=(32, 22))
        card.pack(expand=True, padx=20, pady=12)
        self.question = DEMO_QUESTIONS[0]
        ttk.Label(card, text="Question 1 of 1", style="CardMuted.TLabel").pack(pady=(0, 12))
        ttk.Label(card, text=self.question["question"], style="Question.TLabel",
                  wraplength=570, justify="center").pack(fill="x", pady=(0, 18))
        self.answer = tk.IntVar(value=-1)
        for index, option in enumerate(self.question["options"]):
            ttk.Radiobutton(card, text=option, variable=self.answer, value=index,
                            style="Answer.TRadiobutton").pack(fill="x", pady=3)
        self.feedback = ttk.Label(card, style="CardMuted.TLabel",
                                  wraplength=570, justify="left")
        self.feedback.pack(fill="x", pady=(10, 8))
        buttons = ttk.Frame(card, style="Card.TFrame")
        buttons.pack(fill="x", pady=(4, 0))
        ttk.Button(buttons, text="Reset", style="Secondary.TButton",
                   command=self.reset_quiz).pack(side="left")
        ttk.Button(buttons, text="Check answer →", style="Primary.TButton",
                   command=self.check_answer).pack(side="right")

    def check_answer(self):
        """Grade the selected answer and explain the result."""
        if self.answer.get() == -1:
            self.feedback.config(text="Choose an answer first.", style="CardMuted.TLabel")
            return
        score, total = grade_quiz([self.question], [self.answer.get()])
        verdict = "Correct!" if score else "Incorrect."
        correct = self.question["options"][self.question["correct_index"]]
        self.feedback.config(text=f"{verdict} Score: {score}/{total}. Correct answer: {correct}. "
                                  + self.question["explanation"],
                             style="Correct.TLabel" if score else "Incorrect.TLabel")

    def reset_quiz(self):
        """Clear the selected answer and feedback."""
        self.answer.set(-1)
        self.feedback.config(text="", style="CardMuted.TLabel")

    def build_history_tab(self):
        """Show the current status of saved quiz and experiment results."""
        ttk.Label(self.history_tab, text="History", style="Title.TLabel").pack(anchor="w", pady=(4, 12))
        card = self.make_card(self.history_tab, padding=28)
        card.pack(fill="x", pady=8)
        ttk.Label(card, text="Saved results", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(card, text="No saved results yet. SQLite storage is not connected.",
                  style="CardMuted.TLabel", wraplength=650).pack(anchor="w", pady=(10, 20))
        ttk.Separator(card).pack(fill="x", pady=(0, 14))
        ttk.Label(card, text="Demo quiz attempts are not saved.",
                  style="Card.TLabel").pack(anchor="w")

    def run(self):
        """Start the Tkinter event loop."""
        self.window.mainloop()
