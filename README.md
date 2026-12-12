# Numerical Integration Lab

CIS-117 Python Programming 
Fall 2026  
Alexey Konovalov

I built this app for my CIS-117 final project to help students learn and practice numerical integration.

## Features

- **Learn** has 13 lessons with interactive graphs, including a worked example of Simpson's weights.
- **Experiment:** Compare six integration methods, make predictions, and see how the error changes with more subdivisions.
- **Quiz** draws five questions from different lessons in the selected topic group. Offline practice uses a bank of 26 questions, and Gemini can generate new ones.
- **History:** View past experiments and quiz results saved in SQLite.

## Run the application

Install Python with Tkinter support. In PowerShell, clone the repository, open the project folder, and run the app.

```powershell
git clone https://github.com/alexeykonovalov1/python-final-project.git
cd python-final-project
py -m pip install -r requirements.txt
py main.py
```

If `py` does not work, try:

```powershell
python -m pip install -r requirements.txt
python main.py
```

If neither command works, use the full path to your installed Python executable. For example, on my Windows setup with Python 3.15:

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python315\python.exe" -m pip install -r requirements.txt
& "$env:LOCALAPPDATA\Programs\Python\Python315\python.exe" main.py
```

Run these commands from the folder containing `main.py`. Adjust the Python path if your installation is elsewhere. A virtual environment is optional.

Pillow draws the rounded controls and smooth lesson diagrams using standard image drawing functions. Once the dependencies are installed, the learning tools, numerical experiments, offline quizzes, and history do not require an internet connection or an API key.

### Gemini

Install the dependency in `requirements.txt` and obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey). Click **Generate with Gemini** in Quiz or **Explain with Gemini** in Experiment and enter the key in the masked dialog. Both tabs share the key during the session.

Alternatively, configure `GEMINI_API_KEY` in a local `.env` file or environment variable. The optional `GEMINI_MODEL` setting overrides the default model, `gemini-3.5-flash-lite`. Do not commit credentials. The app checks the format of Gemini responses. When a generated question and all its choices exactly match a built-in question, the app also checks the answer against the built-in key. New questions and explanations may still contain math errors.

## Numerical experiments

The seven example functions are defined on [0, 1] and have known analytical integrals. The calculator accepts 1–10,000 subdivisions or samples. Composite Simpson's rule requires an even number of subintervals.

Monte Carlo uses seed 117 for reproducible comparisons. Convergence graphs report root-mean-square error over 20 seeded Monte Carlo runs and absolute error for the deterministic methods. The methods use straightforward loops and math.fsum for accurate summation. Timings are individual measurements, not rigorous benchmarks. Equal sample counts do not necessarily imply equal computational cost.

All numerical results are calculated by Python, not Gemini.

## Code organization

| Files | Purpose |
|---|---|
| `main.py` | Application entry point |
| `ui/` | Main window, tabs, widgets, and graphs |
| `numerical/` | Integration methods and experiments |
| `learning/` | Lessons, quizzes, and Gemini integration |
| `database.py` | Local SQLite storage |
| `tests/` | Automated numerical, quiz, and database tests |

## Tests

Run the complete test suite from the project folder:

```powershell
py -m unittest discover -s tests -v
```

The tests cover known integrals, Simpson's rule at a sharp corner, missed peaks on coarse sampling grids, invalid sample counts, reproducible sampling, evaluation counts, prediction outcomes, quiz scoring, built-in question coverage, answer validation, and SQLite persistence.

## Demonstration video

[Watch the project demonstration (MP4)](demo.mp4)
