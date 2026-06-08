# API Documentation - Schedules-Tracked

## Overview

This document describes the programmatic API for Schedules-Tracked. Use this to interact with the application without the GUI or to integrate with other systems.

## Core Models

### Task (Base Class)
```python
@dataclass
class Task:
    id: str                    # Unique identifier (UUID)
    title: str                 # Task/Goal title
    description: str           # Detailed description
    completed: bool = False    # Completion status
    created_at: str           # ISO format Timestamp
    due_date: str             # "YYYY-MM-DD"
```

### YearlyGoal
Extends `Task` with progress tracking.

```python
@dataclass
class YearlyGoal(Task):
    progress: int = 0  # 0-100 percentage
```

**Example:**
```python
goal = YearlyGoal(
    id="uuid-1234",
    title="Maintain 3.8 GPA",
    description="Keep GPA at 3.8 or higher",
    progress=75,
    due_date="2026-12-31"
)
```

### MonthlyGoal
Extends `Task` with month tracking.

```python
@dataclass
class MonthlyGoal(Task):
    month: str = ""  # "YYYY-MM" format
```

**Example:**
```python
goal = MonthlyGoal(
    id="uuid-5678",
    title="Complete Midterm Project",
    description="Finish the group project",
    month="2026-06",
    due_date="2026-06-30"
)
```

### WeeklyTask
Extends `Task` with week tracking.

```python
@dataclass
class WeeklyTask(Task):
    week: str = ""  # "YYYY-WXX" format (ISO week)
```

**Example:**
```python
task = WeeklyTask(
    id="uuid-9012",
    title="Finish Programming Assignment",
    description="Complete CS301 PA#3",
    week="2026-W24",
    due_date="2026-06-13"
)
```

### DailyTask
Extends `Task` with priority and date.

```python
@dataclass
class DailyTask(Task):
    priority: str = "medium"  # "low", "medium", "high"
    date: str = ""           # "YYYY-MM-DD" format
```

**Example:**
```python
task = DailyTask(
    id="uuid-3456",
    title="Read Chapter 5",
    description="Biology textbook",
    priority="high",
    date="2026-06-08",
    due_date="2026-06-08"
)
```

### ExamDate
Extends `Task` with exam-specific details.

```python
@dataclass
class ExamDate(Task):
    subject: str = ""      # Course/subject name
    exam_time: str = ""    # "HH:MM" format
    location: str = ""     # Building/room
```

**Example:**
```python
exam = ExamDate(
    id="uuid-7890",
    title="Biology Midterm",
    subject="Biology",
    due_date="2026-06-15",
    exam_time="09:00",
    location="Room 101"
)
```

### StudentProfile
Container for all student goals and tasks.

```python
@dataclass
class StudentProfile:
    name: str
    yearly_goals: List[YearlyGoal] = []
    monthly_goals: List[MonthlyGoal] = []
    weekly_tasks: List[WeeklyTask] = []
    daily_tasks: List[DailyTask] = []
    exam_dates: List[ExamDate] = []
```

## Storage API

### load_profile(name: str = "Student") -> StudentProfile
Load a student profile from disk.

```python
from storage import load_profile

profile = load_profile()
# or create new if not found
profile = load_profile("New Student Name")
```

### save_profile(profile: StudentProfile) -> bool
Save a student profile to disk.

```python
from storage import save_profile

success = save_profile(profile)
if success:
    print("Profile saved!")
```

### backup_profile(profile: StudentProfile, backup_name: str = "backup") -> bool
Create a backup of the profile.

```python
from storage import backup_profile

backup_profile(profile, "pre_exam_backup")
# Creates: data/student_profile_pre_exam_backup.json
```

### ensure_data_directory()
Ensure the data directory exists.

```python
from storage import ensure_data_directory

ensure_data_directory()
```

### get_profile_path() -> str
Get the full path to the profile data file.

```python
from storage import get_profile_path

path = get_profile_path()
print(f"Profile saved at: {path}")
```

## Common Usage Patterns

### 1. Create and Save a New Goal

```python
from models import YearlyGoal
from storage import load_profile, save_profile
import uuid

profile = load_profile()

new_goal = YearlyGoal(
    id=str(uuid.uuid4()),
    title="Master Python",
    description="Complete Python courses and projects",
    progress=20,
    due_date="2026-12-31"
)

profile.yearly_goals.append(new_goal)
save_profile(profile)
```

### 2. Find and Update a Task

```python
profile = load_profile()

# Find a task by title
task = next(
    (t for t in profile.daily_tasks if t.title == "Read Chapter 5"),
    None
)

if task:
    task.completed = True
    task.progress = 100  # if applicable
    save_profile(profile)
```

### 3. Filter Tasks by Criteria

