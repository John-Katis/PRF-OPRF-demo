import socket
from colorama import Back, Style
from helpers import recv_int, send_int, send_bytes, recv_bytes, simple_prf_eval
from setup import p, run_setup

PORT = 9000

def main():
    
    run_setup() # offline phase

    with open("./server_key.txt") as f:
        k = int(f.read())

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("localhost", PORT))
    s.listen(1)
    print(Back.BLUE + f"Server listening on {PORT}" + Style.RESET_ALL)

    while True:
        conn, addr = s.accept()
        print(Back.MAGENTA + "Client connected" + Style.RESET_ALL)

        # Peek into first 4 bytes to detect protocol type
        header = conn.recv(4, socket.MSG_PEEK)

        if header == b"PRF!":
            conn.recv(4) # discard header - only required here
            x = recv_bytes(conn)
            print(Back.YELLOW + f"Received {x} from client" + Style.RESET_ALL)
            
            y = simple_prf_eval(k, x)
            send_bytes(conn, y)
            print(Back.BLUE + f"Sent {y} to client" + Style.RESET_ALL)
        else:
            a = recv_int(conn)
            print(Back.YELLOW + f"Received {a} from client" + Style.RESET_ALL)
           
            b = pow(a, k, p)
            send_int(conn, b)
            print(Back.BLUE + f"Sent {b} to client" + Style.RESET_ALL)

        conn.close()

if __name__ == "__main__":
    main()
    