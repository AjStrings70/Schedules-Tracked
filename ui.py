import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
import uuid
from models import (
    StudentProfile, YearlyGoal, MonthlyGoal, WeeklyTask, 
    DailyTask, ExamDate
)
from storage import load_profile, save_profile


class SchedulesTrackedApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Schedules-Tracked - Student Task Manager")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Load or create profile
        self.profile = load_profile()
        
        # Configure styles
        self.setup_styles()
        
        # Create main frame with notebook (tabs)
        self.setup_main_ui()
        
        # Save on window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Title.TLabel', font=('Helvetica', 14, 'bold'))
        style.configure('Heading.TLabel', font=('Helvetica', 12, 'bold'))
        style.configure('Normal.TLabel', font=('Helvetica', 10))
    
    def setup_main_ui(self):
        """Create main UI with tabs for each category"""
        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create tabs
        self.create_yearly_goals_tab()
        self.create_monthly_goals_tab()
        self.create_weekly_tasks_tab()
        self.create_daily_tasks_tab()
        self.create_exam_dates_tab()
        self.create_stats_tab()
    
    def create_yearly_goals_tab(self):
        """Create Yearly Goals tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Yearly Goals")
        
        # Header with add button
        header_frame = ttk.Frame(frame)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(header_frame, text="Yearly Goals", style='Title.TLabel').pack(side=tk.LEFT)
        ttk.Button(header_frame, text="+ Add Goal", 
                   command=self.add_yearly_goal).pack(side=tk.RIGHT)
        
        # Treeview for displaying goals
        self.yearly_tree = ttk.Treeview(frame, columns=('Title', 'Progress', 'Status', 'Due'), 
                                        height=20, show='tree headings')
        self.yearly_tree.heading('#0', text='')
        self.yearly_tree.column('#0', width=0)
        self.yearly_tree.heading('Title', text='Title')
        self.yearly_tree.heading('Progress', text='Progress')
        self.yearly_tree.heading('Status', text='Completed')
        self.yearly_tree.heading('Due', text='Due Date')
        
        self.yearly_tree.column('Title', width=300)
        self.yearly_tree.column('Progress', width=100)
        self.yearly_tree.column('Status', width=100)
        self.yearly_tree.column('Due', width=150)
        
        self.yearly_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Buttons frame
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(button_frame, text="Toggle Complete", 
                   command=self.toggle_yearly_goal).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", 
                   command=self.delete_yearly_goal).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Edit Progress", 
                   command=self.edit_yearly_progress).pack(side=tk.LEFT, padx=5)
        
        # Bind double click to edit
        self.yearly_tree.bind('<Double-1>', lambda e: self.edit_yearly_goal())
        
        self.refresh_yearly_goals()
    
    def create_monthly_goals_tab(self):
        """Create Monthly Goals tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Monthly Goals")
        
        header_frame = ttk.Frame(frame)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(header_frame, text="Monthly Goals", style='Title.TLabel').pack(side=tk.LEFT)
        ttk.Button(header_frame, text="+ Add Goal", 
                   command=self.add_monthly_goal).pack(side=tk.RIGHT)
        
        self.monthly_tree = ttk.Treeview(frame, columns=('Title', 'Month', 'Status', 'Due'), 
                                         height=20, show='tree headings')
        self.monthly_tree.heading('#0', text='')
        self.monthly_tree.column('#0', width=0)
        self.monthly_tree.heading('Title', text='Title')
        self.monthly_tree.heading('Month', text='Month')
        self.monthly_tree.heading('Status', text='Completed')
        self.monthly_tree.heading('Due', text='Due Date')
        
        self.monthly_tree.column('Title', width=300)
        self.monthly_tree.column('Month', width=100)
        self.monthly_tree.column('Status', width=100)
        self.monthly_tree.column('Due', width=150)
        
        self.monthly_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(button_frame, text="Toggle Complete", 
                   command=self.toggle_monthly_goal).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", 
                   command=self.delete_monthly_goal).pack(side=tk.LEFT, padx=5)
        
        self.monthly_tree.bind('<Double-1>', lambda e: self.edit_monthly_goal())
        
        self.refresh_monthly_goals()
    
    def create_weekly_tasks_tab(self):
        """Create Weekly Tasks tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Weekly Tasks")
        
        header_frame = ttk.Frame(frame)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(header_frame, text="Weekly Tasks", style='Title.TLabel').pack(side=tk.LEFT)
        ttk.Button(header_frame, text="+ Add Task", 
                   command=self.add_weekly_task).pack(side=tk.RIGHT)
        
        self.weekly_tree = ttk.Treeview(frame, columns=('Title', 'Week', 'Status', 'Due'), 
                                        height=20, show='tree headings')
        self.weekly_tree.heading('#0', text='')
        self.weekly_tree.column('#0', width=0)
        self.weekly_tree.heading('Title', text='Title')
        self.weekly_tree.heading('Week', text='Week')
        self.weekly_tree.heading('Status', text='Completed')
        self.weekly_tree.heading('Due', text='Due Date')
        
        self.weekly_tree.column('Title', width=300)
        self.weekly_tree.column('Week', width=100)
        self.weekly_tree.column('Status', width=100)
        self.weekly_tree.column('Due', width=150)
        
        self.weekly_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(button_frame, text="Toggle Complete", 
                   command=self.toggle_weekly_task).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", 
                   command=self.delete_weekly_task).pack(side=tk.LEFT, padx=5)
        
        self.weekly_tree.bind('<Double-1>', lambda e: self.edit_weekly_task())
        
        self.refresh_weekly_tasks()
    
    def create_daily_tasks_tab(self):
        """Create Daily Tasks tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Daily Tasks")
        
        header_frame = ttk.Frame(frame)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(header_frame, text="Daily Tasks", style='Title.TLabel').pack(side=tk.LEFT)
        ttk.Button(header_frame, text="+ Add Task", 
                   command=self.add_daily_task).pack(side=tk.RIGHT)
        
        self.daily_tree = ttk.Treeview(frame, columns=('Title', 'Priority', 'Status', 'Date'), 
                                       height=20, show='tree headings')
        self.daily_tree.heading('#0', text='')
        self.daily_tree.column('#0', width=0)
        self.daily_tree.heading('Title', text='Title')
        self.daily_tree.heading('Priority', text='Priority')
        self.daily_tree.heading('Status', text='Completed')
        self.daily_tree.heading('Date', text='Date')
        
        self.daily_tree.column('Title', width=300)
        self.daily_tree.column('Priority', width=100)
        self.daily_tree.column('Status', width=100)
        self.daily_tree.column('Date', width=150)
        
        self.daily_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(button_frame, text="Toggle Complete", 
                   command=self.toggle_daily_task).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", 
                   command=self.delete_daily_task).pack(side=tk.LEFT, padx=5)
        
        self.daily_tree.bind('<Double-1>', lambda e: self.edit_daily_task())
        
        self.refresh_daily_tasks()
    
    def create_exam_dates_tab(self):
        """Create Exam Dates tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Exam Dates")
        
        header_frame = ttk.Frame(frame)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(header_frame, text="Exam Dates", style='Title.TLabel').pack(side=tk.LEFT)
        ttk.Button(header_frame, text="+ Add Exam", 
                   command=self.add_exam_date).pack(side=tk.RIGHT)
        
        self.exam_tree = ttk.Treeview(frame, columns=('Subject', 'Date', 'Time', 'Location', 'Status'), 
                                      height=20, show='tree headings')
        self.exam_tree.heading('#0', text='')
        self.exam_tree.column('#0', width=0)
        self.exam_tree.heading('Subject', text='Subject')
        self.exam_tree.heading('Date', text='Date')
        self.exam_tree.heading('Time', text='Time')
        self.exam_tree.heading('Location', text='Location')
        self.exam_tree.heading('Status', text='Completed')
        
        self.exam_tree.column('Subject', width=150)
        self.exam_tree.column('Date', width=120)
        self.exam_tree.column('Time', width=100)
        self.exam_tree.column('Location', width=150)
        self.exam_tree.column('Status', width=80)
        
        self.exam_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(button_frame, text="Toggle Complete", 
                   command=self.toggle_exam_date).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", 
                   command=self.delete_exam_date).pack(side=tk.LEFT, padx=5)
        
        self.exam_tree.bind('<Double-1>', lambda e: self.edit_exam_date())
        
        self.refresh_exam_dates()
    
    def create_stats_tab(self):
        """Create Statistics/Dashboard tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Dashboard")
        
        ttk.Label(frame, text="Student Task Manager - Dashboard", 
                  style='Title.TLabel').pack(pady=20)
        
        # Stats frame
        stats_frame = ttk.LabelFrame(frame, text="Summary Statistics", padding=20)
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.stats_labels = {
            'yearly': ttk.Label(stats_frame, text="", style='Normal.TLabel'),
            'monthly': ttk.Label(stats_frame, text="", style='Normal.TLabel'),
            'weekly': ttk.Label(stats_frame, text="", style='Normal.TLabel'),
            'daily': ttk.Label(stats_frame, text="", style='Normal.TLabel'),
            'exams': ttk.Label(stats_frame, text="", style='Normal.TLabel'),
        }
        
        for label in self.stats_labels.values():
            label.pack(anchor=tk.W, pady=5)
        
        self.refresh_stats()
    
    def refresh_yearly_goals(self):
        """Refresh yearly goals treeview"""
        for item in self.yearly_tree.get_children():
            self.yearly_tree.delete(item)
        
        for goal in self.profile.yearly_goals:
            status = "✓ Done" if goal.completed else "○ Pending"
            self.yearly_tree.insert('', 'end', values=(goal.title, f"{goal.progress}%", status, goal.due_date))
    
    def refresh_monthly_goals(self):
        """Refresh monthly goals treeview"""
        for item in self.monthly_tree.get_children():
            self.monthly_tree.delete(item)
        
        for goal in self.profile.monthly_goals:
            status = "✓ Done" if goal.completed else "○ Pending"
            self.monthly_tree.insert('', 'end', values=(goal.title, goal.month, status, goal.due_date))
    
    def refresh_weekly_tasks(self):
        """Refresh weekly tasks treeview"""
        for item in self.weekly_tree.get_children():
            self.weekly_tree.delete(item)
        
        for task in self.profile.weekly_tasks:
            status = "✓ Done" if task.completed else "○ Pending"
            self.weekly_tree.insert('', 'end', values=(task.title, task.week, status, task.due_date))
    
    def refresh_daily_tasks(self):
        """Refresh daily tasks treeview"""
        for item in self.daily_tree.get_children():
            self.daily_tree.delete(item)
        
        for task in self.profile.daily_tasks:
            status = "✓ Done" if task.completed else "○ Pending"
            self.daily_tree.insert('', 'end', values=(task.title, task.priority, status, task.date))
    
    def refresh_exam_dates(self):
        """Refresh exam dates treeview"""
        for item in self.exam_tree.get_children():
            self.exam_tree.delete(item)
        
        for exam in self.profile.exam_dates:
            status = "✓ Done" if exam.completed else "○ Pending"
            self.exam_tree.insert('', 'end', values=(exam.subject, exam.due_date, exam.exam_time, exam.location, status))
    
    def refresh_stats(self):
        """Update statistics"""
        total_yearly = len(self.profile.yearly_goals)
        completed_yearly = sum(1 for g in self.profile.yearly_goals if g.completed)
        
        total_monthly = len(self.profile.monthly_goals)
        completed_monthly = sum(1 for g in self.profile.monthly_goals if g.completed)
        
        total_weekly = len(self.profile.weekly_tasks)
        completed_weekly = sum(1 for t in self.profile.weekly_tasks if t.completed)
        
        total_daily = len(self.profile.daily_tasks)
        completed_daily = sum(1 for t in self.profile.daily_tasks if t.completed)
        
        total_exams = len(self.profile.exam_dates)
        completed_exams = sum(1 for e in self.profile.exam_dates if e.completed)
        
        self.stats_labels['yearly'].config(
            text=f"Yearly Goals: {completed_yearly}/{total_yearly} completed"
        )
        self.stats_labels['monthly'].config(
            text=f"Monthly Goals: {completed_monthly}/{total_monthly} completed"
        )
        self.stats_labels['weekly'].config(
            text=f"Weekly Tasks: {completed_weekly}/{total_weekly} completed"
        )
        self.stats_labels['daily'].config(
            text=f"Daily Tasks: {completed_daily}/{total_daily} completed"
        )
        self.stats_labels['exams'].config(
            text=f"Exams: {completed_exams}/{total_exams} completed"
        )
    
    # Add methods
    def add_yearly_goal(self):
        """Add a new yearly goal"""
        dialog = AddGoalDialog(self.root, "Yearly Goal")
        if dialog.result:
            goal = YearlyGoal(
                id=str(uuid.uuid4()),
                title=dialog.result['title'],
                description=dialog.result['description'],
                due_date=dialog.result['due_date'],
                progress=dialog.result['progress']
            )
            self.profile.yearly_goals.append(goal)
            save_profile(self.profile)
            self.refresh_yearly_goals()
            self.refresh_stats()
    
    def add_monthly_goal(self):
        """Add a new monthly goal"""
        dialog = AddGoalDialog(self.root, "Monthly Goal")
        if dialog.result:
            goal = MonthlyGoal(
                id=str(uuid.uuid4()),
                title=dialog.result['title'],
                description=dialog.result['description'],
                due_date=dialog.result['due_date'],
                month=dialog.result['month']
            )
            self.profile.monthly_goals.append(goal)
            save_profile(self.profile)
            self.refresh_monthly_goals()
            self.refresh_stats()
    
    def add_weekly_task(self):
        """Add a new weekly task"""
        dialog = AddTaskDialog(self.root, "Weekly Task")
        if dialog.result:
            task = WeeklyTask(
                id=str(uuid.uuid4()),
                title=dialog.result['title'],
                description=dialog.result['description'],
                due_date=dialog.result['due_date'],
                week=dialog.result['week']
            )
            self.profile.weekly_tasks.append(task)
            save_profile(self.profile)
            self.refresh_weekly_tasks()
            self.refresh_stats()
    
    def add_daily_task(self):
        """Add a new daily task"""
        dialog = AddDailyTaskDialog(self.root)
        if dialog.result:
            task = DailyTask(
                id=str(uuid.uuid4()),
                title=dialog.result['title'],
                description=dialog.result['description'],
                due_date=dialog.result['due_date'],
                date=dialog.result['date'],
                priority=dialog.result['priority']
            )
            self.profile.daily_tasks.append(task)
            save_profile(self.profile)
            self.refresh_daily_tasks()
            self.refresh_stats()
    
    def add_exam_date(self):
        """Add a new exam date"""
        dialog = AddExamDialog(self.root)
        if dialog.result:
            exam = ExamDate(
                id=str(uuid.uuid4()),
                title=dialog.result['subject'],
                description="",
                due_date=dialog.result['due_date'],
                subject=dialog.result['subject'],
                exam_time=dialog.result['exam_time'],
                location=dialog.result['location']
            )
            self.profile.exam_dates.append(exam)
            save_profile(self.profile)
            self.refresh_exam_dates()
            self.refresh_stats()
    
    # Toggle completion methods
    def toggle_yearly_goal(self):
        selection = self.yearly_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a goal to toggle")
            return
        
        index = list(self.yearly_tree.get_children()).index(selection[0])
        self.profile.yearly_goals[index].completed = not self.profile.yearly_goals[index].completed
        save_profile(self.profile)
        self.refresh_yearly_goals()
        self.refresh_stats()
    
    def toggle_monthly_goal(self):
        selection = self.monthly_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a goal to toggle")
            return
        
        index = list(self.monthly_tree.get_children()).index(selection[0])
        self.profile.monthly_goals[index].completed = not self.profile.monthly_goals[index].completed
        save_profile(self.profile)
        self.refresh_monthly_goals()
        self.refresh_stats()
    
    def toggle_weekly_task(self):
        selection = self.weekly_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to toggle")
            return
        
        index = list(self.weekly_tree.get_children()).index(selection[0])
        self.profile.weekly_tasks[index].completed = not self.profile.weekly_tasks[index].completed
        save_profile(self.profile)
        self.refresh_weekly_tasks()
        self.refresh_stats()
    
    def toggle_daily_task(self):
        selection = self.daily_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to toggle")
            return
        
        index = list(self.daily_tree.get_children()).index(selection[0])
        self.profile.daily_tasks[index].completed = not self.profile.daily_tasks[index].completed
        save_profile(self.profile)
        self.refresh_daily_tasks()
        self.refresh_stats()
    
    def toggle_exam_date(self):
        selection = self.exam_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an exam to toggle")
            return
        
        index = list(self.exam_tree.get_children()).index(selection[0])
        self.profile.exam_dates[index].completed = not self.profile.exam_dates[index].completed
        save_profile(self.profile)
        self.refresh_exam_dates()
        self.refresh_stats()
    
    # Delete methods
    def delete_yearly_goal(self):
        selection = self.yearly_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a goal to delete")
            return
        
        if messagebox.askyesno("Confirm", "Delete this goal?"):
            index = list(self.yearly_tree.get_children()).index(selection[0])
            del self.profile.yearly_goals[index]
            save_profile(self.profile)
            self.refresh_yearly_goals()
            self.refresh_stats()
    
    def delete_monthly_goal(self):
        selection = self.monthly_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a goal to delete")
            return
        
        if messagebox.askyesno("Confirm", "Delete this goal?"):
            index = list(self.monthly_tree.get_children()).index(selection[0])
            del self.profile.monthly_goals[index]
            save_profile(self.profile)
            self.refresh_monthly_goals()
            self.refresh_stats()
    
    def delete_weekly_task(self):
        selection = self.weekly_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to delete")
            return
        
        if messagebox.askyesno("Confirm", "Delete this task?"):
            index = list(self.weekly_tree.get_children()).index(selection[0])
            del self.profile.weekly_tasks[index]
            save_profile(self.profile)
            self.refresh_weekly_tasks()
            self.refresh_stats()
    
    def delete_daily_task(self):
        selection = self.daily_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to delete")
            return
        
        if messagebox.askyesno("Confirm", "Delete this task?"):
            index = list(self.daily_tree.get_children()).index(selection[0])
            del self.profile.daily_tasks[index]
            save_profile(self.profile)
            self.refresh_daily_tasks()
            self.refresh_stats()
    
    def delete_exam_date(self):
        selection = self.exam_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an exam to delete")
            return
        
        if messagebox.askyesno("Confirm", "Delete this exam?"):
            index = list(self.exam_tree.get_children()).index(selection[0])
            del self.profile.exam_dates[index]
            save_profile(self.profile)
            self.refresh_exam_dates()
            self.refresh_stats()
    
    # Edit methods
    def edit_yearly_goal(self):
        """Edit yearly goal progress"""
        selection = self.yearly_tree.selection()
        if not selection:
            return
        
        index = list(self.yearly_tree.get_children()).index(selection[0])
        goal = self.profile.yearly_goals[index]
        
        dialog = EditGoalDialog(self.root, goal)
        if dialog.result:
            goal.title = dialog.result['title']
            goal.description = dialog.result['description']
            goal.due_date = dialog.result['due_date']
            goal.progress = dialog.result['progress']
            save_profile(self.profile)
            self.refresh_yearly_goals()
    
    def edit_yearly_progress(self):
        """Edit yearly goal progress percentage"""
        selection = self.yearly_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a goal")
            return
        
        index = list(self.yearly_tree.get_children()).index(selection[0])
        goal = self.profile.yearly_goals[index]
        
        progress = simpledialog.askinteger("Edit Progress", 
                                          f"Current progress: {goal.progress}%\nNew progress (0-100):",
                                          minvalue=0, maxvalue=100)
        if progress is not None:
            goal.progress = progress
            save_profile(self.profile)
            self.refresh_yearly_goals()
    
    def edit_monthly_goal(self):
        """Edit monthly goal"""
        selection = self.monthly_tree.selection()
        if not selection:
            return
        
        index = list(self.monthly_tree.get_children()).index(selection[0])
        goal = self.profile.monthly_goals[index]
        
        dialog = EditGoalDialog(self.root, goal)
        if dialog.result:
            goal.title = dialog.result['title']
            goal.description = dialog.result['description']
            goal.due_date = dialog.result['due_date']
            goal.month = dialog.result['month']
            save_profile(self.profile)
            self.refresh_monthly_goals()
    
    def edit_weekly_task(self):
        """Edit weekly task"""
        selection = self.weekly_tree.selection()
        if not selection:
            return
        
        index = list(self.weekly_tree.get_children()).index(selection[0])
        task = self.profile.weekly_tasks[index]
        
        dialog = EditTaskDialog(self.root, task)
        if dialog.result:
            task.title = dialog.result['title']
            task.description = dialog.result['description']
            task.due_date = dialog.result['due_date']
            task.week = dialog.result['week']
            save_profile(self.profile)
            self.refresh_weekly_tasks()
    
    def edit_daily_task(self):
        """Edit daily task"""
        selection = self.daily_tree.selection()
        if not selection:
            return
        
        index = list(self.daily_tree.get_children()).index(selection[0])
        task = self.profile.daily_tasks[index]
        
        dialog = EditDailyTaskDialog(self.root, task)
        if dialog.result:
            task.title = dialog.result['title']
            task.description = dialog.result['description']
            task.due_date = dialog.result['due_date']
            task.date = dialog.result['date']
            task.priority = dialog.result['priority']
            save_profile(self.profile)
            self.refresh_daily_tasks()
    
    def edit_exam_date(self):
        """Edit exam date"""
        selection = self.exam_tree.selection()
        if not selection:
            return
        
        index = list(self.exam_tree.get_children()).index(selection[0])
        exam = self.profile.exam_dates[index]
        
        dialog = EditExamDialog(self.root, exam)
        if dialog.result:
            exam.title = dialog.result['subject']
            exam.due_date = dialog.result['due_date']
            exam.subject = dialog.result['subject']
            exam.exam_time = dialog.result['exam_time']
            exam.location = dialog.result['location']
            save_profile(self.profile)
            self.refresh_exam_dates()
    
    def on_closing(self):
        """Handle window closing"""
        save_profile(self.profile)
        self.root.destroy()


