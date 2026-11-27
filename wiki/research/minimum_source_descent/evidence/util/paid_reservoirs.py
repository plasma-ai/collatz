"""Paid cycle phases for A-uniform heads; extend the gain-only experiment.

The raw number c*2**e/3**j is NOT the final neutral price.  The preceding
cycle head must be truncated at the available odd precision, and its phase
changes the price.  All returned witnesses include the complete literal head.
"""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json
import random
from .words import A, B, info, source, follow
from .switching import solve
famwords = {(p, state['A',].at(p), state['AB',].at(p)): None for p, state in solve(['A', 'AB'], 1) if p is not None and 0 < p < 1}

@lru_cache(None)
def p3(j):
    return 3 ** j

def decode(c, o, n):
    if o < 0 or o > n or c < p3(o) - 2 ** o or (c > 2 ** (n - o) * (p3(o) - 2 ** o)):
        return None
    out = []
    for _ in range(n):
        if c < 0 or o < 0:
            return None
        if c & 1:
            if not o:
                return None
            c = (c - p3(o - 1)) // 2
            o -= 1
            out.append('1')
        else:
            c //= 2
            out.append('0')
    return ''.join(out) if c == 0 and o == 0 else None

def factor(c):
    u = c.numerator
    v = 0
    while u % 3 == 0:
        u //= 3
        v += 1
    if not c.denominator & c.denominator - 1 == 0:
        raise ValueError('Exact paid-reservoir check failed')
    return (u, v, c.denominator.bit_length() - 1)

@lru_cache(None)
def best_cycle(z, k):
    pred = {-5: (-10, '0'), -10: (-7, '1'), -7: (-5, '1')}
    s = o = 0
    weight = Q(1)
    word = ''
    best = (weight, word, z)
    cur = z
    while True:
        nxt, b = pred[cur]
        if o + int(b) > k:
            break
        word = b + word
        s += 1
        o += int(b)
        weight *= Q(3, 2) if b == '1' else Q(1, 2)
        cur = nxt
        if weight > best[0]:
            best = (weight, word, cur)
    return best

