# CIS-117 Final Project - Numerical Integration Lab
# Entry point for the desktop application.

from ui.gui import Window


def main():
    """Create the application's main window."""
    window = Window()
    window.run()


if __name__ == "__main__":
    main()
