"""

"""

import socket


from movie_fetcher import MovieFetcher

HOST = "127.0.0.1"
PORT = 65432

def main():
    fetcher = MovieFetcher()
    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_sock.bind((HOST, PORT))
    server_sock.listen(1)
    print(f"[Server] Listening on {HOST}:{PORT} ...")
    conn, addr = server_sock.accept()
    print(f"[Server] Connection accepted from {addr}")

    while True:
        data = conn.recv(1024)

        if not data:
            print("[Server] Client closed the connection.")
            break

        message = data.decode("utf-8").strip()

        print(f"[Server] Received: {message!r}")

        movie = fetcher.fetch_by_title(message)
        if movie:
            reply = movie.__str__()
            print(f"[Server] Movie: {movie!r} found")
        else:
            reply = f"Movie not found: {message}"
        conn.sendall(reply.encode("utf-8"))
        print(f"[Server] Sent:     {reply!r}")

    conn.close()
    server_sock.close()

if __name__ == "__main__":
    main()