import subprocess
import psutil


def run_command(command):
    try:
        result = subprocess.check_output(
            command,
            shell=True,
            text=True,
            stderr=subprocess.STDOUT
        )
        return result.strip()

    except Exception as e:
        return f"Error: {e}"


# -------------------------
# System Information
# -------------------------

def system_info():

    info = {}

    info["Hostname"] = run_command("hostname")
    info["OS"] = run_command("cat /etc/os-release | grep PRETTY_NAME")
    info["Kernel"] = run_command("uname -r")
    info["Architecture"] = run_command("uname -m")
    info["Uptime"] = run_command("uptime -p")

    return info


# -------------------------
# CPU
# -------------------------

def cpu_usage():

    return f"{psutil.cpu_percent()} %"


# -------------------------
# Memory
# -------------------------

def memory_usage():

    memory = psutil.virtual_memory()

    return {
        "Total": f"{memory.total // (1024**3)} GB",
        "Used": f"{memory.used // (1024**3)} GB",
        "Available": f"{memory.available // (1024**3)} GB",
        "Usage": f"{memory.percent}%"
    }



# -------------------------
# Disk
# -------------------------

def disk_usage():

    disk = psutil.disk_usage("/")

    return {
        "Total": f"{disk.total // (1024**3)} GB",
        "Used": f"{disk.used // (1024**3)} GB",
        "Free": f"{disk.free // (1024**3)} GB",
        "Usage": f"{disk.percent}%"
    }



# -------------------------
# Logged Users
# -------------------------

def logged_users():

    return run_command("who")



# -------------------------
# Open Ports
# -------------------------

def open_ports():

    return run_command("ss -tuln")



# -------------------------
# Firewall Status
# -------------------------

def firewall_status():

    status = run_command("ufw status")

    if "active" in status.lower():

        return "Firewall is ACTIVE"

    else:

        return "Firewall is NOT ACTIVE"



# -------------------------
# SSH Security Check
# -------------------------

def ssh_check():

    checks = {}


    # SSH service status

    service = run_command(
        "systemctl is-active ssh"
    )


    if service == "active":

        checks["SSH Service"] = "Running"

    else:

        checks["SSH Service"] = "Not Running"



    # Root login

    root = run_command(
        "grep PermitRootLogin /etc/ssh/sshd_config"
    )


    if "no" in root.lower():

        checks["Root Login"] = "Disabled"

    else:

        checks["Root Login"] = "Enabled"



    # Password authentication

    password = run_command(
        "grep PasswordAuthentication /etc/ssh/sshd_config"
    )


    if "no" in password.lower():

        checks["Password Authentication"] = "Disabled"

    else:

        checks["Password Authentication"] = "Enabled"



    return checks
