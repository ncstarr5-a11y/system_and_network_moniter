import os
import subprocess
import psutil

# Control Module for System Operations
def set_env_var(key, value):
    os.environ[key] = value
def change_process_priority(pid, priority):
    try:
        p = psutil.Process(pid)
        p.nice(priority)
        return f"Priority of {pid} set to {priority}"
    except Exception as e:
        return f"Error: {e}"
def run_command(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)
