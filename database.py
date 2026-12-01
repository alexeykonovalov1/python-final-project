# CIS-117 Final Project — Numerical Integration Lab
# SQLite experiment storage.

import sqlite3
from config import DATABASE_PATH


def initialize_database():
    """Create the experiment storage tables when they do not exist."""
    raise NotImplementedError


def save_experiment(experiment):
    """Save an experiment and its comparison results."""
    raise NotImplementedError


def load_experiments():
    """Return saved experiments for the history screen."""
    raise NotImplementedError
