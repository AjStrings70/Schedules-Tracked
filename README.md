# Schedules-Tracked

An application that assists students in keeping track of their assignments, Quizzes, Exams, Daily Tasks, Monthly and Yearly Goals.

## Features

- **Yearly Goals**: Set and track long-term goals for the academic year
- **Monthly Goals**: Create monthly objectives with progress tracking
- **Weekly Tasks**: Organize tasks for each week
- **Daily Tasks**: Manage daily to-do items
- **Exam Dates**: Track important exam schedules
- **Checklist System**: Mark items as complete/incomplete
- **Persistent Storage**: All data is saved locally

## Project Structure

```
Schedules-Tracked/
├── main.py                 # Main application entry point
├── models.py              # Data models and classes
├── storage.py             # Data persistence layer
├── ui.py                  # User interface (Tkinter)
├── requirements.txt       # Python dependencies
└── data/                  # Local data storage (JSON files)
```

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### CLI Version (Recommended - Works Everywhere)

```bash
python main.py
```

This launches the interactive command-line interface that works in any terminal.

### GUI Version (Tkinter - Desktop Only)

If you want to use the Tkinter GUI instead, run:

```bash
python ui.py
```

*Note: GUI requires a display server (X11, Windows, or macOS with graphical environment)*

## Future App Conversion

This Python codebase is structured to be easily portable to a mobile app framework (React Native, Flutter, etc.) in the future.