def certificates(P, c, gains=True):
    u, v, f = factor(c)
    e = P.denominator.bit_length() - 1
    if not P.denominator == 2 ** e:
        raise ValueError('Exact paid-reservoir check failed')
    out = []
    for z in ([-1] if gains else []) + [-5, -7, -10]:
        for j in range(e + 1):
            if z == -1:
                beta = Q(u) * Q(2) ** (e - f + v - j)
                D = max(1, (j - v + 1) // 2, beta.numerator.bit_length() - beta.denominator.bit_length() + 1)
                r = 2 * D + v - j
                prefix, z0 = ('1' * r, -1)
                price = beta * Q(2) ** (-D)
            else:
                D = max(2, j - v + 2)
                k = 2 * D + v - j
                H, prefix, z0 = best_cycle(z, k)
                price = c * Q(9, 8) ** D * Q(2 ** e, 3 ** j) / H
                if price >= 1:
                    continue
                beta = price
            tail = decode(P.numerator - p3(j) * z, j, e)
            if tail is None:
                continue
            if price.denominator & price.denominator - 1:
                continue
            while price.denominator > 2 ** (3 * D + 1):
                D += 1
                if z == -1:
                    prefix = '1' * (2 * D + v - j)
                    price = beta * Q(2) ** (-D)
                else:
                    H, prefix, z0 = best_cycle(z, 2 * D + v - j)
                    price = c * Q(9, 8) ** D * Q(2 ** e, 3 ** j) / H
            out.append(dict(kind='gain' if z == -1 else 'neutral', z=z, e=e, j=j, D=D, beta=str(beta), price=str(price), raw_rho=str(c * Q(2 ** e, 3 ** j)), source_offset=z0, head=prefix + tail))
    return out

def scan(blocks, tail_ties=False, gains=True):
    bits = ''.join((A if b == 'A' else B for b in blocks))
    x, c = (Q(-5), Q(1))
    for t, b in enumerate(bits):
        tests = [(f'x{t}', x, c, Q(1), Q(0))]
        if t % 3 == 0:
            fw = A if blocks[t // 3] == 'A' else '011'
            xx, cc = (Q(5, 2) * (x + 3), Q(5, 2) * c)
            pp, qq = (Q(5, 2), Q(15, 2))
            for j, bb in enumerate(fw):
                tests.append((f'F{t}+{j}', xx, cc, pp, qq))
                xx = (3 * xx + 1) / 2 if bb == '1' else xx / 2
                pp *= Q(3, 2) if bb == '1' else Q(1, 2)
                qq = (3 * qq + 1) / 2 if bb == '1' else qq / 2
                cc *= Q(3, 2) if bb == '1' else Q(1, 2)
            if tail_ties and t >= 6 and (blocks[t // 3] == 'A') and (t // 3 + 1 < len(blocks)):
                nxt = 'A' if blocks[t // 3 + 1] == 'A' else 'AB'
                for p, qa, qb in famwords:
                    q = qa if nxt == 'A' else qb
                    tests.append((f'G{p}@{t}', p * x + q, p * c, p, q))
        for label, P, C, pp, qq in tests:
            for cert in certificates(P, C, gains):
                cert.update(label=label, target_t=t, target_p=str(pp), target_q=str(qq), P=str(P), core_prefix=bits[:t])
                return cert
        x = (3 * x + 1) / 2 if b == '1' else x / 2
        c *= Q(3, 2) if b == '1' else Q(1, 2)
    return None

def check(blocks, cert):
    D = cert['D']
    bits = A * D + ''.join((A if b == 'A' else B for b in blocks)) + '110110110'
    n = source(bits) + 7 * 2 ** len(bits)
    x = follow(n, bits[:3 * D + cert['target_t']])
    pp, qq = (Q(cert['target_p']), Q(cert['target_q']))
    tau = pp * x + qq
    if not (tau.denominator == 1 and tau > 0):
        raise ValueError('Exact paid-reservoir check failed')
    m = Q(cert['price']) * (n + 5) + cert['source_offset']
    if not (m.denominator == 1 and m > 0):
        raise ValueError('Exact paid-reservoir check failed')
    if not follow(int(m), cert['head']) == tau:
        raise ValueError('Exact paid-reservoir check failed')
    nt, ot, _ = info(bits[:3 * D + cert['target_t']])
    nh, oh, _ = info(cert['head'])
    if not pp * Q(3 ** ot, 2 ** nt) * Q(2 ** nh, 3 ** oh) == Q(cert['price']):
        raise ValueError('Exact paid-reservoir check failed')
    if not Q(cert['price']) < 1:
        raise ValueError('Exact paid-reservoir check failed')
    return dict(source=str(n), donor=str(m), target=str(tau))

def fixed_certificates(P, c, D):
    """Every reservoir tail in this model at the GIVEN initial A-run length.

    This does not infer a result at D from an eventual-in-D family.
    """
    u, v, f = factor(c)
    e = P.denominator.bit_length() - 1
    if not P.denominator == 2 ** e:
        raise ValueError('Exact paid-reservoir check failed')
    for j in range(min(e, 2 * D + v) + 1):
        r = 2 * D + v - j
        price = Q(u) * Q(2) ** (e - f + v - j - D)
        if price < 1:
            tail = decode(P.numerator + p3(j), j, e)
            if tail is not None and price.denominator <= 2 ** (3 * D + 1):
                yield dict(kind='gain', z=-1, e=e, j=j, D=D, price=str(price), source_offset=-1, head='1' * r + tail)
        for z in (-5, -7, -10):
            H, prefix, z0 = best_cycle(z, r)
            price = c * Q(9, 8) ** D * Q(2 ** e, 3 ** j) / H
            if price >= 1 or price.denominator > 2 ** (3 * D + 1):
                continue
            tail = decode(P.numerator - p3(j) * z, j, e)
            if tail is not None:
                yield dict(kind='neutral', z=z, e=e, j=j, D=D, price=str(price), source_offset=z0, head=prefix + tail)

def fixed_scan(blocks, D=3):
    """Only actual-orbit and universal F targets; no eventual-language premise."""
    bits = ''.join((A if b == 'A' else B for b in blocks))
    x, c = (Q(-5), Q(1))
    for t, b in enumerate(bits):
        tests = [(f'x{t}', x, c, Q(1), Q(0))]
        if t % 3 == 0:
            fw = A if blocks[t // 3] == 'A' else '011'
            xx, cc = (Q(5, 2) * (x + 3), Q(5, 2) * c)
            pp, qq = (Q(5, 2), Q(15, 2))
            for j, bb in enumerate(fw):
                tests.append((f'F{t}+{j}', xx, cc, pp, qq))
                xx = (3 * xx + 1) / 2 if bb == '1' else xx / 2
                pp *= Q(3, 2) if bb == '1' else Q(1, 2)
                qq = (3 * qq + 1) / 2 if bb == '1' else qq / 2
                cc *= Q(3, 2) if bb == '1' else Q(1, 2)
        for label, P, C, pp, qq in tests:
            for cert in fixed_certificates(P, C, D):
                cert.update(label=label, target_t=t, target_p=str(pp), target_q=str(qq), P=str(P), core_prefix=bits[:t])
                return cert
        x = (3 * x + 1) / 2 if b == '1' else x / 2
        c *= Q(3, 2) if b == '1' else Q(1, 2)
    return None
