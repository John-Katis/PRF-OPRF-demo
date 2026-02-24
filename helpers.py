from setup import p, g
from hashlib import sha256
import secrets, math



def send_bytes(sock, b: bytes):
    sock.send(len(b).to_bytes(4, 'big') + b)



def recv_bytes(sock) -> bytes:
    size = int.from_bytes(sock.recv(4), 'big')
    return sock.recv(size)



def send_int(sock, n: int):
    b = n.to_bytes(256, 'big')
    sock.send(len(b).to_bytes(4, 'big') + b)



def recv_int(sock) -> int:
    size = int.from_bytes(sock.recv(4), 'big')
    data = sock.recv(size)
    return int.from_bytes(data, 'big')



def modinv(a, m):
    """Modular inverse using extended Euclid."""
    return pow(a, -1, m)



def simple_prf_eval(key: int, x: bytes) -> bytes:
    """Server-side PRF: PRF_k(x) = SHA256(k || x)."""
    return sha256(key.to_bytes(32, 'big') + x).digest()



def H1(x: bytes) -> int:
    """Hash produces an element of Group Gp"""
    h = int.from_bytes(sha256(x).digest(), 'big')
    return pow(g, h, p)



def H2(x: bytes, c: int) -> str:
    """Hash produces a 256 bit string"""
    return sha256(x + c.to_bytes(256, 'big')).hexdigest()



def random_scalar_coprime_to_phi(phi: int) -> int:
    """Sample r uniformly from [0, phi-1] such that gcd(r, phi) = 1."""
    while True:
        r = secrets.randbelow(phi - 1) + 1
        if math.gcd(r, phi) == 1:
            return r
