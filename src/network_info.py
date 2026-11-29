import socket


def get_network_info():

    hostname = socket.gethostname()

    try:

        addresses = socket.getaddrinfo(
            hostname,
            None
        )

        ip_addresses = sorted({
            item[4][0]
            for item in addresses
        })

    except socket.gaierror:

        ip_addresses = []

    return {
        "hostname": hostname,
        "ip_addresses": ip_addresses
    }