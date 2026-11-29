import socket

def check_tcp_port(host, port, timeout=3):

    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535")

    try:

        with socket.create_connection(
            (host, port),
            timeout=timeout
        ):
            return True

    except OSError:

        return False