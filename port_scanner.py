import socket

target = "100.90.144.1"

print(f"Scanning target: {target}")

for port in range(1, 65536):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))
    if result == 0:
        print(f"[+] Port {port} is OPEN")

    s.close()




