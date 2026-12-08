# I used ChatGPT to help implement the graphs.
# CIS-117 Final Project - Numerical Integration Lab
# Tkinter canvas visualizations for experiment results.

import math
from ui.ui_widgets import rounded, clear_rounded
from ui.plot_render import SmoothPlot

COLORS = {"Left":"#2563eb","Right":"#d97706","Midpoint":"#16836c",
          "Trapezoidal":"#8b5cf6","Simpson":"#dc4664","Monte Carlo":"#475569"}


def plot_approximations(canvas, experiment):
    """Draw estimates and the exact integral on a shared numeric axis."""
    clear_rounded(canvas)
    w = max(canvas.winfo_width(), 300)
    h = max(canvas.winfo_height(), 170)
    left, right, top, bottom = 105, w-22, 24, h-25
    rows = experiment["results"]
    values = [r["approximation"] for r in rows] + [experiment["exact"]]
    lo, hi = min(0, *values), max(0, *values)
    if hi == lo:
        hi = lo + 1

    def px(x):
        """Map an estimate to its horizontal position."""
        return left + (right-left)*(x-lo)/(hi-lo)

    by_method = {row["method"]: row for row in rows}
    dy = (bottom-top)/len(COLORS)
    for i, method in enumerate(COLORS):
        y = top+(i+.5)*dy
        canvas.create_text(left-8,y,text=method,anchor="e",fill="#334155")
        if method not in by_method:
            canvas.create_text(left+5,y,text="N/A - requires even n",anchor="w",
                               fill="#64748b",font=("Segoe UI",9))
            continue
        row = by_method[method]
        x0,x1 = sorted((px(0),px(row["approximation"])))
        if x1-x0 >= 1:
            rounded(canvas,x0,y-dy*.28,x1,y+dy*.28,5,fill=COLORS[row["method"]])
    x = px(experiment["exact"])
    canvas.create_line(x,top-7,x,bottom+3,fill="#111827",width=2,dash=(5,3))
    canvas.create_text(x,12,text="Exact",fill="#111827",font=("Segoe UI",9,"bold"))
    canvas.create_text(left,h-10,text=f"{lo:.3g}",anchor="w",fill="#64748b")
    canvas.create_text(right,h-10,text=f"{hi:.3g}",anchor="e",fill="#64748b")


def plot_convergence(canvas, results):
    """Draw positive errors on log-log axes; exact zeros are shown at the floor."""
    clear_rounded(canvas)
    if not results:
        return
    w = max(canvas.winfo_width(), 300)
    h = max(canvas.winfo_height(), 170)
    plot = SmoothPlot(canvas, w, h)
    left,right,top,bottom = 58,w-22,18,h-36
    positive = [r["error"] for r in results if r["error"] > 0]
    floor = min(min(positive, default=1e-12)/10, 1e-12)
    low = math.floor(math.log10(floor))
    high = max(low+1, math.ceil(math.log10(max(positive,default=floor))))
    ns = sorted({r["n"] for r in results})
    xmin,xmax = math.log10(ns[0]),math.log10(ns[-1])
    if xmax == xmin:
        xmax += 1

    def point(n,error):
        """Map sample count and error to logarithmic plot coordinates."""
        return (left+(right-left)*(math.log10(n)-xmin)/(xmax-xmin),
                bottom-(bottom-top)*(math.log10(max(error,floor))-low)/(high-low))

    plot.create_line(left,top,left,bottom,right,bottom,fill="#64748b")
    step = max(1,math.ceil((high-low)/5))
    for exponent in range(low,high+1,step):
        _,y = point(ns[0],10**exponent)
        plot.create_line(left,y,right,y,fill="#e2e8f0")
        plot.create_text(left-5,y,text=f"1e{exponent}",anchor="e",fill="#64748b")
    for n in ns:
        x,_ = point(n,floor)
        plot.create_text(x,bottom+10,text=str(n),fill="#64748b")
    for name,color in COLORS.items():
        series = sorted((r for r in results if r["method"] == name),key=lambda r:r["n"])
        coords = [point(r["n"],r["error"]) for r in series]
        if len(coords)>1:
            plot.create_line(*[v for p in coords for v in p],fill=color,width=2)
        for x,y in coords:
            plot.create_oval(x-2,y-2,x+2,y+2,fill=color,outline="")
    plot.create_text((left+right)/2,h-8,text="n (log scale); zero errors at plot floor",
                       fill="#64748b",font=("Segoe UI",9))
    plot.finish()
