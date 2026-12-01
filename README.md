# Numerical Integration Lab

CIS-117 Python Programming — Fall 2026  
Alexey Konovalov

This Python application teaches numerical integration through interactive lessons, examples, and quizzes.

## Features

- **Learn:** 13 lessons on Riemann sums, the trapezoidal rule, Simpson's rule, Monte Carlo integration, and their limitations. Interactive diagrams allow users to change the number of subdivisions or samples.
- **Experiment:** Planned numerical integration calculator for comparing methods.
- **Quiz:** Currently has one sample question. The completed quiz will use Gemini to generate at least five questions based on the lessons. Python will calculate the score and display the correct answers.
- **History:** Planned SQLite storage for lesson topics, quiz questions and scores, with an option to review previous results.

The Learn tab and sample quiz are implemented. The full quiz, Gemini API, numerical calculator and SQLite storage are not yet complete.

## Run the application

```powershell
git clone https://github.com/alexeykonovalov1/python-final-project.git
cd python-final-project
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The GUI uses Tkinter. For Gemini, copy `.env.example` to `.env` and add your own API key when the integration is ready. Do not upload your API key.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Numerical integration tests are skipped until the methods are implemented.

## Demo video

To be added before submission.
