# Getting Started Guide - Schedules-Tracked

## Overview

Schedules-Tracked is a Python-based student task and goal management application. It allows you to track:
- **Yearly Goals** - Long-term academic objectives with progress tracking
- **Monthly Goals** - Monthly targets and milestones  
- **Weekly Tasks** - Tasks organized by week
- **Daily Tasks** - Daily to-do items with priority levels
- **Exam Dates** - Important exam schedules with time and location

All data is saved locally in JSON format for easy persistence and future app conversion.

## Installation

### Requirements
- Python 3.8 or higher
- tkinter (usually comes with Python)

### Setup

1. Clone or extract the project:
```bash
cd Schedules-Tracked
```

2. No external dependencies needed! All libraries are built-in with Python.

## Running the Application

### CLI Version (Recommended - Works Everywhere ✅)

```bash
python main.py
```

This launches the interactive **command-line interface** which works perfectly in any terminal environment, including:
- Dev containers and remote servers
- CI/CD pipelines
- Headless systems
- SSH sessions

### GUI Version (Tkinter - Desktop Only)

If you want to use the Tkinter GUI (requires a graphical display):

```bash
python ui.py
```

**Note:** The GUI version requires an X11 display server or graphical environment and won't work in headless environments.

## CLI Menu Navigation

Once you run `python main.py`, you'll see an interactive menu with these options:

```
1. 📅 Yearly Goals
2. 📆 Monthly Goals
3. 📋 Weekly Tasks
4. 📌 Daily Tasks
5. 🎓 Exam Dates
6. 📊 Dashboard & Statistics
7. 💾 Save & Exit
```

Simply type the number of the option you want and press Enter!

## Features

### Yearly Goals (Menu Option 1)
- Add multiple yearly goals
- Track progress percentage (0-100%)
- Set due dates
- Mark goals as complete/incomplete
- Delete goals
- View detailed goal information

**Example Use Case:** "Complete all classes", "Improve GPA to 3.8", "Learn a new programming language"

### Monthly Goals (Menu Option 2)
- Create goals for specific months
- Track completion status
- Add descriptions and due dates
- Perfect for semester and term-based objectives

**Example Use Case:** "Study for midterms", "Complete group project", "Prepare portfolio"

### Weekly Tasks (Menu Option 3)
- Organize tasks by week number
- Track task completion
- Set due dates
- Delete tasks

**Example Use Case:** "Complete programming assignment", "Read chapters 5-6", "Attend lab sessions"

### Daily Tasks (Menu Option 4)
- Create daily to-do items
- Set priority levels (low, medium, high)
- Assign specific dates
- Quick completion tracking

**Example Use Case:** "Read chapter 5", "Attend morning class", "Study with group"

### Exam Dates (Menu Option 5)
- Record all important exam dates
- Include subject, time, and location
- Track exam completion
- Easy reference for test preparation

**Example Use Case:** "Biology Midterm - 09:00 AM, Room 101", "Chemistry Final - 2:00 PM"

### Dashboard (Menu Option 6)
- View summary statistics
- See completion rates for each category
- Quick overview of your progress

## Using the Application

### Main Menu

When you start the application, you'll see the main menu. Simply enter the number (1-7) corresponding to what you want to do.

### Adding Items

1. Select the category (1-5)
2. Choose "Add Goal" or "Add Task" 
3. Fill in the information when prompted:
   - **Title**: Name of the goal/task
   - **Description**: Additional details (optional)
   - **Date**: When it's due (YYYY-MM-DD format)
   - **Priority/Progress**: Category-specific info
4. The item is saved automatically!

### Checking Off Items

1. Go to the category (1-5)
2. Select "Toggle Complete"
3. Choose the item from the list
4. ✓ indicates completed, ○ indicates pending
5. Changes are saved automatically!

### Deleting Items

1. Go to the category (1-5)
2. Select "Delete" option
3. Choose the item to delete
4. Confirm deletion when prompted
5. Item is permanently removed!

