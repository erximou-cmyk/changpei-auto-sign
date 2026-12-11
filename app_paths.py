"""Writable paths; legacy direct scripts retain their original data."""
import os
import sys
from pathlib import Path
APP_NAME = "ChangpeiAutoSign"
SOURCE_DIR = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local") / APP_NAME

def runtime_paths():
    root = DATA_DIR if getattr(sys, "frozen", False) or os.environ.get("CHANGPEI_SHARED_DATA") == "1" else SOURCE_DIR
    return root / "browser_profile", root / "logs", root / ".session.lock"

def ensure_user_data():
    profile, logs, lock = runtime_paths()
    profile.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    return profile.parent

# Resolve at import, after the launcher selects its mode.
PROFILE_DIR, LOG_DIR, LOCK_FILE = runtime_paths()
CONFIG_FILE = DATA_DIR / "config.json"
