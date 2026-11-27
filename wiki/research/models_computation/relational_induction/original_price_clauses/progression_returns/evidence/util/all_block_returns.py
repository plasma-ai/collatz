"""Parameterized exact return for every q>=1 on the EEEE OOEO escape guard."""
from .common import require
from .progression_return import affine, end
D = 'EEEEOOEO'

def word8(r):
    x = r or 256
    w = ''
    for _ in range(8):
        w += 'O' if x % 2 else 'E'
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
    return w

def row(q):
    residue = (183 * pow(3, q - 2, 256) - 1) % 256
    H = word8(residue)
    A, C, den = affine(H)
    k = H.count('O')
    e = q + k - 5
    require(e >= 0, 'e >= 0')
    bb = C - 3 ** k - 179 * 3 ** e
    require(bb % 256 == 0, 'bb % 256 == 0')
    return {'q_mod64': q % 64, 'H': H, 'k': k, 'C': C, 'head_residue': residue, 'example_q': q, 'exponent': e, 'offset': bb // 256}

def verify(q):
    R = row(q)
    z0 = 183 * pow(3 ** (2 * q + 2), -1, 256) % 256
    for lift in (0, 1, 10):
        z = z0 + 256 * lift
        u = (1 << 3 * q) * z - 1
        X = 3 ** (2 * q + 2) * z - 7
        require(X % 256 == 176, 'X % 256 == 176')
        Z = (3 ** (2 * q + 5) * z + 179) // 256
        Y = (3 ** (3 * q + R['k']) * z + R['C'] - 3 ** R['k']) // 256
        require(Y == 3 ** R['exponent'] * Z + R['offset'] and Y > 2, "Y == 3 ** R['exponent'] * Z + R['offset'] and Y > 2")
        require(end(9 * u + 2, 'OEO' * q + D) == Z, "end(9 * u + 2, 'OEO' * q + D) == Z")
        require(end(u, 'O' * (3 * q) + R['H']) == Y, "end(u, 'O' * (3 * q) + R['H']) == Y")
    return R

def main():
    table = [row(q) for q in range(1, 65)]
    for q in range(1, 193):
        R = verify(q)
        T = table[(q - 1) % 64]
        require((R['H'], R['k'], R['C']) == (T['H'], T['k'], T['C']), "(R['H'], R['k'], R['C']) == (T['H'], T['k'], T['C'])")
    for q in (256, 1000):
        verify(q)
    return {'table': table, 'checked_q': 194, 'first_cases': [row(q) for q in range(1, 6)]}
