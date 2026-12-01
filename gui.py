# CIS-117 Final Project — Numerical Integration Lab
# Tkinter learning, experiment, quiz and history screens.

import tkinter as tk
from tkinter import ttk
from lessons import LESSONS, PART_ONE, PART_TWO, get_lesson
from lesson_diagrams import draw_lesson, diagram_controls
from quiz import DEMO_QUESTIONS, grade_quiz


class Window:
    """Main application window."""

    def __init__(self):
        """Create the window and its four modes."""
        self.window = tk.Tk()
        self.window.title("Numerical Integration Lab")
        self.window.geometry("880x780")
        self.window.minsize(680, 550)
        ttk.Label(self.window, text="Numerical Integration Lab",
                  font=("Arial", 20, "bold")).pack(pady=16)

        self.tabs = ttk.Notebook(self.window)
        self.tabs.pack(fill="both", expand=True, padx=16, pady=12)
        self.learn_tab = ttk.Frame(self.tabs, padding=20)
        self.experiment_tab = ttk.Frame(self.tabs, padding=20)
        self.quiz_tab = ttk.Frame(self.tabs, padding=20)
        self.history_tab = ttk.Frame(self.tabs, padding=20)
        for frame, name in [(self.learn_tab, "Learn"),
                            (self.experiment_tab, "Experiment"),
                            (self.quiz_tab, "Quiz"),
                            (self.history_tab, "History")]:
            self.tabs.add(frame, text=name)

        self.build_learn_tab()
        self.build_experiment_tab()
        self.build_quiz_tab()
        self.build_history_tab()

    def build_learn_tab(self):
        """Build a scrollable conceptual learning section."""
        ttk.Label(self.learn_tab, text="Learn numerical integration",
                  font=("Arial", 14, "bold")).pack(anchor="w")
        parts = ttk.Frame(self.learn_tab)
        parts.pack(fill="x", pady=(8, 0))
        ttk.Button(parts, text="Part I: Techniques",
                   command=lambda: self.jump_to_part(PART_ONE)).pack(side="left", padx=(0, 8))
        ttk.Button(parts, text="Part II: Limitations and exceptions",
                   command=lambda: self.jump_to_part(PART_TWO)).pack(side="left")
        self.part_heading = ttk.Label(self.learn_tab, font=("Arial", 11, "bold"))
        self.part_heading.pack(anchor="w", pady=(8, 0))
        self.method = tk.StringVar(value=next(iter(LESSONS)))
        selector = ttk.Combobox(self.learn_tab, textvariable=self.method,
                                values=list(LESSONS), state="readonly", width=52)
        selector.pack(anchor="w", pady=8)
        selector.bind("<<ComboboxSelected>>", self.show_lesson)

        self.lesson_canvas = tk.Canvas(self.learn_tab, width=410, height=194,
                                       background="white", highlightthickness=1,
                                       highlightbackground="#cbd5e1")
        self.lesson_canvas.pack(anchor="center", pady=(0, 4))

        controls = ttk.Frame(self.learn_tab)
        controls.pack(fill="x", pady=(0, 8))
        self.count_label = ttk.Label(controls)
        self.count_label.pack(anchor="w")
        self.diagram_count = tk.IntVar(value=2)
        self.count_slider = tk.Scale(
            controls, variable=self.diagram_count, orient="horizontal",
            from_=1, to=40, resolution=1, showvalue=True
        )
        self.count_slider.pack(fill="x")
        self.diagram_tip = ttk.Label(controls, wraplength=590)
        self.diagram_tip.pack(anchor="w")
        self.count_slider.config(command=self.refresh_diagram)

        reading = ttk.Frame(self.learn_tab)
        reading.pack(fill="both", expand=True)
        scrollbar = ttk.Scrollbar(reading)
        scrollbar.pack(side="right", fill="y")
        self.lesson_text = tk.Text(reading, wrap="word", font=("Arial", 11),
                                   padx=12, pady=8, height=8,
                                   yscrollcommand=scrollbar.set)
        self.lesson_text.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.lesson_text.yview)
        self.lesson_text.tag_configure("heading", font=("Arial", 12, "bold"),
                                       spacing1=10, spacing3=4)
        self.lesson_text.tag_configure("body", spacing3=6)
        navigation = ttk.Frame(self.learn_tab)
        navigation.pack(fill="x", pady=(8, 0))
        self.previous_lesson = ttk.Button(navigation, text="Previous",
                                         command=lambda: self.move_lesson(-1))
        self.previous_lesson.pack(side="left")
        self.lesson_progress = ttk.Label(navigation)
        self.lesson_progress.pack(side="left", expand=True)
        self.next_lesson = ttk.Button(navigation, text="Next",
                                     command=lambda: self.move_lesson(1))
        self.next_lesson.pack(side="right")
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
        topic = lesson["plot"]
        minimum, maximum, step, initial, label = diagram_controls(topic)
        self.count_slider.config(state="normal", from_=minimum, to=maximum, resolution=step)
        self.diagram_count.set(initial)
        self.count_label.config(text=label)
        if topic == "curve":
            self.count_slider.config(state="disabled")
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
        self.previous_lesson.config(state="disabled" if index == 0 else "normal")
        self.next_lesson.config(state="disabled" if index == len(LESSONS) - 1 else "normal")

    def refresh_diagram(self, value=None):
        """Update the current diagram and conceptual feedback."""
        topic = get_lesson(self.method.get())["plot"]
        minimum, maximum, step, initial, _ = diagram_controls(topic)
        n = self.diagram_count.get()
        if not minimum <= n <= maximum or (n - minimum) % step:
            n = initial
        draw_lesson(self.lesson_canvas, topic, n)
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
        """Reserve the experiment interface for the numerical algorithms."""
        ttk.Label(self.experiment_tab, text="Predict → Experiment → Explain",
                  font=("Arial", 14, "bold")).pack(anchor="w", pady=10)
        ttk.Label(self.experiment_tab,
                  text="Planned: choose an integrand, bounds and sample count; "
                       "predict the result; compare approximations, errors and graphs.",
                  wraplength=680).pack(anchor="w")
        ttk.Label(self.experiment_tab, text="Numerical methods are not implemented yet.").pack(anchor="w", pady=15)

    def build_quiz_tab(self):
        """Display an offline demonstration question with feedback."""
        ttk.Label(self.quiz_tab, text="Offline demo — 1 question",
                  font=("Arial", 14, "bold")).pack(anchor="w", pady=8)
        self.question = DEMO_QUESTIONS[0]
        ttk.Label(self.quiz_tab, text=self.question["question"],
                  wraplength=680).pack(anchor="w", pady=8)
        self.answer = tk.IntVar(value=-1)
        for index, option in enumerate(self.question["options"]):
            ttk.Radiobutton(self.quiz_tab, text=option, variable=self.answer,
                            value=index).pack(anchor="w", pady=3)
        ttk.Button(self.quiz_tab, text="Check prediction",
                   command=self.check_answer).pack(anchor="w", pady=10)
        self.feedback = ttk.Label(self.quiz_tab, wraplength=680)
        self.feedback.pack(anchor="w", pady=8)
        ttk.Button(self.quiz_tab, text="Reset", command=self.reset_quiz).pack(anchor="w")

    def check_answer(self):
        """Grade the selected answer and explain the result."""
        if self.answer.get() == -1:
            self.feedback.config(text="Choose an answer first.")
            return
        score, total = grade_quiz([self.question], [self.answer.get()])
        verdict = "Correct!" if score else "Incorrect."
        self.feedback.config(text=f"{verdict} Score: {score}/{total}. "
                                  + self.question["explanation"])

    def reset_quiz(self):
        """Clear the selected answer and feedback."""
        self.answer.set(-1)
        self.feedback.config(text="")

    def build_history_tab(self):
        """Reserve a screen for saved experiments and quiz attempts."""
        ttk.Label(self.history_tab, text="Experiment and quiz history",
                  font=("Arial", 14, "bold")).pack(anchor="w", pady=10)
        ttk.Label(self.history_tab,
                  text="SQLite storage is not connected yet. Demo quiz attempts are not saved.",
                  wraplength=680).pack(anchor="w")

    def run(self):
        """Start the Tkinter event loop."""
        self.window.mainloop()
