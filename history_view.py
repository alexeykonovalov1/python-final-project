# CIS-117 Final Project — Numerical Integration Lab
# Saved experiment and quiz review.

import tkinter as tk
from tkinter import ttk
from database import load_experiments, load_quiz_attempts
from ui_widgets import PillButton, RoundedCard, BACKGROUND, SURFACE, TEXT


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
        self.status.pack(anchor="w",pady=(0,8))
        self.table = ttk.Treeview(content,columns=("type","description","date"),
                                  show="headings",height=7,selectmode="browse")
        for name,label,width in (("type","Type",90),("description","Result",360),("date","Saved (UTC)",165)):
            self.table.heading(name,text=label)
            self.table.column(name,width=width)
        self.table.pack(fill="x")
        self.table.bind("<<TreeviewSelect>>",self.show_details)
        ttk.Label(content,text="Details",style="CardTitle.TLabel").pack(anchor="w",pady=(12,6))
        frame = ttk.Frame(content,style="Card.TFrame")
        frame.pack(fill="both",expand=True)
        scroll = ttk.Scrollbar(frame)
        scroll.pack(side="right",fill="y")
        self.detail = tk.Text(frame,wrap="word",bg=SURFACE,fg=TEXT,relief="flat",
                              height=8,yscrollcommand=scroll.set,font=("Segoe UI",11))
        self.detail.pack(side="left",fill="both",expand=True)
        scroll.config(command=self.detail.yview)
        self.detail.config(state="disabled")
        self.refresh()

    def refresh(self):
        """Reload saved records from the local database."""
        self.table.delete(*self.table.get_children())
        self.records = {}
        self.set_detail("Select a saved result to review its details.")
        try:
            experiments = load_experiments()
            quizzes = load_quiz_attempts()
        except Exception:
            self.status.config(text="Could not open local history.")
            return
        rows = [("Experiment",r) for r in experiments]+[("Quiz",r) for r in quizzes]
        for kind,r in sorted(rows,key=lambda item:item[1]["created_at"],reverse=True):
            key = f"{kind}-{r['id']}"
            self.records[key] = (kind,r)
            description = (f"{r['function']} on [0, 1] · n = {r['n']}" if kind=="Experiment"
                           else f"{r['topic']} · {r['score']}/{len(r['questions'])}")
            self.table.insert("","end",iid=key,values=(kind,description,r["created_at"]))
        self.status.config(text=f"{len(experiments)} experiments · {len(quizzes)} completed quizzes")

    def set_detail(self,text):
        """Show read-only text."""
        self.detail.config(state="normal")
        self.detail.delete("1.0","end")
        self.detail.insert("1.0",text)
        self.detail.config(state="disabled")

    def show_details(self,event=None):
        """Render the selected record's data and explanations."""
        selection = self.table.selection()
        if not selection or selection[0] not in self.records:
            return
        kind,r = self.records[selection[0]]
        if kind=="Experiment":
            lines = [f"Function: {r['function']}   n = {r['n']}",
                     f"Exact integral: {r['exact']:.10g}",
                     f"Prediction: {r.get('prediction','None')}",""]
            for row in r["results"]:
                lines.append(f"{row['method']}: {row['approximation']:.8g} | error {row['error']:.4g} | {row['evaluations']} evaluations")
        else:
            lines = [f"{r['topic']} · {r['difficulty']} · Score: {r['score']}/{len(r['questions'])}",""]
            for i,(q,answer) in enumerate(zip(r["questions"],r["answers"]),1):
                correct = q["correct_index"]
                lines.extend([f"{i}. {q['question']}",f"Your answer: {q['options'][answer]}",
                              f"Correct answer: {q['options'][correct]}",q["explanation"],""])
        self.set_detail("\n".join(lines))
