# CIS-117 Final Project — Numerical Integration Lab
# Tkinter learning, experiment, quiz and history screens.

import tkinter as tk
from tkinter import ttk
from lessons import LESSONS, get_lesson
from quiz import DEMO_QUESTIONS, grade_quiz


class Window:
    """Main application window."""

    def __init__(self):
        """Create the window and its four modes."""
        self.window = tk.Tk()
        self.window.title("Numerical Integration Lab")
        self.window.geometry("800x520")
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
        """Display introductory lessons for the six methods."""
        ttk.Label(self.learn_tab, text="Choose an integration method").pack(anchor="w")
        self.method = tk.StringVar(value=next(iter(LESSONS)))
        selector = ttk.Combobox(self.learn_tab, textvariable=self.method,
                                values=list(LESSONS), state="readonly", width=35)
        selector.pack(anchor="w", pady=10)
        self.lesson_text = ttk.Label(self.learn_tab, wraplength=680)
        self.lesson_text.pack(anchor="w", pady=12)
        selector.bind("<<ComboboxSelected>>", self.show_lesson)
        self.show_lesson()

    def show_lesson(self, event=None):
        """Refresh the explanation of the selected method."""
        self.lesson_text.config(text=get_lesson(self.method.get()))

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
