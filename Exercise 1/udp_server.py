"""

AUTHOR: MARCIANO MATTIA FELICE
DATE: 19/12/2026
CLASS: 5Ei


I adapted the server to be able to store a counter that
remembers the number of 'PING' that the client has sent

To do so i decided to implement a text file that stores the counter
variable and, using due different functions, if the client sends a
string equal to 'PING' the counter is then incremented, but the reading
happens only at the beginning of the whole process


To read and write to the text file i implemented a constant PATH that
contains the local path to the text file

"""


import socket



# the exercises required to update the source
# files to make them able to store a counter to
# then print to the client for every 'PONG' that is sent


# i decided to use a file to store the value of the counter and to
# check for every 'PING' that the server receives and update the counter


#i kept the rest of the code the same as the one provided by the prof
HOST = "127.0.0.1"
PORT = 65433
# constant that contains the path to the file containing the counter
PATH = "counter.txt"

#function to read the counter from the file
def read_counter() -> int:
    with open(PATH, "r") as f:
        return int(f.read())


#function to save the counter to file
def save_counter() -> None:
    with open(PATH, "w") as f:
        f.write(str(read_counter()))

def main() -> None:
    counter = read_counter() or 0
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    sock.bind((HOST, PORT))

    print(f"[Server] Listening for UDP datagrams on {HOST}:{PORT} ...")
    print("[Server] Press Ctrl+C to stop.\n")

    while True:
        data, client_addr = sock.recvfrom(1024)
        message = data.decode("utf-8").strip()
        print(f"[Server] Received {message!r} from {client_addr}")

        #check for every 'PING' and reply with a string like 'PONG #1'
        # with the number being the increment counter, that is then saved to the file
        if message == "PING":
            counter = counter + 1
            reply = f"PONG #{counter}"
            save_counter()
        else:
            reply = f"Unknown: {message!r}"


        sock.sendto(reply.encode("utf-8"), client_addr)
        print(f"[Server] Sent {reply!r} back to {client_addr}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[Server] Stopped.")