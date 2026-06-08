import json
import os
from typing import Optional
from models import StudentProfile

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "student_profile.json")


def ensure_data_directory():
    """Create data directory if it doesn't exist"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


def load_profile(name: str = "Student") -> StudentProfile:
    """Load student profile from JSON file"""
    ensure_data_directory()
    
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
                return StudentProfile.from_dict(data)
        except (json.JSONDecodeError, KeyError):
            print("Warning: Could not load profile, creating new one")
            return StudentProfile(name=name)
    
    return StudentProfile(name=name)


def save_profile(profile: StudentProfile) -> bool:
    """Save student profile to JSON file"""
    ensure_data_directory()
    
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(profile.to_dict(), f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving profile: {e}")
        return False


def get_profile_path() -> str:
    """Get the full path to the profile data file"""
    return os.path.abspath(DATA_FILE)


def backup_profile(profile: StudentProfile, backup_name: str = "backup") -> bool:
    """Create a backup of the current profile"""
    ensure_data_directory()
    
    backup_file = os.path.join(DATA_DIR, f"student_profile_{backup_name}.json")
    try:
        with open(backup_file, 'w') as f:
            json.dump(profile.to_dict(), f, indent=2)
        print(f"Profile backed up to {backup_file}")
        return True
    except Exception as e:
        print(f"Error creating backup: {e}")
        return False