```python
profile = load_profile()

# High priority tasks
high_priority = [t for t in profile.daily_tasks if t.priority == 'high']

# Completed goals
completed = [g for g in profile.yearly_goals if g.completed]

# Upcoming exams (within 2 weeks)
from datetime import datetime, timedelta
two_weeks = datetime.now() + timedelta(days=14)
upcoming_exams = [
    e for e in profile.exam_dates 
    if e.due_date <= two_weeks.strftime("%Y-%m-%d") and not e.completed
]

# Tasks from a specific week
week_tasks = [t for t in profile.weekly_tasks if t.week == "2026-W24"]
```

### 4. Get Statistics

```python
profile = load_profile()

def get_completion_stats(profile):
    stats = {
        'yearly': {
            'total': len(profile.yearly_goals),
            'completed': sum(1 for g in profile.yearly_goals if g.completed)
        },
        'monthly': {
            'total': len(profile.monthly_goals),
            'completed': sum(1 for g in profile.monthly_goals if g.completed)
        },
        'weekly': {
            'total': len(profile.weekly_tasks),
            'completed': sum(1 for t in profile.weekly_tasks if t.completed)
        },
        'daily': {
            'total': len(profile.daily_tasks),
            'completed': sum(1 for t in profile.daily_tasks if t.completed)
        },
        'exams': {
            'total': len(profile.exam_dates),
            'completed': sum(1 for e in profile.exam_dates if e.completed)
        }
    }
    return stats

stats = get_completion_stats(profile)
print(f"Daily Tasks: {stats['daily']['completed']}/{stats['daily']['total']}")
```

### 5. Delete an Item

```python
profile = load_profile()

# Delete first completed daily task
for i, task in enumerate(profile.daily_tasks):
    if task.completed:
        profile.daily_tasks.pop(i)
        break

save_profile(profile)
```

### 6. Convert to JSON

```python
profile = load_profile()

# Get as dictionary
data = profile.to_dict()

# Convert to JSON string
import json
json_str = json.dumps(data, indent=2)
print(json_str)
```

### 7. Load from JSON

```python
from models import StudentProfile
import json

# Load from JSON file
with open('data/student_profile.json', 'r') as f:
    data = json.load(f)
    profile = StudentProfile.from_dict(data)
```

## Data Format

### JSON Structure

```json
{
  "name": "Alice Johnson",
  "yearly_goals": [
    {
      "id": "uuid-1234",
      "title": "Master Python",
      "description": "Complete Python courses",
      "completed": false,
      "created_at": "2026-06-08T10:30:00",
      "due_date": "2026-12-31",
      "progress": 45
    }
  ],
  "monthly_goals": [...],
  "weekly_tasks": [...],
  "daily_tasks": [
    {
      "id": "uuid-5678",
      "title": "Read Chapter 5",
      "description": "Biology textbook",
      "completed": false,
      "created_at": "2026-06-08T09:00:00",
      "due_date": "2026-06-08",
      "priority": "high",
      "date": "2026-06-08"
    }
  ],
  "exam_dates": [
    {
      "id": "uuid-9012",
      "title": "Biology Midterm",
      "description": "",
      "completed": false,
      "created_at": "2026-06-08T08:00:00",
      "due_date": "2026-06-15",
      "subject": "Biology",
      "exam_time": "09:00",
      "location": "Room 101"
    }
  ]
}
```

## Advanced Features

### Custom Sorting

```python
from datetime import datetime

profile = load_profile()

# Sort daily tasks by due date
sorted_tasks = sorted(
    profile.daily_tasks,
    key=lambda t: datetime.strptime(t.due_date, "%Y-%m-%d")
)

# Sort by priority
priority_order = {'high': 0, 'medium': 1, 'low': 2}
sorted_by_priority = sorted(
    profile.daily_tasks,
    key=lambda t: priority_order.get(t.priority, 3)
)
```

### Bulk Operations

```python
# Mark all tasks from a specific week as complete
week = "2026-W24"
for task in profile.weekly_tasks:
    if task.week == week:
        task.completed = True

save_profile(profile)

# Delete all completed daily tasks
profile.daily_tasks = [t for t in profile.daily_tasks if not t.completed]
save_profile(profile)
```

### Export to CSV

```python
import csv

profile = load_profile()

with open('tasks_export.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Title', 'Type', 'Due Date', 'Completed'])
    
    for task in profile.daily_tasks:
        writer.writerow([task.title, 'Daily', task.due_date, task.completed])
    
    for goal in profile.yearly_goals:
        writer.writerow([goal.title, 'Yearly', goal.due_date, goal.completed])
```

## Future App Conversion

This API is designed to work with any UI framework:
- **React Native**: Replace `ui.py` with React Native components
- **Flutter**: Replace `ui.py` with Flutter widgets
- **Web**: Replace `ui.py` with Flask/Django templates
- **Desktop**: Replace `ui.py` with PyQt/wxPython

The `models.py` and `storage.py` can remain largely unchanged.

---

For examples and usage patterns, see the `demo.py` file.