# Dialog classes for adding and editing items
class AddGoalDialog(tk.Toplevel):
    def __init__(self, parent, title="Goal"):
        super().__init__(parent)
        self.title(f"Add {title}")
        self.geometry("400x300")
        self.result = None
        
        frame = ttk.Frame(self, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Title:").pack(anchor=tk.W)
        self.title_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.title_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Description:").pack(anchor=tk.W)
        self.desc_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.desc_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Due Date (YYYY-MM-DD):").pack(anchor=tk.W)
        self.due_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.due_var, width=40).pack(anchor=tk.W, pady=5)
        
        if "Monthly" in title:
            ttk.Label(frame, text="Month (YYYY-MM):").pack(anchor=tk.W)
            self.month_var = tk.StringVar()
            ttk.Entry(frame, textvariable=self.month_var, width=40).pack(anchor=tk.W, pady=5)
        elif "Yearly" in title:
            ttk.Label(frame, text="Progress (0-100):").pack(anchor=tk.W)
            self.progress_var = tk.StringVar(value="0")
            ttk.Entry(frame, textvariable=self.progress_var, width=40).pack(anchor=tk.W, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        ttk.Button(button_frame, text="Add", command=self.add_goal).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.LEFT, padx=5)
        
        self.transient(parent)
        self.grab_set()
        parent.wait_window(self)
    
    def add_goal(self):
        title = self.title_var.get()
        if not title:
            messagebox.showwarning("Warning", "Please enter a title")
            return
        
        self.result = {
            'title': title,
            'description': self.desc_var.get(),
            'due_date': self.due_var.get(),
        }
        
        if hasattr(self, 'month_var'):
            self.result['month'] = self.month_var.get()
        if hasattr(self, 'progress_var'):
            self.result['progress'] = int(self.progress_var.get() or 0)
        
        self.destroy()
    
    def cancel(self):
        self.destroy()


