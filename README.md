# Numerical Integration Lab

CIS-117 Python Programming 
Fall 2026  
Alexey Konovalov

A Python desktop application for learning numerical integration through interactive lessons, experiments, and quizzes.

## Features

- **Learn:** 13 lessons covering Riemann sums, the trapezoidal rule, Simpson's rule, Monte Carlo integration, and their limitations. Interactive diagrams show how changing the sample count affects an approximation.
- **Experiment:** Compare six methods on seven functions with known exact integrals. Predict the most accurate method, compare errors and evaluation counts, view convergence graphs, and request Gemini explanations.
- **Quiz:** Choose a lesson group and practice with five offline questions or five newly generated Gemini questions. Python scores answers and displays corrections and explanations.
- **History:** Review experiments, predictions, numerical results, and completed quizzes saved in a local SQLite database.

## Run the application

Install Python with Tkinter support. Clone the repository (GitHub access is required while the repository is private), open its folder, and run the following commands on Windows:

```powershell
git clone https://github.com/alexeykonovalov1/python-final-project.git
cd python-final-project
py -m pip install -r requirements.txt
py main.py
```

If the Python launcher is unavailable, use `python` or the path to your Python executable instead of `py` in both commands. A virtual environment is optional.

Pillow draws the rounded controls and smooth lesson diagrams using standard image drawing functions. Once the dependencies are installed, the learning tools, numerical experiments, offline quizzes, and history do not require an internet connection or an API key.

### Gemini

Install the dependency in `requirements.txt` and obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey). Click **Generate with Gemini** in Quiz or **Explain with Gemini** in Experiment and enter the key in the masked dialog. Both tabs share the key during the session.

Alternatively, configure `GEMINI_API_KEY` in a local `.env` file or environment variable. The optional `GEMINI_MODEL` setting overrides the default model, `gemini-3.5-flash-lite`. Do not commit credentials. Gemini responses are checked for valid structure, but generated mathematical explanations and answer keys may contain mistakes.

## Numerical experiments

The seven example functions are defined on [0, 1] and have known analytical integrals. The calculator accepts 1–10,000 subdivisions or samples. Composite Simpson's rule requires an even number of subintervals.

Monte Carlo uses seed 117 for reproducible comparisons. Convergence graphs report root-mean-square error over 20 seeded Monte Carlo runs and absolute error for the deterministic methods. The methods use straightforward loops and math.fsum for accurate summation. Timings are individual measurements, not rigorous benchmarks. Equal sample counts do not necessarily imply equal computational cost.

All numerical results are calculated by Python, not Gemini.

## Code organization

| Files | Purpose |
|---|---|
| `main.py`, `gui.py` | Application entry point and main window |
| `lessons.py`, `lesson_diagrams.py` | Lesson content and interactive examples |
| `integration.py`, `experiments.py` | Numerical algorithms, comparisons, and convergence |
| `experiment_view.py`, `visualization.py` | Experiment interface and plots |
| `quiz.py`, `quiz_view.py` | Question bank, validation, scoring, and quiz interface |
| `gemini.py`, `gemini_quiz.py` | Shared Gemini API requests, quiz generation, and explanations |
| `database.py`, `config.py`, `history_view.py` | Local storage and saved-result review |
| `ui_widgets.py`, `table_widgets.py`, `plot_render.py` | Reusable interface controls and diagram rendering |
| `tests/` | Automated numerical, quiz, and database tests |

## Tests

Run the complete test suite from the project folder:

```powershell
py -m unittest discover -s tests -v
```

The tests cover known integrals, Simpson's rule at a sharp corner, invalid sample counts, reproducible sampling, evaluation counts, prediction outcomes, quiz scoring and validation, and SQLite persistence. The latest complete test run and desktop regression checks should be performed before submission.

## Demonstration video

[Watch the project demonstration (MP4)](demo.mp4).
