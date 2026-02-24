import socket
import time
import argparse
from colorama import Back, Style
from setup import p, run_setup
from helpers import (
    send_bytes, send_int, recv_bytes, recv_int, modinv, H1, H2,
    random_scalar_coprime_to_phi, simple_prf_eval
)

PORT = 9000



def prf_local(x: bytes):

    run_setup() # offline phase

    start = time.perf_counter()

    with open("server_key.txt") as f:
        k = int(f.read())

    y = simple_prf_eval(k, x)
    end = time.perf_counter()

    return y.hex(), end - start



def oprf_local(x: bytes):

    run_setup() # offline phase

    start = time.perf_counter()

    with open("server_key.txt") as f:
        k = int(f.read())

    r = random_scalar_coprime_to_phi(phi = p - 1)

    H = H1(x)
    a = pow(H, r, p)
    b = pow(a, k, p)

    r_inv = modinv(r, p - 1)
    c = pow(b, r_inv, p)

    y = H2(x, c)
    end = time.perf_counter()

    return y, end - start



def oprf_network(x: bytes, delay_ms=50):

    start = time.perf_counter()

    r = random_scalar_coprime_to_phi(phi=p - 1)
    H = H1(x)
    a = pow(H, r, p)

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(("localhost", 9000))

    send_int(sock, a)
    print(Back.YELLOW + f"Sent {a} to server" + Style.RESET_ALL)
    
    # delay simulation
    time.sleep(delay_ms / 1000)
    
    b = recv_int(sock)
    print(Back.BLUE + f"Received {b} from server" + Style.RESET_ALL)
    sock.close()

    r_inv = modinv(r, p - 1)
    c = pow(b, r_inv, p)

    y = H2(x, c)
    end = time.perf_counter()
    
    return y, end - start



def prf_network(x: bytes, delay_ms=50):

    start = time.perf_counter()

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(("localhost", 9000))

    sock.sendall(b"PRF!")  # REQUIRED discriminator

    send_bytes(sock, x)
    print(Back.YELLOW + f"Sent {x} to server" + Style.RESET_ALL)

    # delay simulation
    time.sleep(delay_ms / 1000)

    y = recv_bytes(sock)
    print(Back.BLUE + f"Received {y} from server" + Style.RESET_ALL)
    sock.close()

    end = time.perf_counter()
    
    return y.hex(), end - start



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=str,
                        choices=["prf_local", "oprf_local", "oprf_network", "prf_network"])
    parser.add_argument("--msg", type=str, default="hello")
    parser.add_argument("--delay", type=int, default=50)
    args = parser.parse_args()

    x = args.msg.encode()

    if args.mode == "prf_local":
        y, t = prf_local(x)
        print(Back.GREEN + f"PRF local: {y}" + Style.RESET_ALL)
        print(f"Time: {t*1000:.3f} ms")

    if args.mode == "oprf_local":
        y, t = oprf_local(x)
        print(Back.GREEN + f"OPRF local: {y}" + Style.RESET_ALL)
        print(f"Time: {t*1000:.3f} ms")

    elif args.mode == "oprf_network":
        # OPRF network uses send_int + no header
        y, t = oprf_network(x, args.delay)
        print(Back.GREEN + f"OPRF network: {y}" + Style.RESET_ALL)
        print(f"Time: {t*1000:.3f} ms")

    elif args.mode == "prf_network":
        y, t = prf_network(x, args.delay)
        print(Back.GREEN + f"PRF network: {y}")
        print(f"Time: {t*1000:.3f} ms" + Style.RESET_ALL)



if __name__ == "__main__":
    main()
