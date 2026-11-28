from .ping import ping_host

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
            print("Ping Test selected")
            host = input("Enter hostname: ")

            success, result = ping_host(host)

            if success:
                    print("[+] Host is reachable")
            else:
                    print("[-] Ping failed")
                    
            print(result)

        elif choice == "2":
            print("DNS Lookup selected")

        elif choice == "3":
            print("Traceroute selected")

        elif choice == "4":
            print("Port Checker selected")

        elif choice == "5":
            print("Network Information selected")

        elif choice == "6":
            print("Exiting NetDiag...")
            break

        else:
            print("Invalid option. Try again.")
    
if __name__ == "__main__":
    main()