class EditGoalDialog(AddGoalDialog):
    def __init__(self, parent, goal):
        self.goal = goal
        super().__init__(parent, "Edit Goal")
        self.title_var.delete(0, tk.END)
        self.title_var.insert(0, goal.title)
        self.desc_var.delete(0, tk.END)
        self.desc_var.insert(0, goal.description)
        self.due_var.delete(0, tk.END)
        self.due_var.insert(0, goal.due_date)
        
        if hasattr(self, 'month_var'):
            self.month_var.delete(0, tk.END)
            self.month_var.insert(0, goal.month)
        if hasattr(self, 'progress_var'):
            self.progress_var.delete(0, tk.END)
            self.progress_var.insert(0, str(goal.progress))


class AddTaskDialog(tk.Toplevel):
    def __init__(self, parent, title="Task"):
        super().__init__(parent)
        self.title(f"Add {title}")
        self.geometry("400x300")
        self.result = None
        
        frame = ttk.Frame(self, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Title:").pack(anchor=tk.W)
        self.title_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.title_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Description:").pack(anchor=tk.W)
        self.desc_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.desc_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Due Date (YYYY-MM-DD):").pack(anchor=tk.W)
        self.due_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.due_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Week (YYYY-WXX):").pack(anchor=tk.W)
        self.week_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.week_var, width=40).pack(anchor=tk.W, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        ttk.Button(button_frame, text="Add", command=self.add_task).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.LEFT, padx=5)
        
        self.transient(parent)
        self.grab_set()
        parent.wait_window(self)
    
    def add_task(self):
        title = self.title_var.get()
        if not title:
            messagebox.showwarning("Warning", "Please enter a title")
            return
        
        self.result = {
            'title': title,
            'description': self.desc_var.get(),
            'due_date': self.due_var.get(),
            'week': self.week_var.get(),
        }
        self.destroy()
    
    def cancel(self):
        self.destroy()


