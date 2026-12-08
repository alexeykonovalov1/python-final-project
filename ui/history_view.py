# CIS-117 Final Project - Numerical Integration Lab
# Saved experiment and quiz review.

import tkinter as tk
from tkinter import ttk
from database import load_experiments, load_quiz_attempts
from numerical.experiments import prediction_summary
from ui.ui_widgets import PillButton, RoundedCard, RoundedScrollbar, BACKGROUND, SURFACE, TEXT, ACCENT
from ui.table_widgets import RoundedTable


class HistoryView:
    """Display stored records and their detailed results."""

    def __init__(self, parent):
        """Build the history page with refresh and record details."""
        self.parent = parent
        self.records = {}
        header = ttk.Frame(parent, style="Page.TFrame")
        header.pack(fill="x", pady=(4,8))
        ttk.Label(header,text="History",style="Title.TLabel").pack(side="left")
        PillButton(header,"Refresh",self.refresh,BACKGROUND,height=32).pack(side="right")
        panel = RoundedCard(parent,BACKGROUND,SURFACE,padding=18)
        panel.pack(fill="both",expand=True)
        content = panel.content
        self.status = ttk.Label(content,style="CardMuted.TLabel")
        content.columnconfigure(0,weight=1)
        # Give the record list four times the available height of the details pane.
        content.rowconfigure(1,weight=4,uniform="history_sections")
        content.rowconfigure(3,weight=1,uniform="history_sections")
        self.status.grid(row=0,column=0,sticky="w",pady=(0,8))
        self.table = RoundedTable(content,
                                  ("Type", "Function / quiz", "n", "Prediction", "Best method", "Outcome", "Saved (UTC)"),
                                  (1.0,1.7,.45,1.15,1.3,1.05,1.7), visible_rows=12,
                                  row_height=34, on_select=self.show_details, font_size=11)
        self.table.grid(row=1,column=0,sticky="nsew")
        ttk.Label(content,text="Details",style="CardTitle.TLabel").grid(
            row=2,column=0,sticky="w",pady=(12,6))
        frame = ttk.Frame(content,style="Card.TFrame")
        frame.grid(row=3,column=0,sticky="nsew")
        scroll = RoundedScrollbar(frame,SURFACE)
        scroll.pack(side="right",fill="y")
        self.detail = tk.Text(frame,wrap="word",bg=SURFACE,fg=TEXT,relief="flat",
                              height=4,yscrollcommand=scroll.set,font=("Segoe UI",11))
        self.detail.pack(side="left",fill="both",expand=True)
        scroll.command = self.detail.yview
        self.detail.tag_configure("heading",font=("Segoe UI",12,"bold"),foreground=ACCENT,spacing3=8)
        self.detail.config(state="disabled")
        self.status.config(text="Open History to load saved results.")
        self.set_detail("Select a saved result to review its details.")

    def refresh(self):
        """Reload saved records from the local database."""
        self.table.set_rows([])
        self.records = {}
        self.set_detail("Select a saved result to review its details.")
        try:
            experiments = load_experiments()
            quizzes = load_quiz_attempts()
        except Exception:
            self.status.config(text="Could not open local history.")
            return
        rows = [("Experiment",r) for r in experiments]+[("Quiz",r) for r in quizzes]
        table_rows = []
        for kind,r in sorted(rows,key=lambda item:(item[1]["created_at"], item[1]["id"], item[0]),reverse=True):
            key = f"{kind}-{r['id']}"
            self.records[key] = (kind,r)
            if kind == "Experiment":
                winners, outcome = prediction_summary(r)
                prediction = r.get("prediction") or "No prediction"
                values = (kind, r["function"], r["n"],
                          "-" if prediction == "No prediction" else prediction,
                          ", ".join(winners) or "-", outcome, r["created_at"])
            else:
                values = (kind, r["topic"], "-", "-", "-",
                          f"{r['score']}/{len(r['questions'])}", r["created_at"])
            table_rows.append((key,values))
        self.table.set_rows(table_rows)
        self.status.config(text=f"{len(experiments)} experiments · {len(quizzes)} completed quizzes")

    def set_detail(self,text):
        """Show read-only text."""
        self.detail.config(state="normal")
        self.detail.delete("1.0","end")
        first, sep, rest = text.partition("\n")
        self.detail.insert("1.0",first,"heading")
        if sep:
            self.detail.insert("end",sep+rest)
        self.detail.yview_moveto(0)
        self.detail.config(state="disabled")

    def show_details(self,key):
        """Render the selected record's data and explanations."""
        if key not in self.records:
            return
        kind,r = self.records[key]
        if kind=="Experiment":
            winners, outcome = prediction_summary(r)
            lines = [f"Function: {r['function']} on [{r.get('a',0)}, {r.get('b',1)}]   |   n = {r['n']}",
                     f"Exact integral: {r['exact']:.10g}",
                     f"Your prediction: {r.get('prediction') or 'No prediction'}",
                     "Most accurate: " + (", ".join(winners) or "Unavailable"),
                     f"Prediction outcome: {outcome}", ""]
            if r.get("prediction") == "Simpson" and outcome == "N/A":
                lines.extend(["Simpson requires even n.", ""])
            for row in r["results"]:
                lines.append(f"{row['method']}: {row['approximation']:.8g} | error {row['error']:.4g} | {row['evaluations']} evaluations")
        else:
            lines = [f"{r['topic']} · {r['difficulty']} · Score: {r['score']}/{len(r['questions'])}",""]
            for i,(q,answer) in enumerate(zip(r["questions"],r["answers"]),1):
                correct = q["correct_index"]
                selected = q["options"][answer] if type(answer) is int and 0 <= answer < len(q["options"]) else "Unanswered"
                lines.extend([f"{i}. {q['question']}",f"Your answer: {selected}",
                              f"Correct answer: {q['options'][correct]}",q["explanation"],""])
        self.set_detail("\n".join(lines))
