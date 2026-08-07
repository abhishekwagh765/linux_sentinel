import subprocess
import psutil


def run_command(command):
    """Run a Linux command and return its output."""
    try:
        result = subprocess.check_output(
            command,
            shell=True,
            text=True
        )
        return result.strip()
    except Exception as e:
        return f"Error: {e}"


# -------------------------
# System Information
# -------------------------

def get_hostname():
    return run_command("hostname")


def get_os():
    return run_command("grep PRETTY_NAME /etc/os-release | cut -d= -f2")


def get_kernel():
    return run_command("uname -r")


def get_architecture():
    return run_command("uname -m")


def get_uptime():
    return run_command("uptime -p")


# -------------------------
# Resource Usage
# -------------------------

def get_cpu_usage():
    return f"{psutil.cpu_percent(interval=1)} %"


def get_memory_usage():
    memory = psutil.virtual_memory()

    return {
        "Total": f"{round(memory.total / (1024**3),2)} GB",
        "Used": f"{round(memory.used / (1024**3),2)} GB",
        "Available": f"{round(memory.available / (1024**3),2)} GB",
        "Usage": f"{memory.percent}%"
    }


def get_disk_usage():
    disk = psutil.disk_usage('/')

    return {
        "Total": f"{round(disk.total / (1024**3),2)} GB",
        "Used": f"{round(disk.used / (1024**3),2)} GB",
        "Free": f"{round(disk.free / (1024**3),2)} GB",
        "Usage": f"{disk.percent}%"
    }


# -------------------------
# Users
# -------------------------

def get_logged_users():
    return run_command("who")
