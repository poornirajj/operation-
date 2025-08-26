import os
import functools
from datetime import datetime

LOG_DIR = "logs"
MAX_ENTRIES = 10

def ensure_log_dir():
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

def get_log_filename(suffix=0):
    date_str = datetime.now().strftime("%Y-%m-%d")
    if suffix == 0:
        return os.path.join(LOG_DIR, f"{date_str}.log")
    else:
        return os.path.join(LOG_DIR, f"{date_str}_{suffix}.log")

def count_lines(filename):
    if not os.path.exists(filename):
        return 0
    with open(filename, "r") as f:
        return sum(1 for _ in f)

def log_rotate():
    suffix = 0
    while True:
        filename = get_log_filename(suffix)
        lines = count_lines(filename)
        if lines < MAX_ENTRIES:
            return filename
        suffix += 1

def system_log_tracker(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        ensure_log_dir()
        log_file = log_rotate()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] Function '{func.__name__}' was called.\n"
        with open(log_file, "a") as f:
            f.write(log_entry)
        return func(*args, **kwargs)
    return wrapper

# Example usage
@system_log_tracker
def my_critical_function():
    print("Function running...")

if __name__ == "__main__":
    for _ in range(25):  # Call function multiple times to test rotation
        my_critical_function()