### Viewing Statistics

1. From the main menu, select option 6 (Dashboard)
2. See your progress across all categories
3. View completion percentages and totals
4. Press Enter to return to main menu

## Data Storage

All your data is automatically saved to:
```
data/student_profile.json
```

This JSON file contains:
- Your profile name
- All yearly goals with progress
- All monthly goals
- All weekly tasks
- All daily tasks
- All exam dates

### Backup

The application creates backups automatically. You can also manually backup by running:
```python
from storage import backup_profile, load_profile
profile = load_profile()
backup_profile(profile, "my_backup")
```

## Programming API

You can also use the application programmatically without the GUI:

### Loading Your Profile

```python
from storage import load_profile, save_profile
from models import DailyTask
import uuid

# Load existing profile
profile = load_profile()

# Access your data
print(f"Student: {profile.name}")
print(f"Daily Tasks: {len(profile.daily_tasks)}")

# Mark a task as complete
if profile.daily_tasks:
    profile.daily_tasks[0].completed = True
    save_profile(profile)
```

### Creating New Items

```python
from models import YearlyGoal, DailyTask, ExamDate
import uuid

# Create a yearly goal
goal = YearlyGoal(
    id=str(uuid.uuid4()),
    title="Master Data Structures",
    description="Complete all data structure courses",
    due_date="2026-12-31",
    progress=45
)

profile.yearly_goals.append(goal)
save_profile(profile)
```

### Filtering Tasks

```python
# Get all high priority daily tasks
high_priority = [t for t in profile.daily_tasks if t.priority == 'high']

# Get completed goals
completed_yearly = [g for g in profile.yearly_goals if g.completed]

# Get tasks due by a specific date
from datetime import datetime
upcoming = [t for t in profile.daily_tasks if t.due_date <= "2026-06-15"]
```

## Two Versions Available

### CLI Version (Default) ✅
```bash
python main.py
```
- Works everywhere: containers, servers, SSH, CI/CD
- Interactive menu-based interface
- Perfect for all users
- Easy to use

### GUI Version (Optional)
```bash
python ui.py
```
- Requires graphical display
- Tabbed interface with buttons
- Better for desktop environments
- Requires X11 or Windows/Mac with display

## Troubleshooting

### CLI Not Starting

Make sure you have Python 3.8+ installed:
```bash
python --version  # or python3 --version
```

### GUI (ui.py) Not Working

If you try to use the GUI version on a remote/headless system, you'll get a display error. The CLI version (`python main.py`) works on all systems.

To use the GUI, you need:
- A graphical display (Windows, Mac, or Linux with X11)
- X11 forwarding enabled (for remote SSH sessions)

### Data not saving
Check that the `data/` directory exists and is writable:
```bash
ls -la data/
```

### Can't run main.py
Make sure you're in the right directory:
```bash
pwd  # Check current directory
python main.py  # Run from project root
```

## Tips for Success

1. **Be consistent**: Update your tasks daily
2. **Set realistic goals**: Break large goals into smaller ones
3. **Review regularly**: Check your dashboard often
4. **Use priorities**: Mark high-priority items appropriately
5. **Backup often**: Your data is precious!

## Contact & Support

For issues or feature requests, refer to the project README.md

## Future: Converting to a Mobile App

This Python codebase is designed to be easily portable to:
- **React Native/Expo** - Cross-platform mobile apps
- **Flutter** - Native Android/iOS apps
- **Web App** - Flask/Django web application
- **Desktop App** - PyQt/wxPython desktop application

The separation of:
- **models.py** - Data structures (easily portable)
- **storage.py** - Data persistence (can use any backend)
- **main.py** - CLI interface (can be replaced with any framework)
- **ui.py** - GUI interface (optional Tkinter version)

Makes it straightforward to swap out either interface with your chosen framework while keeping the core logic intact.

---

**Happy organizing! 📚✨**
