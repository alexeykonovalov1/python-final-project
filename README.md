# Numerical Integration Lab

CIS-117 Python Programming — Fall 2026  
Alexey Konovalov

This Python application teaches numerical integration through interactive lessons, examples, and quizzes.

## Features

- **Learn:** 13 lessons on Riemann sums, the trapezoidal rule, Simpson's rule, Monte Carlo integration, and their limitations. Interactive diagrams allow users to change the number of subdivisions or samples.
- **Experiment:** Planned numerical integration calculator for comparing methods.
- **Quiz:** Choose all lessons, integration techniques, or limitations. Practice offline with five reviewed conceptual questions, or generate five new questions with Gemini. Python scores the quiz and displays correct answers and explanations.
- **History:** Planned SQLite storage for lesson topics, quiz questions and scores, with an option to review previous results.

The Learn tab and five-question quiz are implemented. Gemini generation is implemented but requires a local API key and a live test. The numerical calculator and SQLite storage are not yet complete.

## Run the application

```powershell
git clone https://github.com/alexeykonovalov1/python-final-project.git
cd python-final-project
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The GUI and quiz use Python's standard library, including Tkinter and the Gemini REST API. Offline practice works without an API key or extra packages. To use Gemini, create a key at https://aistudio.google.com/apikey, copy `.env.example` to `.env`, and put the key after `GEMINI_API_KEY=`. Set `GEMINI_MODEL` if you need a different model (default: gemini-3.8-flash). Do not upload your API key. Gemini responses are checked for structure; generated mathematical answers still require review.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Numerical integration tests are skipped until the methods are implemented.

## Demo video

To be added before submission.
