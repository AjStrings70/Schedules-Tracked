from dataclasses import dataclass, asdict, field
from typing import List
from datetime import datetime

@dataclass
class Task:
    """Base task class with completion tracking"""
    id: str
    title: str
    description: str
    completed: bool = False
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    due_date: str = ""
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data: dict):
        return Task(**data)


@dataclass
class YearlyGoal(Task):
    """Yearly goal with progress tracking"""
    progress: int = 0  # Percentage 0-100
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data: dict):
        return YearlyGoal(**data)


@dataclass
class MonthlyGoal(Task):
    """Monthly goal with month tracking"""
    month: str = ""  # Format: "2026-06"
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data: dict):
        return MonthlyGoal(**data)


@dataclass
class WeeklyTask(Task):
    """Weekly task with week tracking"""
    week: str = ""  # Format: "2026-W23"
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data: dict):
        return WeeklyTask(**data)


@dataclass
class DailyTask(Task):
    """Daily task with priority"""
    priority: str = "medium"  # low, medium, high
    date: str = ""  # Format: "2026-06-08"
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data: dict):
        return DailyTask(**data)


@dataclass
class ExamDate(Task):
    """Exam date with subject and time"""
    subject: str = ""
    exam_time: str = ""  # Format: "HH:MM"
    location: str = ""
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data: dict):
        return ExamDate(**data)


@dataclass
class StudentProfile:
    """Student profile containing all goals and tasks"""
    name: str
    yearly_goals: List[YearlyGoal] = field(default_factory=list)
    monthly_goals: List[MonthlyGoal] = field(default_factory=list)
    weekly_tasks: List[WeeklyTask] = field(default_factory=list)
    daily_tasks: List[DailyTask] = field(default_factory=list)
    exam_dates: List[ExamDate] = field(default_factory=list)
    
    def to_dict(self):
        return {
            "name": self.name,
            "yearly_goals": [g.to_dict() for g in self.yearly_goals],
            "monthly_goals": [g.to_dict() for g in self.monthly_goals],
            "weekly_tasks": [t.to_dict() for t in self.weekly_tasks],
            "daily_tasks": [t.to_dict() for t in self.daily_tasks],
            "exam_dates": [e.to_dict() for e in self.exam_dates],
        }
    
    @staticmethod
    def from_dict(data: dict):
        return StudentProfile(
            name=data.get("name", "Student"),
            yearly_goals=[YearlyGoal.from_dict(g) for g in data.get("yearly_goals", [])],
            monthly_goals=[MonthlyGoal.from_dict(g) for g in data.get("monthly_goals", [])],
            weekly_tasks=[WeeklyTask.from_dict(t) for t in data.get("weekly_tasks", [])],
            daily_tasks=[DailyTask.from_dict(t) for t in data.get("daily_tasks", [])],
            exam_dates=[ExamDate.from_dict(e) for e in data.get("exam_dates", [])],
        )
