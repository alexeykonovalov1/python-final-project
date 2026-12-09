# CIS-117 Final Project - Numerical Integration Lab
# Numerical calculator, predictions, convergence graphs and saved results.
# I used ChatGPT to help implement threading and queues, which go beyond the course material.
# I wanted to keep the interface responsive while waiting for Gemini responses.

import tkinter as tk
from tkinter import ttk
import queue
import threading
from numerical.experiments import EXAMPLES, METHODS, compare_methods, convergence_study, prediction_summary
from ui.visualization import plot_approximations, plot_convergence, COLORS
from database import save_experiment
from learning.gemini import explain_results
from learning.gemini_quiz import session_key, forget_session_key
from ui.table_widgets import RoundedChoice, RoundedEntry, RoundedTable
from ui.ui_widgets import PillButton, RoundedCard, RoundedScrollbar, BACKGROUND, SURFACE, TEXT, ACCENT, MUTED


class ExperimentView:
    """Compare six methods on curated functions with known exact integrals."""

    def __init__(self, parent):
        """Build the calculator using the application's existing style."""
        self.parent = parent
        self.experiment = None
        self.convergence = None
        self.ai_results = queue.Queue()
        self.ai_busy = False
        ttk.Label(parent, text="Experiment", style="Title.TLabel").pack(anchor="w", pady=(4,8))
        setup = RoundedCard(parent, BACKGROUND, SURFACE, padding=(18,12))
        setup.pack(fill="x", pady=(0,10))
        controls = setup.content
        self.function = tk.StringVar(value=next(iter(EXAMPLES)))
        self.n = tk.StringVar(value="8")
        self.prediction = tk.StringVar(value="No prediction")
        for i, (label, var, values, width) in enumerate((
            ("Function on [0, 1]",self.function,list(EXAMPLES),160),
            ("Subintervals / samples",self.n,None,145),
            ("Predict most accurate",self.prediction,["No prediction",*METHODS],175))):
            ttk.Label(controls,text=label,style="CardMuted.TLabel").grid(row=0,column=i,sticky="w",padx=(0,12))
            widget = (RoundedChoice(controls,var,values,width=width)
                      if values else RoundedEntry(controls,var,width=width))
            widget.grid(row=1,column=i,sticky="ew",padx=(0,12),pady=5)
        PillButton(controls,"Compare methods",self.calculate,SURFACE,height=38).grid(row=1,column=3,pady=5)
        controls.columnconfigure(2,weight=1)
        # Reserve the same height for the status before and after comparison.
        self.status = tk.Label(controls,bg=SURFACE,fg=MUTED,font=("Segoe UI",11),
                               height=2,width=1,wraplength=700,justify="left",
                               anchor="nw",padx=0,pady=0,
                               text="Choose a function and compare the methods.")
        self.status.grid(row=2,column=0,columnspan=4,sticky="ew")
        self.status.bind("<Configure>",self.wrap_label)
        body = ttk.Frame(parent,style="Page.TFrame")
        body.pack(fill="both",expand=True)
        # Fixed 3:2 proportions with a separate gap. Child text cannot resize cards.
        body.columnconfigure(0,weight=3,uniform="experiment_cards",minsize=360)
        body.columnconfigure(1,minsize=10)
        body.columnconfigure(2,weight=2,uniform="experiment_cards",minsize=240)
        body.rowconfigure(0,weight=1)
        results = RoundedCard(body,BACKGROUND,SURFACE,padding=14)
        results.grid(row=0,column=0,sticky="nsew")
        results.configure(width=360,height=300)
        results.pack_propagate(False)
        ttk.Label(results.content,text="Comparison",style="CardTitle.TLabel").pack(anchor="w")
        self.exact = ttk.Label(results.content,style="CardMuted.TLabel",
                               text="Exact integral: -   |   n = -")
        self.exact.pack(fill="x",pady=(3,8))
        self.table = RoundedTable(results.content,
                                  ("Method", "Estimate", "Abs. error", "Evals", "µs"),
                                  (1.45,1.25,1.2,.75,.85),
                                  alignments=("w","e","e","e","e"), row_height=31)
        self.table.pack(fill="x")
        self.summary = tk.Label(results.content,bg=SURFACE,fg=TEXT,font=("Segoe UI",11),
                                height=3,width=1,wraplength=420,justify="left",
                                anchor="nw",padx=0,pady=0,
                                text="Compare methods to see the most accurate result.")
        self.summary.pack(fill="x",pady=(6,4))
        self.summary.bind("<Configure>",self.wrap_label)
        self.ai_button = PillButton(results.content,"Explain with Gemini",self.request_explanation,SURFACE,
                                    height=32,selected=False)
        self.ai_button.pack(anchor="w")
        self.ai_button.set_enabled(False)
        explanation_frame = ttk.Frame(results.content,style="Card.TFrame")
        explanation_frame.pack(fill="both",expand=True,pady=(6,0))
        scroll = RoundedScrollbar(explanation_frame,SURFACE)
        scroll.pack(side="right",fill="y")
        self.explanation = tk.Text(explanation_frame,wrap="word",height=4,width=20,bg=SURFACE,fg=TEXT,
                                   relief="flat",highlightthickness=0,font=("Segoe UI",11),
                                   padx=4,pady=5,spacing1=1,spacing3=5,
                                   yscrollcommand=scroll.set)
        self.explanation.pack(side="left",fill="both",expand=True)
        scroll.command = self.explanation.yview
        self.explanation.tag_configure("ai_heading", font=("Segoe UI",12,"bold"),
                                       foreground=ACCENT, spacing1=7, spacing3=4)
        self.explanation.tag_configure("ai_body", spacing1=2, spacing3=6)
        self.explanation.config(state="disabled")

        graphs = RoundedCard(body,BACKGROUND,SURFACE,padding=14)
        graphs.grid(row=0,column=2,sticky="nsew")
        graphs.configure(width=240,height=300)
        graphs.pack_propagate(False)
        graph = graphs.content
        graph.columnconfigure(0,weight=1)
        graph.rowconfigure(1,weight=1)
        ttk.Label(graph,text="Numerical results",style="CardTitle.TLabel").grid(
            row=0,column=0,sticky="w")
        self.canvas = tk.Canvas(graph,bg=SURFACE,highlightthickness=0,width=100,height=100)
        self.canvas.grid(row=1,column=0,sticky="nsew",pady=(4,4))
        self.resize_job = None
        self.canvas.bind("<Configure>",self.schedule_redraw)
        self.plot_button = PillButton(graph,"Show convergence",self.toggle_plot,SURFACE,
                                      height=32,width=190,selected=False)
        self.plot_button.grid(row=2,column=0,sticky="w",pady=(2,4))
        self.plot_button.set_enabled(False)
        # The same circle legend is useful for both views and never shifts the plot.
        self.color_legend = ttk.Frame(graph,style="Card.TFrame")
        self.color_legend.grid(row=3,column=0,sticky="ew")
        for i,(name,color) in enumerate(COLORS.items()):
            tk.Label(self.color_legend,text="●  "+name,bg=SURFACE,fg=color,
                     font=("Segoe UI",9,"bold"),anchor="w").grid(
                         row=i//2,column=i%2,sticky="w",padx=(0,12),pady=1)
        self.legend = tk.Label(graph,bg=SURFACE,fg=MUTED,font=("Segoe UI",10),
                               text="Dashed line = exact integral",height=3,width=1,
                               wraplength=250,justify="left",anchor="nw",padx=0,pady=0)
        self.legend.grid(row=4,column=0,sticky="ew",pady=(3,0))
        self.legend.bind("<Configure>",self.wrap_label)
        self.show_convergence = False

    def wrap_label(self,event):
        """Wrap fixed-height text to the available width on window resize."""
        width = max(1,event.width-4)
        if int(event.widget.cget("wraplength")) != width:
            event.widget.config(wraplength=width)

    def schedule_redraw(self,event=None):
        """Coalesce consecutive canvas resize events."""
        if self.resize_job is not None:
            self.parent.after_cancel(self.resize_job)
        self.resize_job = self.parent.after(80,self.finish_resize)

    def finish_resize(self):
        """Draw once after resizing settles."""
        self.resize_job = None
        self.redraw()

    def calculate(self):
        """Calculate and save one comparison, including the prediction."""
        if self.ai_busy:
            return
        try:
            n = int(self.n.get())
            if not 1 <= n <= 10000:
                raise ValueError("Enter an integer from 1 to 10000.")
            name = self.function.get()
            f, exact = EXAMPLES[name]
            rows = compare_methods(f,0,1,n,exact,seed=117)
            self.experiment = {"function":name,"a":0,"b":1,"n":n,"seed":117,
                               "exact":exact,"prediction":self.prediction.get(),"results":rows}
        except (ValueError,KeyError,ArithmeticError):
            self.status.config(text="Choose a listed function and an integer n from 1 to 10000.")
            return
        winners, outcome = prediction_summary(self.experiment)
        self.experiment["winning_methods"] = winners
        self.experiment["prediction_outcome"] = outcome
        table_rows = [
            (row["method"], (row["method"], f'{row["approximation"]:.7g}',
             f'{row["error"]:.3g}', row["evaluations"], f'{row["seconds"]*1e6:.1f}'))
            for row in rows]
        if n % 2:
            table_rows.insert(4, ("Simpson", ("Simpson", "N/A", "-", "-", "-")))
        self.table.set_rows(table_rows, highlights=winners)
        self.exact.config(text=f"Exact integral: {exact:.10g}   |   n = {n}")
        prediction = self.prediction.get()
        feedback = {"Not predicted": "", "Correct": " Your prediction matched.",
                    "Incorrect": " Your prediction did not match.",
                    "N/A": " Prediction not applicable."}.get(outcome, "")
        if prediction == "Simpson" and n % 2:
            feedback = " Prediction not applicable: Simpson requires even n."
        self.summary.config(text="Smallest absolute error: "+", ".join(winners)+"."+feedback)
        note = "Simpson: not applicable - requires even n. " if n%2 else ""
        try:
            save_experiment(self.experiment)
            note += "Saved to History."
        except Exception:
            note += "Could not save to local database."
        self.status.config(text=note+" Monte Carlo seed = 117; equal n is not always equal evaluation cost.")
        self.convergence = None
        self.show_convergence = False
        self.plot_button.set_text("Show convergence")
        self.plot_button.set_enabled(True)
        self.ai_button.set_enabled(True)
        self.set_explanation("")
        self.redraw()

    def redraw(self):
        """Redraw the selected plot after resizing."""
        if self.canvas.winfo_width() <= 1 or self.canvas.winfo_height() <= 1:
            return
        if not self.experiment:
            self.canvas.delete("all")
            self.canvas.create_text(self.canvas.winfo_width()/2,self.canvas.winfo_height()/2,
                                    text="Compare methods to display results",
                                    fill=MUTED,font=("Segoe UI",11),
                                    width=max(1,self.canvas.winfo_width()-16))
            return
        if self.show_convergence and self.convergence:
            plot_convergence(self.canvas,self.convergence)
            self.legend.config(text="Monte Carlo: RMS error over 20 seeds; other methods: absolute error.")
        else:
            plot_approximations(self.canvas,self.experiment)
            self.legend.config(text="Dashed line = exact integral")

    def toggle_plot(self):
        """Switch between approximation and convergence views."""
        if not self.experiment:
            return
        self.show_convergence = not self.show_convergence
        if self.show_convergence and self.convergence is None:
            f, exact = EXAMPLES[self.experiment["function"]]
            self.convergence = convergence_study(f,0,1,[2,4,8,16,32,64,128,256],exact)
        self.plot_button.set_text("Show approximations" if self.show_convergence else "Show convergence")
        self.redraw()

    def set_explanation(self,text):
        """Update the read-only explanation field."""
        self.explanation.config(state="normal")
        self.explanation.delete("1.0","end")
        headings = {"AI explanation", "What happened", "Why it happened", "Key takeaway"}
        for line in text.splitlines():
            tag = "ai_heading" if line in headings else "ai_body"
            self.explanation.insert("end",line+"\n",tag)
        self.explanation.yview_moveto(0)
        self.explanation.config(state="disabled")

    def request_explanation(self):
        """Request optional AI commentary without blocking Tkinter."""
        if self.ai_busy or not self.experiment:
            return
        key = session_key(self.parent)
        if not key:
            return
        self.ai_busy = True
        self.ai_button.set_enabled(False)
        self.set_explanation("Requesting an explanation of the calculated results…")
        threading.Thread(target=self.fetch_explanation,args=(self.experiment,key),daemon=True).start()
        self.parent.after(100,self.poll_explanation)

    def fetch_explanation(self,experiment,key):
        """Run the network request in a worker thread."""
        try:
            self.ai_results.put((True,explain_results(experiment,key)))
        except ValueError as error:
            self.ai_results.put((False,str(error)))
        except Exception:
            self.ai_results.put((False,"Gemini request failed. Check your connection and local configuration."))

    def poll_explanation(self):
        """Return the AI response to the GUI thread."""
        try:
            ok, result = self.ai_results.get_nowait()
        except queue.Empty:
            self.parent.after(100,self.poll_explanation)
            return
        self.ai_busy = False
        self.ai_button.set_enabled(True)
        if ok:
            self.set_explanation("AI explanation\n\n"+result)
        else:
            if "API key" in result:
                forget_session_key()
            self.set_explanation(result+" Numerical results are unchanged.")
