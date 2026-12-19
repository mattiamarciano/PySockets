"""
AUTHOR: MARCIANO MATTIA FELICE
DATE: 19/12/2026
CLASS: 5Ei



UDP gives you no delivery guarantee,
but on localhost packets are almost never lost.
Simulate an unreliable network by adding a DROP_PROBABILITY
constant (e.g. 0.3 for 30%) to the UDP server.
Before sending each PONG, draw a random number with random.random();
if it is below DROP_PROBABILITY, skip the sendto()
call and print "[Server] Dropped reply (simulated loss)" instead.

On the client side, make sure the socket.timeout handler prints a
meaningful message and that the client continues to the next ping
rather than crashing. Observe how the timeout mechanism becomes essential
once packet loss is introduced.


I implemented a constant equal to 0.3 to determine if a packet has to be simulated as a loss,
based on a random number between 0 and 1, if the generated number is lower than the constant
the packet simulates a loss and skips the sendto()

First I created 2 different functions:
1. to determine if a packet has to be simulated as a loss, it needs a number as a parameter and returns
true if the number is lower than the constant, if so it has to be simulated as a loss

2. to generate a random number between 0 and 1, using the random library


the main function is altered by doing a check on the random number and if it has to drop,
the main skips the function to send the result to the client and skips the current iteration

"""

import random
import socket


HOST = "127.0.0.1"
PORT = 65433
DROP_PROBABILITY = 0.3


def has_to_drop(rand: float) -> bool:
    return rand < DROP_PROBABILITY


def generate_random() -> float:
    return random.random()


def main() -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))

    print(f"[Server] Listening for UDP datagrams on {HOST}:{PORT} ...")
    print("[Server] Press Ctrl+C to stop.\n")

    while True:
        data, client_addr = sock.recvfrom(1024)
        message = data.decode("utf-8").strip()
        print(f"[Server] Received {message!r} from {client_addr}")

        reply = "PONG" if message == "PING" else f"Unknown: {message!r}"
        if has_to_drop(generate_random()):
            print("[Server] Dropped reply (simulated loss)")
            continue

        sock.sendto(reply.encode("utf-8"), client_addr)
        print(f"[Server] Sent {reply!r} back to {client_addr}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[Server] Stopped.")