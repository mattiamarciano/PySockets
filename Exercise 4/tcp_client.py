"""
AUTHOR: MARCIANO MATTIA FELICE
DATE: 19/12/2026
CLASS: 5Ei

The client starts from the code shared by the prof: it asks the user for
a movie title, sends it to the server and prints the info received
"""

import socket


HOST = "127.0.0.1"
PORT = 65432


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_sock:
        client_sock.connect((HOST, PORT))
        print(f"[Client] Connected to {HOST}:{PORT}")

        while True:
            title = input("\nMovie title (press Enter to exit): ").strip()
            if not title:
                break

            client_sock.sendall(title.encode("utf-8"))
            data = client_sock.recv(4096)
            if not data:
                print("[Client] Server closed the connection.")
                break

            print(f"\n{data.decode('utf-8')}")

    print("[Client] Connection closed.")


if __name__ == "__main__":
    try:
        main()
    except ConnectionRefusedError:
        print("[Client] Server not reachable: start tcp_server.py first.")
    except KeyboardInterrupt:
        print("\n[Client] Stopped.")
