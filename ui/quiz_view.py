# CIS-117 Final Project - Numerical Integration Lab
# Shared-style quiz interface, offline practice and Gemini generation.
# I used ChatGPT to help implement threading and queues, which go beyond the course material.
# I wanted to keep the interface responsive while waiting for Gemini responses.

import queue
import threading
import tkinter as tk
from tkinter import ttk

from learning.quiz import offline_quiz, grade_quiz
from database import save_quiz_attempt
from learning.gemini_quiz import generate_quiz, session_key, forget_session_key
from ui.ui_widgets import (PillButton, RoundedCard, RoundedProgress,
                        BACKGROUND, SURFACE,
                        DARK)


class QuizView:
    """Manage question selection, navigation, scoring and review."""

    def __init__(self, parent):
        """Build the quiz screen using the same rounded controls as Learn."""
        self.parent = parent
        self.scope = "All lessons"
        self.questions = []
        self.answers = []
        self.index = 0
        self.reviewing = False
        self.busy = False
        self.results = queue.Queue()

        ttk.Label(parent, text="Quiz: Numerical integration",
                  style="Title.TLabel").pack(anchor="w", pady=(4, 8))
        top = RoundedCard(parent, BACKGROUND, SURFACE, padding=(18, 12))
        top.pack(fill="x", pady=(0, 12))
        ttk.Label(top.content, text="Choose lesson topics",
                  style="CardMuted.TLabel").pack(anchor="w")
        scopes = ttk.Frame(top.content, style="Card.TFrame")
        scopes.pack(fill="x", pady=(5, 6))
        self.scope_buttons = {}
        for name in ("All lessons", "Techniques", "Limitations"):
            button = PillButton(scopes, name, lambda name=name: self.set_scope(name),
                                SURFACE, height=32, fill=DARK,
                                selected=name == self.scope)
            button.pack(side="left", padx=(0, 8))
            self.scope_buttons[name] = button
        modes = ttk.Frame(top.content, style="Card.TFrame")
        modes.pack(fill="x")
        self.offline_button = PillButton(modes, "Offline practice",
            lambda: self.start("Offline"), SURFACE, height=38,
            selected=False)
        self.offline_button.pack(side="left", padx=(0, 8))
        self.ai_button = PillButton(modes, "Generate with Gemini",
            lambda: self.start("Gemini"), SURFACE, height=38)
        self.ai_button.pack(side="left")
        self.status = ttk.Label(top.content, style="CardMuted.TLabel",
                               wraplength=720, justify="left")
        self.status.pack(anchor="w", pady=(5, 0))

        panel = RoundedCard(parent, BACKGROUND, SURFACE, padding=(24, 16))
        panel.pack(fill="both", expand=True)
        self.card = panel.content
        self.progress_text = ttk.Label(self.card, style="CardMuted.TLabel")
        self.progress_text.pack(anchor="w")
        self.question_text = ttk.Label(self.card, style="Question.TLabel",
                                       wraplength=680, justify="left")
        self.question_text.pack(fill="x", pady=(8, 10))
        self.options = []
        for i in range(4):
            button = PillButton(self.card, "", lambda i=i: self.choose(i),
                               SURFACE, width=400, height=48, radius=14,
                               selected=False, wrap_text=True)
            self.options.append(button)
        self.feedback = ttk.Label(self.card, style="CardMuted.TLabel",
                                  wraplength=680, justify="left")
        self.feedback.pack(fill="x", pady=(8, 0))
        self.card.bind("<Configure>", self.resize_text)

        footer = ttk.Frame(parent, style="Page.TFrame")
        footer.pack(fill="x", pady=(12, 0))
        self.previous = PillButton(footer, "← Previous", self.go_previous,
                                   BACKGROUND, width=150, height=42)
        self.previous.pack(side="left")
        progress = ttk.Frame(footer, style="Page.TFrame")
        progress.pack(side="left", expand=True, padx=16)
        self.bottom_text = ttk.Label(progress, style="Muted.TLabel")
        self.bottom_text.pack()
        self.progress = RoundedProgress(progress, BACKGROUND, 5, width=280)
        self.progress.pack(pady=(5, 0))
        self.next = PillButton(footer, "Next →", self.go_next,
                               BACKGROUND, width=150, height=42)
        self.next.pack(side="right")
        self.show_start()

    def resize_text(self, event):
        """Keep the question and explanation within the content card."""
        width = max(100, event.width - 10)
        if int(self.question_text.cget("wraplength")) != width:
            self.question_text.config(wraplength=width)
            self.feedback.config(wraplength=width)

    def set_scope(self, name):
        """Select the lesson group for the next quiz."""
        self.scope = name
        for label, button in self.scope_buttons.items():
            button.set_selected(label == name)

    def show_start(self):
        """Display instructions before a quiz begins."""
        self.status.config(text="Five conceptual questions per quiz.")
        self.progress_text.config(text="Ready to practice")
        self.question_text.config(text="Choose a topic group and quiz mode to begin.")
        self.bottom_text.config(text="0 / 5 answered")
        self.progress.set(0)
        self.previous.set_enabled(False)
        self.next.set_enabled(False)

    def start(self, mode):
        """Start reviewed offline questions or request new Gemini questions."""
        if self.busy:
            return
        if mode == "Offline":
            self.load_questions(offline_quiz(self.scope), mode)
            return
        api_key = session_key(self.parent)
        if not api_key:
            return
        self.busy = True
        self.status.config(text="Generating five questions with Gemini…")
        for button in [self.offline_button, self.ai_button, *self.scope_buttons.values(),
                       self.previous, self.next, *self.options]:
            button.set_enabled(False)
        threading.Thread(target=self.request_questions, args=(self.scope, api_key),
                         daemon=True).start()
        self.parent.after(100, self.poll_results)

    def request_questions(self, scope, api_key):
        """Run the API request outside Tkinter's event loop."""
        try:
            self.results.put((True, generate_quiz(scope, api_key)))
        except Exception as error:
            self.results.put((False, str(error) if isinstance(error, ValueError)
                              else "Gemini request failed. Try again or use offline practice."))

    def poll_results(self):
        """Read API results on the GUI thread without freezing the interface."""
        try:
            ok, data = self.results.get_nowait()
        except queue.Empty:
            self.parent.after(100, self.poll_results)
            return
        self.busy = False
        for button in [self.offline_button, self.ai_button, *self.scope_buttons.values()]:
            button.set_enabled(True)
        if ok:
            self.load_questions(data, "Gemini")
        else:
            if "API key" in data:
                forget_session_key()
            if self.questions:
                self.render_question()
            else:
                self.show_start()
            self.status.config(text=data + " Offline practice is available.")

    def load_questions(self, questions, source):
        """Initialize a fresh attempt and display its first question."""
        self.questions = questions
        self.answers = [-1] * len(questions)
        self.source = source
        self.attempt_scope = self.scope
        self.index = 0
        self.reviewing = False
        for button in self.options:
            if not button.winfo_manager():
                button.pack(fill="x", pady=3, before=self.feedback)
        self.render_question()

    def render_question(self):
        """Display the question, selected answer and current progress."""
        question = self.questions[self.index]
        total = len(self.questions)
        self.progress_text.config(text=f"Question {self.index+1} of {total}  ·  {question['topic']}")
        self.question_text.config(text=question["question"])
        chosen = self.answers[self.index]
        for i, (button, option) in enumerate(zip(self.options, question["options"])):
            button.set_text(f"{'ABCD'[i]}.  {option}")
            button.set_enabled(not self.reviewing)
            button.set_selected(chosen == i)
        self.previous.set_enabled(self.index > 0)
        if self.reviewing:
            score, _ = grade_quiz(self.questions, self.answers)
            self.status.config(text=f"{self.source} · {self.attempt_scope} · Final score: {score}/{total}")
            correct = question["correct_index"]
            verdict = "Correct" if chosen == correct else "Incorrect"
            self.feedback.config(text=f"{verdict}. Correct answer: {question['options'][correct]}. "
                                 + question["explanation"],
                                 style="Correct.TLabel" if chosen == correct else "Incorrect.TLabel")
            self.bottom_text.config(text=f"Review {self.index+1}/{total}")
            self.progress.set(self.index+1)
            self.next.set_text("Next →")
            self.next.set_enabled(self.index < total-1)
        else:
            self.status.config(text=f"{self.source} · {self.attempt_scope} · You can skip questions and return before submitting.")
            self.feedback.config(text="", style="CardMuted.TLabel")
            answered = sum(a >= 0 for a in self.answers)
            self.bottom_text.config(text=f"{answered} / {total} answered")
            self.progress.set(answered)
            if self.index < total-1:
                self.next.set_text("Next →")
            elif answered == total:
                self.next.set_text("Submit quiz")
            else:
                self.next.set_text("Answer remaining")
                self.feedback.config(text=f"{total-answered} unanswered. Select an answer here or return to a skipped question.")
            self.next.set_enabled(True)

    def choose(self, index):
        """Save an answer; allow changing it before submission."""
        if not self.busy and not self.reviewing:
            self.answers[self.index] = index
            self.render_question()

    def go_previous(self):
        """Return to an earlier question or review item."""
        if not self.busy and self.index > 0:
            self.index -= 1
            self.render_question()

    def go_next(self):
        """Move forward or submit and begin reviewing the completed attempt."""
        if self.busy or not self.questions:
            return
        if self.index < len(self.questions)-1:
            self.index += 1
            self.render_question()
        elif not self.reviewing:
            if any(a < 0 for a in self.answers):
                self.index = self.answers.index(-1)
                self.render_question()
                return
            score, _ = grade_quiz(self.questions, self.answers)
            saved = True
            try:
                save_quiz_attempt(self.attempt_scope, self.source, self.questions,
                                  self.answers, score)
            except Exception:
                saved = False
            self.reviewing = True
            self.index = 0
            self.render_question()
            if not saved:
                self.status.config(text=self.status.cget("text") + " · Could not save result.")
