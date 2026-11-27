"""Complete failure outside 4..7 for the single L11063 coefficient.

This does not obstruct another coefficient, other offsets, finite-run clock
reallocation, or an ordinary-source argument. It makes the table's limit exact.
"""
from support import need
from fractions import Fraction as F
from inverse_lattice import transfer
from arithmetic import GSTAR
K = 33143374183477518
A = 3 ** 25

def prefix(Y, n):
    q = F(A * Y - K, 251 * A)
    clock = 0
    word = []
    for _ in range(n):
        v = 3 * q + 1
        need(v and v.denominator % 2 == 1, 'v and v.denominator % 2 == 1')
        e = (abs(v.numerator) & -abs(v.numerator)).bit_length() - 1
        need(e >= 1, 'e >= 1')
        q = v / 2 ** e
        clock += e
        word.append(e)
    return (q, clock, word)

def main():
    q, C, w = prefix(27781, 22)
    need(q == 7 and C == 38 and (C - 22 == 16), 'q == 7 and C == 38 and (C - 22 == 16)')
    print('lower offset prefix', w, 'endpoint', q, 'clock', C)
    for l in range(8, 42):
        need(transfer(l, K, 27781) is None, 'transfer(l, K, 27781) is None')
    q, C, w = prefix(29287, 21)
    need(q == -1 and C == 34, 'q == -1 and C == 34')
    print('upper offset prefix', w, 'endpoint', q, 'clock', C)
    mod = 2 ** 41
    z = (-K * GSTAR * pow(3, -63, mod) - 1) % mod
    cur = z
    clock = 0
    word = []
    for i in range(38):
        value = 3 * cur + 1
        e = (value & -value).bit_length() - 1
        clock += e
        cur = value >> e
        word.append(e)
        if clock > 40:
            break
    need(clock > 40, 'clock > 40')
    print('upper fixed suffix residue', z, 'failure after', len(word), 'odd steps, clock', clock)
    for l in range(8, 38):
        need(transfer(l, K, 29287) is None, 'transfer(l, K, 29287) is None')
    print('All l>=8 fail from both anchors at this coefficient and fixed block totals.')
