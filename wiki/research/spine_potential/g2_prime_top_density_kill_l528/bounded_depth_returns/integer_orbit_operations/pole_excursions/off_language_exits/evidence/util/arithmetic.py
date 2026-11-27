"""Exact ordinary arithmetic and complete-depth helpers.

All mathematical checks use Checker and remain active under python -O.
"""
from fractions import Fraction as F
from tools import Checker

CHECKER = Checker(quiet=True)

def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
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


def trajectory(source, cuts):
    last = max(cuts)
    selected = set(cuts)
    vals, depths, count, t, x = {}, [], 0, 0, source
    horizon = last
    cycle = False
    while t <= horizon:
        depth = ((x + 1) & -(x + 1)).bit_length() - 1
        depths.append(depth)
        if t in selected:
            vals[t] = (x, count, depth)
            horizon = max(horizon, t + 13 * (x + 1).bit_length())
        if t >= last and x == 1:
            cycle = True
            break
        count += x & 1
        x, t = step(x), t + 1
    need(8 * 27**13 < 32**13, 'exact ordinary future cutoff')
    D, cur = {}, 0
    for s in range(len(depths) - 1, -1, -1):
        cur = max(3 * depths[s], cur - 2)
        if s in selected:
            D[s] = cur
    return vals, D, {'steps': len(depths) - 1, 'reached_one': cycle, 'cutoff': horizon}


def prefix_word():
    a, w = -225, '1'*7
    for _ in range(29):
        w += str(a&1)
        a = step(a)
    return w


def general_data(w, q, c):
    carry, count = 0, 0
    for t, e in enumerate(w):
        if e == '1':
            count += 1
            carry = q*carry+c*2**t
    return q**count, 2**len(w), carry
