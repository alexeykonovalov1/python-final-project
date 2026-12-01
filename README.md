# Numerical Integration Lab

CIS-117 Python Programming — Fall 2026  
Alexey Konovalov

This Python application teaches numerical integration through interactive lessons, examples, and quizzes.

## Features

- **Learn:** 13 lessons on Riemann sums, the trapezoidal rule, Simpson's rule, Monte Carlo integration, and their limitations. Interactive diagrams allow users to change the number of subdivisions or samples.
- **Experiment:** Compare six numerical integration methods on seven curated functions, predict the most accurate method, inspect absolute errors, timings and evaluation counts, and plot convergence. Optional Gemini commentary explains the calculated results.
- **Quiz:** Choose all lessons, integration techniques, or limitations. Practice offline with five reviewed conceptual questions, or generate five new questions with Gemini. Python scores the quiz and displays correct answers and explanations.
- **History:** Local SQLite storage for experiments and completed quizzes, including their questions, answers and scores.

All four application modes are implemented. Six numerical integration tests and three SQLite persistence tests passed in a separate Python environment using copies of the committed modules. Full desktop testing and live Gemini verification remain pending.

## Run the application

```powershell
git clone https://github.com/alexeykonovalov1/python-final-project.git
cd python-final-project
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The GUI uses Tkinter. Offline practice requires no additional packages. Gemini uses the Google Gen AI SDK (`genai.Client` and `client.models.generate_content`), as in Homework 14. Install `requirements.txt`, create a key at https://aistudio.google.com/apikey, and enter it in the masked prompt when you click Generate with Gemini. The key is kept in memory during the session. Optionally use a local `.env` file or environment variable `GEMINI_API_KEY`; set `GEMINI_MODEL` to override the default `gemini-3.5-flash-lite`. Never commit API keys. Gemini responses are checked for structure; generated mathematical answers still require review.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The numerical and database tests cover known integrals, Simpson's corner counterexample, invalid sample counts, reproducible Monte Carlo sampling, function evaluation counts, and SQLite round trips. Run the complete test suite locally before submission.

## Experiment details

The calculator uses curated functions on [0, 1] with known analytical integrals. Enter 1–10,000 subdivisions/samples; odd counts omit Simpson's rule. Monte Carlo uses seed 117 for reproducibility, and convergence plots use RMS errors across 20 seeded trials. Timings are individual measurements, not rigorous benchmarks. Equal subdivision counts do not always mean equal computational cost. Gemini's explanations are optional and never replace Python's numerical results.

## Demo video

To be added before submission.
