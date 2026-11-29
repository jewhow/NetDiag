import platform
import subprocess


def trace_route(host, max_hops=12):

    if not 1 <= max_hops <= 30:
        return False, "Invalid maximum number of hops"

    if platform.system() == "Windows":

        command = [
            "tracert",
            "-d",
            "-h", str(max_hops),
            "-w", "1000",
            host
        ]

    else:

        command = [
            "traceroute",
            "-n",
            "-m", str(max_hops),
            "-w", "1",
            host
        ]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=max_hops * 2 + 5
        )

        return result.returncode == 0, (
            result.stdout or result.stderr
        )

    except FileNotFoundError:

        return False, "Traceroute utility is not installed"

    except subprocess.TimeoutExpired:

        return False, "Traceroute timed out"