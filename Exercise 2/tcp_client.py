"""
AUTHOR: MARCIANO MATTIA FELICE
DATE: 18/12/2026
CLASS: 5Ei


The client file is kept the same and only the server is modified
"""



import socket
import time

HOST = "127.0.0.1"
PORT = 65432

def main() -> None:
    client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_sock.connect((HOST, PORT))
    print(f"[Client] Connected to {HOST}:{PORT}")

    for i in range(1, 6):
        message = "PING"
        print(f"\n[Client] Send #{i}: {message!r}")
        client_sock.sendall(message.encode("utf-8"))
        data = client_sock.recv(1024)
        reply = data.decode("utf-8")
        print(f"[Client] Reply:    {reply!r}")
        time.sleep(0.5)

    print("\n[Client] All pings sent. Closing connection.")
    client_sock.close()

if __name__ == "__main__":
    main()