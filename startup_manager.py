import os
import sys
import subprocess

if os.name == "nt":
    import winreg


RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
VALUE_NAME = "ChangpeiAutoSign"


def startup_command():
    """Build a quoted command that launches the desktop app without a console."""
    if getattr(sys, "frozen", False):
        executable = sys.executable
        script_args = []
    else:
        executable = sys.executable
        if executable.lower().endswith("python.exe"):
            candidate = executable[:-10] + "pythonw.exe"
            if os.path.exists(candidate):
                executable = candidate
        script = os.path.abspath(sys.argv[0])
        script_args = [script]

    return subprocess.list2cmdline([executable, *script_args])


def is_startup_enabled():
    if os.name != "nt":
        return False
    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_READ
        ) as key:
            value, _ = winreg.QueryValueEx(key, VALUE_NAME)
            return bool(value)
    except FileNotFoundError:
        return False


def set_startup_enabled(enabled):
    if os.name != "nt":
        raise OSError("开机自启动仅支持 Windows。")

    with winreg.CreateKey(
        winreg.HKEY_CURRENT_USER, RUN_KEY
    ) as key:
        if enabled:
            winreg.SetValueEx(
                key, VALUE_NAME, 0, winreg.REG_SZ, startup_command()
            )
        else:
            try:
                winreg.DeleteValue(key, VALUE_NAME)
            except FileNotFoundError:
                pass

    return is_startup_enabled()
