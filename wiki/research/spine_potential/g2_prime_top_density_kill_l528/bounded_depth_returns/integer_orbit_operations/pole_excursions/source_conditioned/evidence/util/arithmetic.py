"""Self-contained exact helpers for the bad-chain selection test.

Uses the retained carry certificate beside the pole-excursion owner.
The word recurrence and every division are recomputed.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker

CHECKER = Checker(quiet=True)
COVER_PATH = (Path(__file__).resolve().parents[3]
              / 'evidence/assets/carry_cover.json')
ESCAPES = {0: ('0000011001', '1100010000'), -4: ('00101101', '10101100')}
U18, Z18 = '111110100000000011', '000111111100010000'


def need(c, label):
    if not CHECKER.check(label, bool(c)):
        raise RuntimeError(label)


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def data(bits):
    carry = 0
    for i, b in enumerate(bits):
        if b == '1':
            carry = 3 * carry + (1 << i)
    return len(bits), bits.count('1'), carry


def residue(bits):
    L, O, C = data(bits)
    return -C * pow(3**O, -1, 1 << L) % (1 << L)


def carry_path(state, u, z):
    need(len(u) == len(z), 'equal lengths')
    d, b = state
    for ee, ff in zip(u, z):
        e, f = int(ee), int(ff)
        need(e == b % 2, 'carry input parity')
        k = max(-d, 0)
        dn = d + f - e
        kn = max(-dn, 0)
        ex = f + kn - k
        need(ex >= 0, 'integral ternary coefficient')
        num = 3**ex * b + 32 * f * 3**kn - 17 * e * 3**max(dn, 0)
        need(num % 2 == 0, 'carry division')
        d, b = dn, num // 2
    return d, b


def load_cover():
    rows = json.loads(COVER_PATH.read_text())
    need([w['residue'] for w in rows] == list(range(1024)), 'cover rows')
    return {w['residue']: w for w in rows}


def policy(b, cover):
    row = cover[b % 1024]
    num = 3**row['O'] * b + row['C']
    need(num % 1024 == 0, 'policy division')
    return num // 1024, row


def closed_loop(r, cover):
    """The canonical L4605 closed P->P word pair U_r, Z_r."""
    need(r >= 2, 'parameter')
    d, b = 2*r-1, 65*3**(2*r-1)-32
    u, z = '1'+'111100'*r, '0'+'1'*(6*r)
    need(carry_path((0, -15), u, z) == (d, b), 'prefix formula')
    tail = []
    while d:
        need(b % 3 != 0, 'ternary unit')
        e = b % 2
        d, b = carry_path((d, b), str(e), '0')
        tail.append(str(e))
    need(tail.count('1') == 2*r-1, 'normalization odd count')
    norm = len(tail)
    u += ''.join(tail)
    z += '0'*len(tail)
    blocks = 0
    while b not in ESCAPES:
        old = b
        b, row = policy(b, cover)
        need(abs(old) <= 1115 or abs(b) < abs(old), 'descent')
        u += row['input']
        z += row['output']
        blocks += 1
    eu, ez = ESCAPES[b]
    u, z = u+eu, z+ez
    need(carry_path((0, -15), u, z) == (0, -15), 'closed return')
    L, ox, cx = data(u)
    _, oz, cz = data(z)
    need(ox == oz and 32*cz-17*cx == 15*(3**ox-2**L), 'whole-word identity')
    return u, z, norm, blocks


def runs(bits, ch):
    """run[i] = length of the maximal block of ch starting at i (0 if bits[i]!=ch)."""
    out = [0]*len(bits)
    r = 0
    for i in range(len(bits)-1, -1, -1):
        r = r+1 if bits[i] == ch else 0
        out[i] = r
    return out


def envelope_profile(bits):
    """D[t] = max_{s>=0} (3*run1[t+s]-2s) on the finite word (a lower bound for any extension
    and exact when no run is truncated and the future is accounted for separately)."""
    r1 = runs(bits, '1')
    D = [0]*len(bits)
    cur = -10**18
    for t in range(len(bits)-1, -1, -1):
        cur = max(3*r1[t], cur-2)
        D[t] = cur
    return D
