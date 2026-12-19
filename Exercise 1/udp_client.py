"""
AUTHOR: MARCIANO MATTIA FELICE
DATE: 19/12/2026
CLASS: 5Ei

The assignment required to modify the code shared by
the prof to make it able to remember a counter for every
'PING' that is sent by the client

I altered only the server's source code and kept the client untouched
"""

import socket
import time


HOST = "127.0.0.1"
PORT = 65433
BUFFER_SIZE = 1024


def main() -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(2.0)

    print(f"[Client] UDP socket ready. Will send to {HOST}:{PORT}\n")

    for i in range(1, 6):
        message = "PING"
        print(f"[Client] Send #{i}: {message!r}")
        sock.sendto(message.encode("utf-8"), (HOST, PORT))

        try:
            data, server_addr = sock.recvfrom(BUFFER_SIZE)
            reply = data.decode("utf-8")
            print(f"[Client] Reply from {server_addr}: {reply!r}")

        except socket.timeout:
            print(f"[Client] Timeout — no reply received for ping #{i}")

        time.sleep(0.5)

    print("\n[Client] Done. Closing socket.")
    sock.close()

if __name__ == "__main__":
    main()