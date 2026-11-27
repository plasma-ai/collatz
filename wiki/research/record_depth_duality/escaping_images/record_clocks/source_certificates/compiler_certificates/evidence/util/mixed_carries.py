"""Same-endpoint carry search with variable native block lengths.

State (s,v,c) is (3^s_plus 2^v_plus Y+c)/(3^s_minus 2^v_minus).
Native block lengths b-1,b,b+1 are allowed. Temporary signed ternary and
dyadic exponents are retained; final ternary exponent must be nonnegative.
Every found witness is replayed at two lifts of the original input cylinder.
"""

from collections import deque
from fractions import Fraction as F
from itertools import product
import json
import time
from util.signed_carries import offset


def search(h, b, d, A, C, G, avoid_triples=False):
    p, q = (3**h, 2**b)
    smin, smax, vmin, vmax, cap = (-3, 4, -3, 3, 1500)
    native = []
    for n in (b - 1, b, b + 1):
        native += [
            (''.join(w), n, w.count('1'), offset(w)) for w in product('01', repeat=n)
        ]
    transitions = {}
    for s in range(smin, smax + 1):
        for v in range(vmin, vmax + 1):
            edges = []
            aa = 3 ** max(s, 0) * 2 ** max(v, 0)
            den = 3 ** max(-s, 0) * 2 ** max(-v, 0)
            for bit in (0, 1):
                D = A * (d + bit) + (q - p) * C
                for word, n, H, B in native:
                    ss, vv = (s + h - H, v + n - b)
                    if not (smin <= ss <= smax and vmin <= vv <= vmax):
                        continue
                    div = 3 ** (max(-s, 0) + H - max(-ss, 0)) * 2 ** (
                        b + max(-v, 0) - max(-vv, 0)
                    )
                    const = aa * D * 2**n - B * q * den
                    mult = q * 2**n
                    edges.append((ss, vv, div, const, mult, bit, word))
            transitions[s, v] = edges
    source = (0, 0, 0, '')
    queue = deque([source])
    seen = {source: None}
    depth = {source: 0}
    target = None
    start = time.monotonic()
    processed = 0
    while queue:
        state = queue.popleft()
        s, v, c, tail = state
        processed += 1
        if depth[state] >= 60:
            continue
        for ss, vv, div, const, mult, bit, word in transitions[s, v]:
            if avoid_triples and tail == str(bit) * 2:
                continue
            newtail = (tail + str(bit))[-2:] if avoid_triples else ''
            numerator = mult * c + const
            if numerator % div:
                continue
            cc = numerator // div
            new = (ss, vv, cc, newtail)
            if abs(cc) > cap or new in seen:
                continue
            seen[new] = (state, bit, word)
            depth[new] = depth[state] + 1
            if ss >= 0 and 3**ss * 2 ** max(vv, 0) * (A * G + C) + cc < 2 ** max(
                -vv, 0
            ):
                target = new
                queue.clear()
                break
            queue.append(new)
        if target:
            break
        if processed % 20000 == 0:
            print(
                json.dumps(
                    dict(
                        processed=processed,
                        seen=len(seen),
                        seconds=time.monotonic() - start,
                    )
                ),
                flush=True,
            )
    path = []
    if target:
        state = target
        while state != source:
            previous, bit, word = seen[state]
            path.append(dict(state=state, bit=bit, word=word))
            state = previous
        path.reverse()
    out = dict(
        p=p,
        q=q,
        anchor=[A, C],
        test_source=G,
        avoid_triples=avoid_triples,
        bounds=dict(
            smin=smin, smax=smax, vmin=vmin, vmax=vmax, carrycap=cap, depthcap=60
        ),
        states=len(seen),
        target=target,
        path=path,
        seconds=time.monotonic() - start,
    )
    if target:
        bits = ''.join((str(row['bit']) for row in reversed(path)))
        word = ''.join((row['word'] for row in reversed(path)))
        t = len(bits)
        carry = 0
        for i, e in enumerate(bits):
            carry = p * carry + (d + int(e)) * q**i
        residue = -carry * pow(p**t, -1, q**t) % q**t or q**t
        s, v, c, _ = target
        aa = 3**s * 2 ** max(v, 0)
        den = 2 ** max(-v, 0)
        u = F(A * aa, den)
        intercept = F(C * aa + c, den)
        if not (word.count('1') == h * t - s and len(word) == b * t + v):
            raise ArithmeticError(
                "Certificate obligation failed: word.count('1') == h * t - s and len(word) == b * t + v"
            )
        if avoid_triples:
            if not ('000' not in bits and '111' not in bits):
                raise ArithmeticError(
                    "Certificate obligation failed: '000' not in bits and '111' not in bits"
                )
        for lift in (0, 1):
            g = residue + lift * q**t
            y = u * g + intercept
            if not (y.denominator == 1 and y > 0):
                raise ArithmeticError(
                    'Certificate obligation failed: y.denominator == 1 and y > 0'
                )
            for ch in word:
                if not y % 2 == int(ch):
                    raise ArithmeticError(
                        'Certificate obligation failed: y % 2 == int(ch)'
                    )
                y = (3 * y + 1) / 2 if ch == '1' else y / 2
            if not y == F(A * (p**t * g + carry), q**t) + C:
                raise ArithmeticError(
                    'Certificate obligation failed: y == F(A * (p ** t * g + carry), q ** t) + C'
                )
        floor = (1 - intercept) / u
        if not floor > G:
            raise ArithmeticError('Certificate obligation failed: floor > G')
        out['witness'] = dict(
            bits=bits,
            word=word,
            length=t,
            u=str(u),
            c=str(intercept),
            floor=str(floor),
            original_residue=residue,
            initial_value_at_test_source=str(u * G + intercept),
        )
    return out
