"""
AUTHOR: MARCIANO MATTIA FELICE
DATE: 19/12/2026
CLASS: 5Ei

The client is the code shared by the prof, it already handles the timeout and
continues to the next ping. I only changed the message printed on timeout,
to make clear that the packet was probably lost
"""

import socket
import time


HOST = "127.0.0.1"
PORT = 65433


def main() -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(2.0)
    print(f"[Client] UDP socket ready. Will send to {HOST}:{PORT}\n")

    for i in range(1, 6):
        message = "PING"
        print(f"[Client] Send #{i}: {message!r}")
        sock.sendto(message.encode("utf-8"), (HOST, PORT))

        try:
            data, server_addr = sock.recvfrom(1024)
            reply = data.decode("utf-8")
            print(f"[Client] Reply from {server_addr}: {reply!r}")

        except socket.timeout:
            print(f"[Client] Timeout: no reply to ping #{i} after 2 seconds, "
                  "the packet was probably lost. Continuing to the next ping")

        time.sleep(0.5)

    print("\n[Client] Done. Closing socket.")
    sock.close()


if __name__ == "__main__":
    main()