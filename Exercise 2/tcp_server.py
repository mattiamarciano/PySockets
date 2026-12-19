"""

AUTHOR: MARCIANO MATTIA FELICE
DATE: 19/12/2026
CLASS: 5Ei




The current TCP server handles exactly one client and then exits.
 Modify it so that it can serve multiple clients one after another
 (sequential, not parallel): after a client disconnects, the server
 should go back to calling accept() and wait for the next one.
 Add a server_running flag or a maximum number of clients so the
 server still has a clean way to stop.

As a bonus challenge, use Python's threading module to handle multiple
clients at the same time: each call to accept() should spawn a new Thread
that handles that client, while the main thread immediately
goes back to accept().



To handle multiple client i created a new function called handle_client that
receives a conncetio as a parameter and handle the requests in a cicle then prints
the recived content and outputs to the client the elaborated data

To monitor the execution of the server i introfuced a new variabble called server_running
to check if the server is on and working, it handles clients indefinitely until the server
stops because of a keyboard interrupt,  the threading class is needed to create new threads
that need the handle_client function and the connection as parameters

"""

import socket
import threading

HOST = "127.0.0.1"
PORT = 65432

"""
method to handle the clients in a while cycle and outputs the elaborated response
(i mainted the logic the same from the base source codes), then the connection is closed
"""

def handle_client(conn):
    while True:
        data = conn.recv(1024)
        if not data:
            print("[Server] Client closed the connection.")
            break
        message = data.decode("utf-8")
        print(f"[Server] Received: {message!r}")
        reply = "PONG" if message == "PING" else f"Unknown message: {message!r}"
        conn.sendall(reply.encode("utf-8"))
        print(f"[Server] Sent:     {reply!r}")
    conn.close()


def main() -> None:
    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_sock.bind((HOST, PORT))
    server_sock.listen(1)
    print(f"[Server] Listening on {HOST}:{PORT} ...")

    print("[Server] Press Ctrl+C to stop.")


    """
    in the main function a new variable to check the state of the server 
    is introduced and whie the server is running it handles in parallel all 
    the clients in a try-except block that ends in case of a keyboardInterrupt
    """
    server_running = True
    while server_running:
        try:
            conn, addr = server_sock.accept()
            print(f"[Server] Connection accepted from {addr}")
            threading.Thread(target=handle_client, args=(conn,)).start()
        except KeyboardInterrupt:
            server_running = False

    server_sock.close()
    print("\n[Server] Stopped.")

if __name__ == "__main__":
    main()