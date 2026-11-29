from .ping import ping_host
from .dns import dns_lookup
from .traceroute import trace_route
from .port_check import check_tcp_port
from .network_info import get_network_info

def main():
    while True:

        print("/n==============================")
        print("       NetDiag v1.0")
        print(" Network Diagnostics Tool")
        print("==============================")

        print("1. Ping Test")
        print("2. DNS Lookup")
        print("3. Traceroute")
        print("4. Port Checker")
        print("5. Network Information")
        print("6. Exit")

        choice = input("Select option: ")

        if choice == "1":
            host = input("Enter hostname: ")

            success, result = ping_host(host)

            if success:
                    print("[+] Host is reachable")
            else:
                    print("[-] Ping failed")
                    
            print(result)

        elif choice == "2":
            host = input("Enter hostname: ")

            try:

                addresses = dns_lookup(host)

                print("\nDNS Lookup Results:")

                for ip in addresses:
                    print(f"[+] {ip}")

            except ValueError as error:

                print(f"[-] Error: {error}")

        elif choice == "3":
            host = input("Enter hostname: ")

            try:
                result = trace_route(host)
                print("\n--- TRACEROUTE RESULT ---")
                print(result)

            except Exception as error:
                print(f"Traceroute error: {error}")

        elif choice == "4":
            host = input("Enter hostname: ")

            try:
                port = int(input("Enter port: "))

                is_open = check_tcp_port(host, port)

                print("PORT OPEN" if is_open else "PORT CLOSED")

            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "5":
            try:
                info = get_network_info()

                print("\n--- NETWORK INFORMATION ---")
                print(f"Hostname: {info['hostname']}")
                print(f"IP Addresses: {', '.join(info['ip_addresses'])}")

            except Exception as error:
                print(f"Network information error: {error}")

        elif choice == "6":
            print("Exiting NetDiag...")
            break

        else:
            print("Invalid option. Try again.")
    
if __name__ == "__main__":
    main()
