import socket


def dns_lookup(host):

    if not host.strip():
        raise ValueError("Hostname cannot be empty")

    try:

        results = socket.getaddrinfo(host, None)

        ip_addresses = set()

        for result in results:

            ip = result[4][0]

            ip_addresses.add(ip)

        return sorted(ip_addresses)

    except socket.gaierror:
        raise ValueError("Invalid hostname or DNS resolution failed")