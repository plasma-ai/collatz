"""Complete bounded-odd inverse search on one native source cell.

No node cap: every null exhausts the stated odd budget. All arithmetic is
integer and every accepted head is replayed. A whole parity cylinder and
n mod 3**q determine the target modulo 3**(O+q).
"""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json
import time
from .words import A, B, info, source, follow

def native_source(word, residue, q):
    n0 = source(word)
    m = 3 ** q
    return n0 + 2 ** len(word) * ((residue - n0) * pow(2, -len(word), m) % m)

def inverse(word, residue, q, companion=False):
    admission = word + '1' if companion else word
    least_n = native_source(admission, residue, q)
    period = 2 ** len(admission) * 3 ** q
    n = least_n + period
    target_word = word
    if companion:
        if not len(word) % 3 == 0:
            raise ValueError('Exact evidence obligation failed')
        target_word = ''.join(('110' if word[t:t + 3] == A else '011' for t in range(0, len(word), 3)))
    nt, ot, ct = info(word)
    K = ot + q
    tau = follow(5 * (n + 3) // 2, target_word) if companion else follow(n, word)
    target_a = Q(3 ** ot, 2 ** nt) * (Q(5, 2) if companion else 1)
    if not tau * 2 ** K > 3 ** K:
        raise ValueError('Exact evidence obligation failed')
    evmax = 0
    while 3 ** K * target_a.denominator > target_a.numerator * 2 ** (K + evmax):
        evmax += 1
    evmax -= 1
    nodes = 0

    @lru_cache(None)
    def visit(v, h, ev):
        nonlocal nodes
        nodes += 1
        s = h + ev
        if 3 ** h * target_a.denominator > target_a.numerator * 2 ** s:
            return ''
        if h == K or ev > evmax:
            return None
        if v % 3 == 0:
            return None
        if v % 3 == 2:
            b = (2 * v - 1) // 3
            if b > 0:
                tail = visit(b, h + 1, ev)
                if tail is not None:
                    return tail + '1'
        if ev < evmax:
            tail = visit(2 * v, h, ev + 1)
            if tail is not None:
                return tail + '0'
        return None
    H = visit(tau, 0, 0)
    row = dict(word=word, admission=admission, companion=companion, target_word=target_word, residue=residue, modulus=3 ** q, odd_budget=K, source=str(n), least_source=str(least_n), nodes=nodes, even_bound=evmax)
    if H is None:
        row['no_hit'] = True
    else:
        nh, oh, ch = info(H)
        num = 2 ** nh * tau - ch
        if not num % 3 ** oh == 0:
            raise ValueError('Exact evidence obligation failed')
        b = num // 3 ** oh
        if not (b > 0 and follow(b, H) == tau):
            raise ValueError('Exact evidence obligation failed')
        p = target_a * Q(2 ** nh, 3 ** oh)
        if not p < 1:
            raise ValueError('Exact evidence obligation failed')
        c = Q(b) - p * n
        for shift in (1, 7):
            nn = n + shift * period
            bb = p * nn + c
            if not (bb.denominator == 1 and bb > 0):
                raise ValueError('Exact evidence obligation failed')
            tt = follow(5 * (nn + 3) // 2, target_word) if companion else follow(nn, word)
            if not follow(int(bb), H) == tt:
                raise ValueError('Exact evidence obligation failed')
        least_b = p * least_n + c
        if not least_b.denominator == 1:
            raise ValueError('Exact evidence obligation failed')
        row.update(head=H, head_odd=oh, head_length=nh, p=str(p), c=str(c), donor=str(b), least_donor=str(least_b), whole_cell_positive=least_b > 0)
    return row
