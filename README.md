# Numerical Integration Lab

**An interactive desktop laboratory for learning and exploring numerical integration.**

Python · Numerical analysis · Interactive visualization · Educational software

**Development status:** Early prototype. The four-mode GUI, 13 conceptual lessons with interactive diagrams, and one offline quiz question are implemented. The numerical solver, full quiz, Gemini integration, and SQLite persistence are in development.

## Motivation

Numerical integration is more than calculating an approximate area: the choice of method, the shape of the integrand, and the placement of samples can profoundly affect accuracy. Numerical Integration Lab aims to make these relationships visible and understandable for calculus students and anyone beginning numerical analysis.

The application combines conceptual lessons, interactive mathematical diagrams, numerical experiments, and knowledge assessment. Its emphasis is on explaining why a method works, when its assumptions break down, and how to choose an appropriate method.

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

## Numerical experimentation — planned

- Select an integrand, interval and number of subdivisions or samples.
- Compare approximations with independently verified analytical values.
- Display errors and execution times; compare convergence using graphs.
- Use Gemini to suggest practice integrals or explain computed results, not as the numerical solver or the source of trusted reference answers.
- Save and retrieve experiments, quiz questions, user answers and scores using SQLite.
- Present the results in a Tkinter desktop interface.

## Technical architecture

The application separates the mathematical engine from the educational content, desktop interface, plotting, assessment, and persistence. This makes the numerical methods independently testable and allows the interface and lesson material to evolve without changing the solver.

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

## Project documentation

See the [development journal](docs/JOURNAL.md), [mathematical checks](docs/MATH_CHECKS.md), and [references](docs/REFERENCES.md).

## Demonstration

A walkthrough video and application screenshots will be added once the full workflow has been implemented and tested.

## Project background

Started in Fall 2026 as an approved CIS-117 Python Programming final project at College of San Mateo. The application is designed as a standalone educational tool rather than an assignment-specific exercise. See the [development roadmap](docs/PLAN.md) for current milestones.
