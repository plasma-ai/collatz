"""Depth-first complete positive-word odd-core search through length 30 (23 in quick mode). Every integral quotient is replayed as one ordinary integer source."""

from .checks import need
import json
import time


def v2(n):
    return (n & -n).bit_length() - 1


def census(limit):
    nodes = 0
    candidates = 0
    found = []

    def visit(word, p, q, e, k):
        nonlocal nodes, candidates
        nodes += 1
        length = len(word)
        if k is not None and word[-1] == 0:
            need(e > 0 and e % 2**k == 0, 'e > 0 and e % 2 ** k == 0')
            numer = e // 2**k
            r = max(1, p.bit_length() - q.bit_length())
            while q * 2**r <= p:
                r += 1
            while True:
                denom = q * 2**r - p
                if denom > numer:
                    break
                candidates += 1
                if numer % denom == 0:
                    c = numer // denom
                    need(c & 1, 'c & 1')
                    m = 2**k * c - 1
                    x = m
                    pp = 1
                    for u, b in enumerate(word):
                        need(x & 1 == b, 'x & 1 == b')
                        x = (3 * x + 1) // 2 if b else x // 2
                        if b:
                            pp *= 3
                        need(pp >= 2 ** (u + 1), 'pp >= 2 ** (u + 1)')
                    need(x == 2 ** (k + r) * c - 1, 'x == 2 ** (k + r) * c - 1')
                    need(
                        v2(m + 1) == k and v2(x + 1) == k + r,
                        'v2(m + 1) == k and v2(x + 1) == k + r',
                    )
                    found.append(
                        dict(
                            m=m,
                            C=c,
                            k=k,
                            r=r,
                            H=length,
                            word=''.join(map(str, word)),
                            end=x,
                            P=p,
                            Q=q,
                            E=e,
                        )
                    )
                r += 1
        if length == limit:
            return
        visit(word + [1], 3 * p, 2 * q, 3 * e, k)
        if p >= 2 * q:
            visit(word + [0], p, 2 * q, e + q, length if k is None else k)

    start = time.monotonic()
    visit([], 1, 1, 0, None)
    return dict(
        limit=limit,
        nodes=nodes,
        candidates=candidates,
        found=found,
        seconds=time.monotonic() - start,
    )


def run(quick=False):
    limit = 23 if quick else 30
    result = census(limit)
    expected = (367699, 24403) if quick else (26708606, 1291837)
    need(
        (result['nodes'], result['candidates']) == expected,
        ('complete positive-word coverage', limit),
    )
    need(not result['found'], ('no repeated odd core in declared range', limit))
    print(json.dumps(result, sort_keys=True))
