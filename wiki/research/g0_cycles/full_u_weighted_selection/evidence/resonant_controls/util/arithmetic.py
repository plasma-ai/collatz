"""Exact word arithmetic and the retained literal source constants."""
from support import need
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
BASE = Path(__file__).resolve().parents[6] / 'theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence'
row = json.loads((BASE / 'assets/template.json').read_text())
GSTAR = 1004872583
A, B = (3 ** 25, 2 ** 40)
C = B - A
L = row['L']
need(C == 251 * GSTAR and L == 848 * GSTAR, 'C == 251 * GSTAR and L == 848 * GSTAR')

def rho(word):
    p, a = (0, 0)
    for e in word:
        p, a = (3 * p + 2 ** a, a + e)
    return p

def decode(num, n, a):
    """Unique exact word if num is rho of a positive (n,a) word.

    For z=num/(2**a-3**n), remove exact powers of two from 3z+1.
    Track the odd-denominator rational using its unreduced odd denominator;
    reduction is unnecessary and preserves every v_2.
    """
    d = 2 ** a - 3 ** n
    cur, clock, word = (num, 0, [])
    if num <= 0 or num % 2 == 0 or d == 0:
        return None
    for _ in range(n):
        value = 3 * cur + d
        if value <= 0:
            return None
        e = (value & -value).bit_length() - 1
        if e < 1 or clock + e > a:
            return None
        cur = value >> e
        clock += e
        word.append(e)
    return word if cur == num and clock == a else None

def v2(x):
    return (x & -x).bit_length() - 1
