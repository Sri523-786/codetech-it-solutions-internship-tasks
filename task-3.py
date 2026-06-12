import socket
import requests

while True:
    print("\n1.Port Scan")
    print("2.DNS Lookup")
    print("3.Header Check")
    print("4.Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        host = input("Enter Host: ")
        for port in [21, 22, 80, 443]:
            if socket.socket().connect_ex((host, port)) == 0:
                print(f"Port {port} OPEN")

    elif choice == "2":
        domain = input("Enter Domain: ")
        print("IP:", socket.gethostbyname(domain))

    elif choice == "3":
        url = input("Enter URL: ")
        r = requests.get(url)

        for h in ["Content-Security-Policy",
                  "X-Frame-Options",
                  "Strict-Transport-Security"]:

            if h in r.headers:
                print(f"✓ {h}")
            else:
                print(f"✗ {h}")

    elif choice == "4":
        break

    else:
        print("Invalid Choice")