class EditTaskDialog(AddTaskDialog):
    def __init__(self, parent, task):
        self.task = task
        super().__init__(parent, "Edit Task")
        self.title_var.delete(0, tk.END)
        self.title_var.insert(0, task.title)
        self.desc_var.delete(0, tk.END)
        self.desc_var.insert(0, task.description)
        self.due_var.delete(0, tk.END)
        self.due_var.insert(0, task.due_date)
        self.week_var.delete(0, tk.END)
        self.week_var.insert(0, task.week)


class AddDailyTaskDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Add Daily Task")
        self.geometry("400x350")
        self.result = None
        
        frame = ttk.Frame(self, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Title:").pack(anchor=tk.W)
        self.title_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.title_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Description:").pack(anchor=tk.W)
        self.desc_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.desc_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Due Date (YYYY-MM-DD):").pack(anchor=tk.W)
        self.due_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.due_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Date (YYYY-MM-DD):").pack(anchor=tk.W)
        self.date_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.date_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Priority:").pack(anchor=tk.W)
        self.priority_var = tk.StringVar(value="medium")
        ttk.Combobox(frame, textvariable=self.priority_var, 
                    values=['low', 'medium', 'high'], width=37).pack(anchor=tk.W, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        ttk.Button(button_frame, text="Add", command=self.add_task).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.LEFT, padx=5)
        
        self.transient(parent)
        self.grab_set()
        parent.wait_window(self)
    
    def add_task(self):
        title = self.title_var.get()
        if not title:
            messagebox.showwarning("Warning", "Please enter a title")
            return
        
        self.result = {
            'title': title,
            'description': self.desc_var.get(),
            'due_date': self.due_var.get(),
            'date': self.date_var.get(),
            'priority': self.priority_var.get(),
        }
        self.destroy()
    
    def cancel(self):
        self.destroy()


class EditDailyTaskDialog(AddDailyTaskDialog):
    def __init__(self, parent, task):
        self.task = task
        super().__init__(parent)
        self.title("Edit Daily Task")
        self.title_var.delete(0, tk.END)
        self.title_var.insert(0, task.title)
        self.desc_var.delete(0, tk.END)
        self.desc_var.insert(0, task.description)
        self.due_var.delete(0, tk.END)
        self.due_var.insert(0, task.due_date)
        self.date_var.delete(0, tk.END)
        self.date_var.insert(0, task.date)
        self.priority_var.set(task.priority)


class AddExamDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Add Exam Date")
        self.geometry("400x350")
        self.result = None
        
        frame = ttk.Frame(self, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Subject:").pack(anchor=tk.W)
        self.subject_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.subject_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Date (YYYY-MM-DD):").pack(anchor=tk.W)
        self.due_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.due_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Time (HH:MM):").pack(anchor=tk.W)
        self.time_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.time_var, width=40).pack(anchor=tk.W, pady=5)
        
        ttk.Label(frame, text="Location:").pack(anchor=tk.W)
        self.location_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.location_var, width=40).pack(anchor=tk.W, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        ttk.Button(button_frame, text="Add", command=self.add_exam).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.LEFT, padx=5)
        
        self.transient(parent)
        self.grab_set()
        parent.wait_window(self)
    
    def add_exam(self):
        subject = self.subject_var.get()
        if not subject:
            messagebox.showwarning("Warning", "Please enter a subject")
            return
        
        self.result = {
            'subject': subject,
            'due_date': self.due_var.get(),
            'exam_time': self.time_var.get(),
            'location': self.location_var.get(),
        }
        self.destroy()
    
    def cancel(self):
        self.destroy()


class EditExamDialog(AddExamDialog):
    def __init__(self, parent, exam):
        self.exam = exam
        super().__init__(parent)
        self.title("Edit Exam Date")
        self.subject_var.delete(0, tk.END)
        self.subject_var.insert(0, exam.subject)
        self.due_var.delete(0, tk.END)
        self.due_var.insert(0, exam.due_date)
        self.time_var.delete(0, tk.END)
        self.time_var.insert(0, exam.exam_time)
        self.location_var.delete(0, tk.END)
        self.location_var.insert(0, exam.location)
