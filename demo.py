#!/usr/bin/env python3
"""
Demo script showing how to use Schedules-Tracked programmatically
Useful for testing and future app conversion
"""

import uuid
from models import (
    StudentProfile, YearlyGoal, MonthlyGoal, WeeklyTask,
    DailyTask, ExamDate
)
from storage import load_profile, save_profile


def demo_create_profile():
    """Demo: Create a new student profile with sample data"""
    
    # Create a new profile
    profile = StudentProfile(name="Alice Johnson")
    
    # Add yearly goals
    goal1 = YearlyGoal(
        id=str(uuid.uuid4()),
        title="Complete All Classes",
        description="Pass all courses this academic year",
        due_date="2026-12-31",
        progress=45
    )
    goal2 = YearlyGoal(
        id=str(uuid.uuid4()),
        title="Improve GPA to 3.8",
        description="Maintain consistent high grades",
        due_date="2026-12-31",
        progress=30
    )
    profile.yearly_goals.extend([goal1, goal2])
    
    # Add monthly goals
    monthly1 = MonthlyGoal(
        id=str(uuid.uuid4()),
        title="Study for Midterms",
        description="Prepare for all midterm exams",
        due_date="2026-06-30",
        month="2026-06"
    )
    profile.monthly_goals.append(monthly1)
    
    # Add weekly tasks
    weekly1 = WeeklyTask(
        id=str(uuid.uuid4()),
        title="Complete Programming Assignment",
        description="Finish CS301 assignment",
        due_date="2026-06-13",
        week="2026-W24"
    )
    profile.weekly_tasks.append(weekly1)
    
    # Add daily tasks
    daily1 = DailyTask(
        id=str(uuid.uuid4()),
        title="Read Chapter 5",
        description="Biology textbook chapter 5",
        priority="high",
        date="2026-06-08",
        due_date="2026-06-08"
    )
    daily2 = DailyTask(
        id=str(uuid.uuid4()),
        title="Group Project Meeting",
        description="Discuss project with team",
        priority="high",
        date="2026-06-08",
        due_date="2026-06-08"
    )
    profile.daily_tasks.extend([daily1, daily2])
    
    # Add exam dates
    exam1 = ExamDate(
        id=str(uuid.uuid4()),
        title="Biology Midterm",
        description="Midterm examination",
        due_date="2026-06-15",
        subject="Biology",
        exam_time="09:00",
        location="Room 101"
    )
    exam2 = ExamDate(
        id=str(uuid.uuid4()),
        title="Chemistry Final",
        description="Final examination",
        due_date="2026-12-15",
        subject="Chemistry",
        exam_time="14:00",
        location="Room 205"
    )
    profile.exam_dates.extend([exam1, exam2])
    
    # Save the profile
    save_profile(profile)
    print("✓ Profile created and saved successfully!")
    return profile


def demo_update_tasks():
    """Demo: Load profile and update task completion"""
    
    # Load existing profile
    profile = load_profile()
    print(f"\nLoaded profile for: {profile.name}")
    
    # Mark some tasks as complete
    if profile.daily_tasks:
        profile.daily_tasks[0].completed = True
        print(f"✓ Marked '{profile.daily_tasks[0].title}' as complete")
    
    if profile.yearly_goals:
        # Update progress
        profile.yearly_goals[0].progress = 60
        print(f"✓ Updated '{profile.yearly_goals[0].title}' progress to 60%")
    
    # Save changes
    save_profile(profile)
    print("✓ Changes saved!")
    return profile


def demo_print_summary(profile):
    """Demo: Print a summary of all goals and tasks"""
    
    print("\n" + "="*60)
    print(f"SCHEDULES-TRACKED SUMMARY - {profile.name}")
    print("="*60)
    
    print("\n📅 YEARLY GOALS:")
    for goal in profile.yearly_goals:
        status = "✓" if goal.completed else "○"
        print(f"  {status} {goal.title} ({goal.progress}%)")
        print(f"    Due: {goal.due_date}")
    
    print("\n📆 MONTHLY GOALS:")
    for goal in profile.monthly_goals:
        status = "✓" if goal.completed else "○"
        print(f"  {status} {goal.title} (Month: {goal.month})")
        print(f"    Due: {goal.due_date}")
    
    print("\n📋 WEEKLY TASKS:")
    for task in profile.weekly_tasks:
        status = "✓" if task.completed else "○"
        print(f"  {status} {task.title} (Week: {task.week})")
        print(f"    Due: {task.due_date}")
    
    print("\n📌 DAILY TASKS:")
    for task in profile.daily_tasks:
        status = "✓" if task.completed else "○"
        print(f"  {status} {task.title} [{task.priority.upper()}]")
        print(f"    Date: {task.date}")
    
    print("\n🎓 EXAM DATES:")
    for exam in profile.exam_dates:
        status = "✓" if exam.completed else "○"
        print(f"  {status} {exam.subject} - {exam.exam_time}")
        print(f"    Date: {exam.due_date} | Location: {exam.location}")
    
    print("\n" + "="*60)
    print(f"Total Items: {len(profile.yearly_goals) + len(profile.monthly_goals) + len(profile.weekly_tasks) + len(profile.daily_tasks) + len(profile.exam_dates)}")
    completed = sum([
        sum(1 for g in profile.yearly_goals if g.completed),
        sum(1 for g in profile.monthly_goals if g.completed),
        sum(1 for t in profile.weekly_tasks if t.completed),
        sum(1 for t in profile.daily_tasks if t.completed),
        sum(1 for e in profile.exam_dates if e.completed),
    ])
    print(f"Completed: {completed}")
    print("="*60 + "\n")


def demo_statistics(profile):
    """Demo: Generate statistics"""
    
    print("\n📊 STATISTICS:")
    print(f"  Yearly Goals: {len(profile.yearly_goals)} ({sum(1 for g in profile.yearly_goals if g.completed)} completed)")
    print(f"  Monthly Goals: {len(profile.monthly_goals)} ({sum(1 for g in profile.monthly_goals if g.completed)} completed)")
    print(f"  Weekly Tasks: {len(profile.weekly_tasks)} ({sum(1 for t in profile.weekly_tasks if t.completed)} completed)")
    print(f"  Daily Tasks: {len(profile.daily_tasks)} ({sum(1 for t in profile.daily_tasks if t.completed)} completed)")
    print(f"  Exam Dates: {len(profile.exam_dates)} ({sum(1 for e in profile.exam_dates if e.completed)} completed)")


if __name__ == "__main__":
    print("Schedules-Tracked - Demo Script\n")
    
    # Create demo profile (uncomment to reset with sample data)
    print("Creating demo profile with sample data...")
    profile = demo_create_profile()
    
    # Load and update
    print("\nUpdating tasks...")
    profile = demo_update_tasks()
    
    # Print summary
    demo_print_summary(profile)
    
    # Print statistics
    demo_statistics(profile)
    
    print("\n✓ Demo completed! Run 'python main.py' to launch the GUI application.")
