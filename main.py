#!/usr/bin/env python3
"""
Schedules-Tracked - CLI Version
Command-line interface for student task management
Works in headless environments and is perfect for future app conversion
"""

import sys
from datetime import datetime
import uuid
from storage import load_profile, save_profile
from models import (
    YearlyGoal, MonthlyGoal, WeeklyTask, DailyTask, ExamDate
)


class SchedulesTrackedCLI:
    def __init__(self):
        self.profile = load_profile()
        self.running = True
    
    def clear_screen(self):
        """Clear the terminal screen"""
        print("\033[2J\033[H", end='')
    
    def print_header(self, title):
        """Print a formatted header"""
        print("\n" + "="*60)
        print(f"  {title}")
        print("="*60 + "\n")
    
    def print_menu(self, title, options):
        """Print a formatted menu"""
        self.clear_screen()
        self.print_header(title)
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        print("\n  0. Back" if len(options) > 0 else "")
        print("  " + "-"*56)
    
    def get_input(self, prompt="Choose an option: "):
        """Get user input with formatting"""
        try:
            choice = input(f"\n  {prompt}")
            return choice.strip()
        except KeyboardInterrupt:
            print("\n\n  Goodbye! 👋")
            sys.exit(0)
    
    def main_menu(self):
        """Main menu"""
        while self.running:
            self.clear_screen()
            self.print_header(f" Schedules-Tracked - {self.profile.name}")
            
            options = [
                " Yearly Goals",
                " Monthly Goals",
                " Weekly Tasks",
                " Daily Tasks",
                " Exam Dates",
                " Dashboard & Statistics",
                " Save & Exit"
            ]
            
            for i, option in enumerate(options, 1):
                print(f"  {i}. {option}")
            
            print("\n  " + "-"*56)
            choice = self.get_input("Select option (1-7): ")
            
            if choice == '1':
                self.yearly_goals_menu()
            elif choice == '2':
                self.monthly_goals_menu()
            elif choice == '3':
                self.weekly_tasks_menu()
            elif choice == '4':
                self.daily_tasks_menu()
            elif choice == '5':
                self.exam_dates_menu()
            elif choice == '6':
                self.dashboard_menu()
            elif choice == '7':
                save_profile(self.profile)
                print("\n  ✓ Profile saved! Goodbye! 👋\n")
                self.running = False
            else:
                self.invalid_choice()
    
    def yearly_goals_menu(self):
        """Yearly Goals submenu"""
        while True:
            self.clear_screen()
            self.print_header(" Yearly Goals")
            
            if not self.profile.yearly_goals:
                print("  No yearly goals yet.\n")
            else:
                for i, goal in enumerate(self.profile.yearly_goals, 1):
                    status = "✓" if goal.completed else "○"
                    print(f"  {i}. {status} {goal.title} ({goal.progress}%)")
                    print(f"     Due: {goal.due_date}\n")
            
            print("  " + "-"*56)
            options = ["Add Goal", "View Details", "Toggle Complete", "Delete Goal", "Back"]
            for i, opt in enumerate(options, 1):
                print(f"  {i}. {opt}")
            
            choice = self.get_input("Select option: ")
            
            if choice == '1':
                self.add_yearly_goal()
            elif choice == '2':
                self.view_yearly_goal()
            elif choice == '3':
                self.toggle_yearly_goal()
            elif choice == '4':
                self.delete_yearly_goal()
            elif choice == '5':
                break
            else:
                self.invalid_choice()
    
    def add_yearly_goal(self):
        """Add a new yearly goal"""
        self.clear_screen()
        self.print_header("Add Yearly Goal")
        
        title = self.get_input("Goal title: ")
        if not title:
            print("  ✗ Title cannot be empty!")
            input("\n  Press Enter to continue...")
            return
        
        description = self.get_input("Description (optional): ")
        due_date = self.get_input("Due date (YYYY-MM-DD): ")
        progress_str = self.get_input("Progress (0-100) [default: 0]: ")
        
        try:
            progress = int(progress_str) if progress_str else 0
            progress = max(0, min(100, progress))
        except ValueError:
            progress = 0
        
        goal = YearlyGoal(
            id=str(uuid.uuid4()),
            title=title,
            description=description,
            due_date=due_date,
            progress=progress
        )
        
        self.profile.yearly_goals.append(goal)
        save_profile(self.profile)
        print(f"\n  ✓ Goal '{title}' added successfully!")
        input("\n  Press Enter to continue...")
    
    def view_yearly_goal(self):
        """View yearly goal details"""
        if not self.profile.yearly_goals:
            print("\n  No yearly goals to view.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Select Goal to View")
        
        for i, goal in enumerate(self.profile.yearly_goals, 1):
            status = "✓" if goal.completed else "○"
            print(f"  {i}. {status} {goal.title}")
        
        choice = self.get_input("\nSelect goal (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.yearly_goals):
                goal = self.profile.yearly_goals[idx]
                self.clear_screen()
                self.print_header(goal.title)
                print(f"  Status: {'✓ Completed' if goal.completed else '○ Pending'}")
                print(f"  Progress: {goal.progress}%")
                print(f"  Description: {goal.description}")
                print(f"  Due Date: {goal.due_date}")
                print(f"  Created: {goal.created_at}")
                input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def toggle_yearly_goal(self):
        """Toggle yearly goal completion"""
        if not self.profile.yearly_goals:
            print("\n  No yearly goals to toggle.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Toggle Yearly Goal")
        
        for i, goal in enumerate(self.profile.yearly_goals, 1):
            status = "✓" if goal.completed else "○"
            print(f"  {i}. {status} {goal.title}")
        
        choice = self.get_input("\nSelect goal (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.yearly_goals):
                goal = self.profile.yearly_goals[idx]
                goal.completed = not goal.completed
                save_profile(self.profile)
                status = "completed" if goal.completed else "marked as pending"
                print(f"\n  ✓ Goal {status}!")
                input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def delete_yearly_goal(self):
        """Delete a yearly goal"""
        if not self.profile.yearly_goals:
            print("\n  No yearly goals to delete.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Delete Yearly Goal")
        
        for i, goal in enumerate(self.profile.yearly_goals, 1):
            print(f"  {i}. {goal.title}")
        
        choice = self.get_input("\nSelect goal to delete (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.yearly_goals):
                goal = self.profile.yearly_goals[idx]
                confirm = self.get_input(f"\nDelete '{goal.title}'? (yes/no): ")
                if confirm.lower() in ['yes', 'y']:
                    self.profile.yearly_goals.pop(idx)
                    save_profile(self.profile)
                    print("\n  ✓ Goal deleted!")
                    input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def monthly_goals_menu(self):
        """Monthly Goals submenu"""
        while True:
            self.clear_screen()
            self.print_header("📆 Monthly Goals")
            
            if not self.profile.monthly_goals:
                print("  No monthly goals yet.\n")
            else:
                for i, goal in enumerate(self.profile.monthly_goals, 1):
                    status = "✓" if goal.completed else "○"
                    print(f"  {i}. {status} {goal.title}")
                    print(f"     Month: {goal.month} | Due: {goal.due_date}\n")
            
            print("  " + "-"*56)
            options = ["Add Goal", "Toggle Complete", "Delete Goal", "Back"]
            for i, opt in enumerate(options, 1):
                print(f"  {i}. {opt}")
            
            choice = self.get_input("Select option: ")
            
            if choice == '1':
                self.add_monthly_goal()
            elif choice == '2':
                self.toggle_monthly_goal()
            elif choice == '3':
                self.delete_monthly_goal()
            elif choice == '4':
                break
            else:
                self.invalid_choice()
    
    def add_monthly_goal(self):
        """Add a monthly goal"""
        self.clear_screen()
        self.print_header("Add Monthly Goal")
        
        title = self.get_input("Goal title: ")
        if not title:
            print("  ✗ Title cannot be empty!")
            input("\n  Press Enter to continue...")
            return
        
        description = self.get_input("Description (optional): ")
        month = self.get_input("Month (YYYY-MM): ")
        due_date = self.get_input("Due date (YYYY-MM-DD): ")
        
        goal = MonthlyGoal(
            id=str(uuid.uuid4()),
            title=title,
            description=description,
            month=month,
            due_date=due_date
        )
        
        self.profile.monthly_goals.append(goal)
        save_profile(self.profile)
        print(f"\n  ✓ Goal '{title}' added!")
        input("\n  Press Enter to continue...")
    
    def toggle_monthly_goal(self):
        """Toggle monthly goal completion"""
        if not self.profile.monthly_goals:
            print("\n  No monthly goals.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Toggle Monthly Goal")
        
        for i, goal in enumerate(self.profile.monthly_goals, 1):
            status = "✓" if goal.completed else "○"
            print(f"  {i}. {status} {goal.title}")
        
        choice = self.get_input("\nSelect goal (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.monthly_goals):
                self.profile.monthly_goals[idx].completed = not self.profile.monthly_goals[idx].completed
                save_profile(self.profile)
                print("\n  ✓ Goal toggled!")
                input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def delete_monthly_goal(self):
        """Delete a monthly goal"""
        if not self.profile.monthly_goals:
            print("\n  No monthly goals.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Delete Monthly Goal")
        
        for i, goal in enumerate(self.profile.monthly_goals, 1):
            print(f"  {i}. {goal.title}")
        
        choice = self.get_input("\nSelect goal (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.monthly_goals):
                confirm = self.get_input("\nDelete? (yes/no): ")
                if confirm.lower() in ['yes', 'y']:
                    self.profile.monthly_goals.pop(idx)
                    save_profile(self.profile)
                    print("\n  ✓ Goal deleted!")
                    input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def weekly_tasks_menu(self):
        """Weekly Tasks submenu"""
        while True:
            self.clear_screen()
            self.print_header("📋 Weekly Tasks")
            
            if not self.profile.weekly_tasks:
                print("  No weekly tasks yet.\n")
            else:
                for i, task in enumerate(self.profile.weekly_tasks, 1):
                    status = "✓" if task.completed else "○"
                    print(f"  {i}. {status} {task.title}")
                    print(f"     Week: {task.week} | Due: {task.due_date}\n")
            
            print("  " + "-"*56)
            options = ["Add Task", "Toggle Complete", "Delete Task", "Back"]
            for i, opt in enumerate(options, 1):
                print(f"  {i}. {opt}")
            
            choice = self.get_input("Select option: ")
            
            if choice == '1':
                self.add_weekly_task()
            elif choice == '2':
                self.toggle_weekly_task()
            elif choice == '3':
                self.delete_weekly_task()
            elif choice == '4':
                break
            else:
                self.invalid_choice()
    
    def add_weekly_task(self):
        """Add a weekly task"""
        self.clear_screen()
        self.print_header("Add Weekly Task")
        
        title = self.get_input("Task title: ")
        if not title:
            print("  ✗ Title cannot be empty!")
            input("\n  Press Enter to continue...")
            return
        
        description = self.get_input("Description (optional): ")
        week = self.get_input("Week (YYYY-WXX): ")
        due_date = self.get_input("Due date (YYYY-MM-DD): ")
        
        task = WeeklyTask(
            id=str(uuid.uuid4()),
            title=title,
            description=description,
            week=week,
            due_date=due_date
        )
        
        self.profile.weekly_tasks.append(task)
        save_profile(self.profile)
        print(f"\n  ✓ Task '{title}' added!")
        input("\n  Press Enter to continue...")
    
    def toggle_weekly_task(self):
        """Toggle weekly task completion"""
        if not self.profile.weekly_tasks:
            print("\n  No weekly tasks.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Toggle Weekly Task")
        
        for i, task in enumerate(self.profile.weekly_tasks, 1):
            status = "✓" if task.completed else "○"
            print(f"  {i}. {status} {task.title}")
        
        choice = self.get_input("\nSelect task (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.weekly_tasks):
                self.profile.weekly_tasks[idx].completed = not self.profile.weekly_tasks[idx].completed
                save_profile(self.profile)
                print("\n  ✓ Task toggled!")
                input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def delete_weekly_task(self):
        """Delete a weekly task"""
        if not self.profile.weekly_tasks:
            print("\n  No weekly tasks.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Delete Weekly Task")
        
        for i, task in enumerate(self.profile.weekly_tasks, 1):
            print(f"  {i}. {task.title}")
        
        choice = self.get_input("\nSelect task (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.weekly_tasks):
                confirm = self.get_input("\nDelete? (yes/no): ")
                if confirm.lower() in ['yes', 'y']:
                    self.profile.weekly_tasks.pop(idx)
                    save_profile(self.profile)
                    print("\n  ✓ Task deleted!")
                    input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def daily_tasks_menu(self):
        """Daily Tasks submenu"""
        while True:
            self.clear_screen()
            self.print_header("📌 Daily Tasks")
            
            if not self.profile.daily_tasks:
                print("  No daily tasks yet.\n")
            else:
                for i, task in enumerate(self.profile.daily_tasks, 1):
                    status = "✓" if task.completed else "○"
                    priority_emoji = {"low": "⬇️", "medium": "➡️", "high": "⬆️"}.get(task.priority, "")
                    print(f"  {i}. {status} {task.title} {priority_emoji}")
                    print(f"     {task.priority.upper()} | {task.date}\n")
            
            print("  " + "-"*56)
            options = ["Add Task", "Toggle Complete", "Delete Task", "Back"]
            for i, opt in enumerate(options, 1):
                print(f"  {i}. {opt}")
            
            choice = self.get_input("Select option: ")
            
            if choice == '1':
                self.add_daily_task()
            elif choice == '2':
                self.toggle_daily_task()
            elif choice == '3':
                self.delete_daily_task()
            elif choice == '4':
                break
            else:
                self.invalid_choice()
    
    def add_daily_task(self):
        """Add a daily task"""
        self.clear_screen()
        self.print_header("Add Daily Task")
        
        title = self.get_input("Task title: ")
        if not title:
            print("  ✗ Title cannot be empty!")
            input("\n  Press Enter to continue...")
            return
        
        description = self.get_input("Description (optional): ")
        date = self.get_input("Date (YYYY-MM-DD): ")
        priority = self.get_input("Priority (low/medium/high) [default: medium]: ").lower()
        
        if priority not in ['low', 'medium', 'high']:
            priority = 'medium'
        
        task = DailyTask(
            id=str(uuid.uuid4()),
            title=title,
            description=description,
            date=date,
            priority=priority,
            due_date=date
        )
        
        self.profile.daily_tasks.append(task)
        save_profile(self.profile)
        print(f"\n  ✓ Task '{title}' added!")
        input("\n  Press Enter to continue...")
    
    def toggle_daily_task(self):
        """Toggle daily task completion"""
        if not self.profile.daily_tasks:
            print("\n  No daily tasks.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Toggle Daily Task")
        
        for i, task in enumerate(self.profile.daily_tasks, 1):
            status = "✓" if task.completed else "○"
            print(f"  {i}. {status} {task.title}")
        
        choice = self.get_input("\nSelect task (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.daily_tasks):
                self.profile.daily_tasks[idx].completed = not self.profile.daily_tasks[idx].completed
                save_profile(self.profile)
                print("\n  ✓ Task toggled!")
                input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def delete_daily_task(self):
        """Delete a daily task"""
        if not self.profile.daily_tasks:
            print("\n  No daily tasks.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Delete Daily Task")
        
        for i, task in enumerate(self.profile.daily_tasks, 1):
            print(f"  {i}. {task.title}")
        
        choice = self.get_input("\nSelect task (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.daily_tasks):
                confirm = self.get_input("\nDelete? (yes/no): ")
                if confirm.lower() in ['yes', 'y']:
                    self.profile.daily_tasks.pop(idx)
                    save_profile(self.profile)
                    print("\n  ✓ Task deleted!")
                    input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def exam_dates_menu(self):
        """Exam Dates submenu"""
        while True:
            self.clear_screen()
            self.print_header("🎓 Exam Dates")
            
            if not self.profile.exam_dates:
                print("  No exams scheduled yet.\n")
            else:
                for i, exam in enumerate(self.profile.exam_dates, 1):
                    status = "✓" if exam.completed else "○"
                    print(f"  {i}. {status} {exam.subject}")
                    print(f"     {exam.exam_time} | {exam.due_date} | {exam.location}\n")
            
            print("  " + "-"*56)
            options = ["Add Exam", "Toggle Complete", "Delete Exam", "Back"]
            for i, opt in enumerate(options, 1):
                print(f"  {i}. {opt}")
            
            choice = self.get_input("Select option: ")
            
            if choice == '1':
                self.add_exam()
            elif choice == '2':
                self.toggle_exam()
            elif choice == '3':
                self.delete_exam()
            elif choice == '4':
                break
            else:
                self.invalid_choice()
    
    def add_exam(self):
        """Add an exam date"""
        self.clear_screen()
        self.print_header("Add Exam Date")
        
        subject = self.get_input("Subject: ")
        if not subject:
            print("  ✗ Subject cannot be empty!")
            input("\n  Press Enter to continue...")
            return
        
        due_date = self.get_input("Exam date (YYYY-MM-DD): ")
        exam_time = self.get_input("Time (HH:MM): ")
        location = self.get_input("Location: ")
        
        exam = ExamDate(
            id=str(uuid.uuid4()),
            title=subject,
            subject=subject,
            description="",
            due_date=due_date,
            exam_time=exam_time,
            location=location
        )
        
        self.profile.exam_dates.append(exam)
        save_profile(self.profile)
        print(f"\n  ✓ Exam '{subject}' added!")
        input("\n  Press Enter to continue...")
    
    def toggle_exam(self):
        """Toggle exam completion"""
        if not self.profile.exam_dates:
            print("\n  No exams scheduled.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Toggle Exam")
        
        for i, exam in enumerate(self.profile.exam_dates, 1):
            status = "✓" if exam.completed else "○"
            print(f"  {i}. {status} {exam.subject}")
        
        choice = self.get_input("\nSelect exam (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.exam_dates):
                self.profile.exam_dates[idx].completed = not self.profile.exam_dates[idx].completed
                save_profile(self.profile)
                print("\n  ✓ Exam toggled!")
                input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def delete_exam(self):
        """Delete an exam"""
        if not self.profile.exam_dates:
            print("\n  No exams scheduled.")
            input("\n  Press Enter to continue...")
            return
        
        self.clear_screen()
        self.print_header("Delete Exam")
        
        for i, exam in enumerate(self.profile.exam_dates, 1):
            print(f"  {i}. {exam.subject}")
        
        choice = self.get_input("\nSelect exam (0 to cancel): ")
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(self.profile.exam_dates):
                confirm = self.get_input("\nDelete? (yes/no): ")
                if confirm.lower() in ['yes', 'y']:
                    self.profile.exam_dates.pop(idx)
                    save_profile(self.profile)
                    print("\n  ✓ Exam deleted!")
                    input("\n  Press Enter to continue...")
        except (ValueError, IndexError):
            if choice != '0':
                self.invalid_choice()
    
    def dashboard_menu(self):
        """Dashboard with statistics"""
        self.clear_screen()
        self.print_header("📊 Dashboard & Statistics")
        
        # Calculate stats
        yearly_completed = sum(1 for g in self.profile.yearly_goals if g.completed)
        monthly_completed = sum(1 for g in self.profile.monthly_goals if g.completed)
        weekly_completed = sum(1 for t in self.profile.weekly_tasks if t.completed)
        daily_completed = sum(1 for t in self.profile.daily_tasks if t.completed)
        exam_completed = sum(1 for e in self.profile.exam_dates if e.completed)
        
        print(f"  Student: {self.profile.name}\n")
        
        print("  📊 STATISTICS")
        print("  " + "-"*56)
        print(f"  Yearly Goals:   {yearly_completed}/{len(self.profile.yearly_goals)}")
        print(f"  Monthly Goals:  {monthly_completed}/{len(self.profile.monthly_goals)}")
        print(f"  Weekly Tasks:   {weekly_completed}/{len(self.profile.weekly_tasks)}")
        print(f"  Daily Tasks:    {daily_completed}/{len(self.profile.daily_tasks)}")
        print(f"  Exam Dates:     {exam_completed}/{len(self.profile.exam_dates)}")
        
        total_items = (
            len(self.profile.yearly_goals) + len(self.profile.monthly_goals) +
            len(self.profile.weekly_tasks) + len(self.profile.daily_tasks) +
            len(self.profile.exam_dates)
        )
        total_completed = yearly_completed + monthly_completed + weekly_completed + daily_completed + exam_completed
        
        print("  " + "-"*56)
        print(f"  Total Items:    {total_completed}/{total_items}")
        if total_items > 0:
            percentage = (total_completed / total_items) * 100
            print(f"  Completion:     {percentage:.1f}%")
        
        # Average progress for yearly goals
        if self.profile.yearly_goals:
            avg_progress = sum(g.progress for g in self.profile.yearly_goals) / len(self.profile.yearly_goals)
            print(f"  Avg Goal Progress: {avg_progress:.1f}%")
        
        print("\n")
        input("  Press Enter to return...")
    
    def invalid_choice(self):
        """Handle invalid menu choice"""
        print("\n  ✗ Invalid choice. Please try again.")
        input("\n  Press Enter to continue...")


def main():
    try:
        app = SchedulesTrackedCLI()
        app.main_menu()
    except KeyboardInterrupt:
        print("\n\n  Goodbye! 👋\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
