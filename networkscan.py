import os, socket
"""
NOTE: The average time of a classic scan is 2 minutes.
"""
class f:
    red = "\033[31m"
    black = "\033[30m"
    green = "\033[32m"
    yellow = "\033[33m"
    blue = "\033[34m"
    purple = "\033[35m"

def scan():
    ip = socket.gethostbyname(socket.gethostname())
    base = ".".join(ip.split(".")[:3])
    for i in range(1, 255):
        test = os.system(f"ping -n 1 -w 100 {base}.{i} > nul")

        if test == 0:
            print(f.green + f"[+] {base}.{i}")


def arpscan():
    f.green
    os.system('arp -a')
