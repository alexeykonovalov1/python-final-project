# Numerical Integration Lab

**CIS-117 — Python Programming | Fall 2026**

**Status:** Early prototype. Alternative Python final project approved by the instructor (confirmed by the student on December 1, 2026). The four-mode GUI, 13 conceptual lessons with interactive diagrams and one offline quiz question are prepared. Numerical methods, Gemini and SQLite remain unimplemented.

## Objective

Build an interactive desktop learning laboratory for numerical integration. Users study methods, predict mathematical results, run numerical experiments, and test their knowledge. The research extension investigates accuracy, convergence and computational efficiency separately from the coursework.

## Planned methods

- Left Riemann sum
- Right Riemann sum
- Midpoint Riemann sum
- Trapezoidal rule
- Simpson's rule (even number of subdivisions)
- Monte Carlo integration (random sampling with an optional seed)

## Application modes

| Mode | Purpose | Current status |
| --- | --- | --- |
| Learn | Study the six methods, formulas and limitations | 13 conceptual lessons with adjustable subdivision/sample counts and navigation |
| Experiment | Predict, calculate, compare errors and visualize results | Screen scaffold only |
| Quiz | Answer questions, receive explanations and scores | One offline demo question; Gemini generation pending |
| History | Review saved experiments, scores and mistakes | Screen scaffold only |

The central learning cycle is **predict → experiment → explain**. Gemini will generate at least five questions per quiz based on the selected topic and difficulty. Python will grade answers against independently verified keys; generated content must not be executed or treated as authoritative mathematics.

## Learn curriculum

The Learn tab is organized into **Part I — Integration techniques** (seven lessons: foundations plus six methods) and **Part II — Limitations and exceptional cases** (six lessons: changing direction, changing curvature, sharp corners, missed oscillations, Monte Carlo reliability, and method selection). Users may navigate sequentially or jump to either part. It emphasizes monotonicity, curvature, sampling, accuracy, and exceptions such as the V-shaped function where trapezoidal is exact but Simpson is not for a particular grid. The future quiz should test the reasoning taught here, rather than mainly arithmetic. Each lesson's example function and interval stays fixed; different lessons use different examples. Learners adjust the number of rectangles, trapezoids, Simpson subintervals (even only), or Monte Carlo samples. Diagrams redraw without calculating integrals; written numerical examples refer to the initial count. General numerical algorithms remain unfinished.

## Planned features

- Select an integrand, interval and number of subdivisions or samples.
- Compare approximations with independently verified analytical values.
- Display errors and execution times; compare convergence using graphs.
- Use Gemini to suggest practice integrals or explain computed results, not as the numerical solver or the source of trusted reference answers.
- Save and retrieve experiments, quiz questions, user answers and scores using SQLite.
- Present the results in a Tkinter desktop interface.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Application entry point |
| `gui.py` | Four-mode Tkinter interface |
| `lessons.py` | 13 conceptual lessons and fixed worked examples |
| `lesson_diagrams.py` | Interactive Tkinter diagrams for fixed teaching examples |
| `quiz.py` | Quiz data and scoring |
| `tests/test_quiz.py` | Offline grading tests |
| `integration.py` | Six numerical method function stubs |
| `experiments.py` | Error, timing and convergence comparison |
| `database.py` | SQLite storage and experiment history |
| `gemini.py` | Gemini API integration |
| `visualization.py` | Matplotlib plots |
| `config.py` | Local configuration |
| `tests/test_integration.py` | Planned mathematical tests |
| `requirements.txt` | External Python dependencies |
| `.env.example` | Example configuration (no credentials) |
| `docs/PLAN.md` | Implementation roadmap |

## Local setup (Windows)

Open PowerShell in the folder where you want to keep the project.

```powershell
git clone https://github.com/alexeykonovalov1/python-final-project.git
cd python-final-project
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The current application opens a four-tab window with 13 conceptual lessons and one offline quiz question. Experiment and History are placeholders. Tkinter and SQLite are included with standard Windows Python installations. To confirm Tkinter works, run `py -m tkinter`.

When ready to integrate Gemini, copy `.env.example` to `.env` and add your own Gemini API key there. Never commit API keys or the local database.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Tests for numerical correctness are intentionally skipped until the corresponding methods are implemented. Quiz scoring tests can be run without an API key.

## Research extension

See [research/](research/) for the journal, preliminary research questions and references. Keep future Honors research distinct from the original coursework.

## Demonstration video

Pending: record a short demonstration of the working application and add its video or accessible link here before submission.

## Submission

Submit the GitHub repository link on Canvas by **December 11, 2026, at 11:59 PM Pacific time**. Instructor approval for the alternative project has been confirmed.
