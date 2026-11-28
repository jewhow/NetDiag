import platform
import subprocess


def ping_host(host, count=4):

    if not host.strip():
        return False, "Hostname cannot be empty"

    if not 1 <= count <= 10:
        return False, "Count must be between 1 and 10"

    if platform.system() == "Windows":

        command = ["ping", "-n", str(count), host]

    else:

        command = ["ping", "-c", str(count), host]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15
        )

        return result.returncode == 0, (
            result.stdout or result.stderr
        )

    except FileNotFoundError:

        return False, "Ping command not found"

    except subprocess.TimeoutExpired:

        return False, "Ping timed out"