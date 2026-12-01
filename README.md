# Numerical Integration Lab

**CIS-117 — Python Programming | Fall 2026**

**Status:** Project scaffold only. Alternative project pending instructor approval. Numerical methods and application features have not been implemented.

## Objective

Build a desktop Python application to compare numerical approximations of definite integrals. Study accuracy, absolute error, computational time and convergence as the number of subdivisions or samples increases.

## Planned methods

- Left Riemann sum
- Right Riemann sum
- Midpoint Riemann sum
- Trapezoidal rule
- Simpson's rule (even number of subdivisions)
- Monte Carlo integration (random sampling with an optional seed)

## Planned features

- Select an integrand, interval and number of subdivisions or samples.
- Compare approximations with independently verified analytical values.
- Display errors and execution times; compare convergence using graphs.
- Use Gemini to suggest practice integrals or explain computed results, not as the numerical solver or the source of trusted reference answers.
- Save and retrieve experiments using SQLite.
- Present the results in a Tkinter desktop interface.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Application entry point |
| `gui.py` | Tkinter window |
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

The current application opens a placeholder window only. Tkinter and SQLite are included with standard Windows Python installations. To confirm Tkinter works, run `py -m tkinter`.

When ready to integrate Gemini, copy `.env.example` to `.env` and add your own Gemini API key there. Never commit API keys or the local database.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Tests for numerical correctness are intentionally skipped until the corresponding methods are implemented.

## Demonstration video

Pending: record a short demonstration of the working application and add its video or accessible link here before submission.

## Submission

Submit the GitHub repository link on Canvas by **December 11, 2026, at 11:59 PM Pacific time**. Confirm instructor approval before proceeding with the alternative project.
