"""Finite first test: source-residue rounding of the 35/59 block fold."""

from audit import need, OUT
from fractions import Fraction as Q
from pathlib import Path
import json


def decode(c, k, A):
    r = c
    aa = []
    for i in range(k - 1):
        r -= 3 ** (k - i - 1)
        if r <= 0 or r % 2:
            return None
        a = (r & -r).bit_length() - 1
        r >>= a
        aa.append(a)
    if r != 1 or A - sum(aa) < 1:
        return None
    return tuple(aa + [A - sum(aa)])


def odd_representative(x):
    x %= 59
    return x if x % 2 == 0 else x + 59


def step(n):
    q = 3 * n + 1
    a = (q & -q).bit_length() - 1
    return (q >> a, a)


def main():
    rows = []
    for b in range(1, 13):
        hits = 0
        transition = []
        for j in range(0, 118, 2):
            jp = odd_representative(j * pow(2, 3 - b, 59))
            c = 665 + (2 ** (b + 7) * jp - 729 * j) // 59
            need(
                (2 ** (b + 7) * jp - 729 * j) % 59 == 0,
                '(2 ** (b + 7) * jp - 729 * j) % 59 == 0',
            )
            target = decode(c, 6, b + 7)
            if target is not None:
                hits += 1
            transition.append(dict(j=j, j_next=jp, carry=c, decoded=target))
        rows.append(dict(b=b, accepted=hits, total=59, transitions=transition))
    ordinary_failure = None
    ordinary_success = None
    for n in range(7, 100000, 2):
        if n % 3 == 0:
            continue
        x = n
        source = [x]
        word = []
        for _ in range(6):
            x, a = step(x)
            source.append(x)
            word.append(a)
        if tuple(word[:5]) != (1, 1, 3, 1, 1):
            continue
        j = odd_representative(-35 * n)
        jp = odd_representative(-35 * x)
        yn = (35 * n + j) // 59
        yp = (35 * x + jp) // 59
        c = 2 ** sum(word) * yp - 3**6 * yn
        target = decode(c, 6, sum(word))
        target_states = [yn]
        if target is not None:
            yy = yn
            for bb in target:
                yy, actual = step(yy)
                need(actual == bb, 'actual == bb')
                target_states.append(yy)
            need(yy == yp, 'yy == yp')
            need(
                min(target_states[:-1]) < min(source[:-1]),
                'min(target_states[:-1]) < min(source[:-1])',
            )
        rec = dict(
            source=source,
            source_word=word,
            j=j,
            j_next=jp,
            boundary_target=(yn, yp),
            carry=c,
            target_word=target,
            target_states=target_states if target is not None else None,
        )
        if target is None and ordinary_failure is None:
            ordinary_failure = rec
        if target is not None and j and (ordinary_success is None):
            ordinary_success = rec
        if ordinary_failure is not None and ordinary_success is not None:
            break
    minimum = 3**6 - 2**6
    maximum = 3**5 + 2 ** (10 - 6 + 1) * (3**5 - 2**5)
    dead = []
    first_t = -(-(minimum - 885) // 590)
    last_t = (maximum - 885) // 590
    for t in range(first_t, last_t + 1):
        c = 885 + 590 * t
        if minimum <= c <= maximum:
            need(decode(c, 6, 10) is None, 'decode(c, 6, 10) is None')
            dead.append((t, c))
    result = dict(
        rows=rows,
        ordinary_failure=ordinary_failure,
        ordinary_nonzero_success=ordinary_success,
        constant_b3_j44=dict(minimum=minimum, maximum=maximum, checked_carries=dead),
    )
    (OUT / 'rounding.json').write_text(json.dumps(result, indent=2) + '\n')
    print('counts', [(r['b'], r['accepted']) for r in rows])
    print('ordinary failure', ordinary_failure)
    print('ordinary nonzero success', ordinary_success)
    print('all-shift constant obstruction', dead)
