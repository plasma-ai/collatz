"""Native endpoint certificates from a signed ternary carry graph.

State (s,c) represents (3^max(s,0)*Y+c)/3^max(-s,0).
Consume one input macro and a literal native block of the same length.
Intermediate negative s is retained. Only a final s>=0 is a certificate
integral on the entire original input cylinder. Bounded BFS supplies
witnesses; an unsuccessful bounded search is not a universal obstruction.
"""

from collections import deque
from fractions import Fraction as F
from itertools import product
import time


def offset(w):
    B = 0
    for i, bit in enumerate(w):
        B = 3 * B + 2**i if bit == '1' else B
    return B


def search(
    h, b, d, A, C, G, smin=-4, smax=6, carrycap=3000, depthcap=60, avoid_triples=False
):
    p, q = (3**h, 2**b)
    input_offsets = [A * (d + e) + (q - p) * C for e in (0, 1)]
    if not all((D > 0 for D in input_offsets)):
        raise ArithmeticError(
            'Certificate obligation failed: all((D > 0 for D in input_offsets))'
        )
    native = [(''.join(w), w.count('1'), offset(w)) for w in product('01', repeat=b)]
    transitions = {}
    for s in range(smin, smax + 1):
        edges = []
        for bit, D in enumerate(input_offsets):
            for word, H, B in native:
                K, J = (max(s, 0) + h, max(-s, 0) + H)
                ss = K - J
                if not smin <= ss <= smax:
                    continue
                divisor = 3 ** min(K, J)
                const = 3 ** max(s, 0) * D - 3 ** max(-s, 0) * B
                edges.append((ss, divisor, const, bit, word))
        transitions[s] = edges
    source = (0, 0, '')
    queue = deque([source])
    seen = {source: None}
    depth = {source: 0}
    target = None
    start = time.monotonic()
    while queue:
        current = queue.popleft()
        s, c, tail = current
        if depth[current] >= depthcap:
            continue
        for ss, divisor, const, bit, word in transitions[s]:
            if avoid_triples and tail == str(bit) * 2:
                continue
            newtail = (tail + str(bit))[-2:] if avoid_triples else ''
            num = q * c + const
            if num % divisor:
                continue
            cc = num // divisor
            state = (ss, cc, newtail)
            if abs(cc) > carrycap or state in seen:
                continue
            seen[state] = (current, bit, word)
            depth[state] = depth[current] + 1
            if ss >= 0 and 3**ss * (A * G + C) + cc < 1:
                target = state
                queue.clear()
                break
            queue.append(state)
        if target is not None:
            break
    path = []
    if target is not None:
        state = target
        while state != source:
            previous, bit, word = seen[state]
            path.append(dict(state=state, bit=bit, word=word))
            state = previous
        path.reverse()
    report = dict(
        p=p,
        q=q,
        anchor=[A, C],
        test_source=G,
        states=len(seen),
        bounds=dict(smin=smin, smax=smax, carrycap=carrycap, depthcap=depthcap),
        target=target,
        path=path,
        avoid_triples=avoid_triples,
        seconds=time.monotonic() - start,
    )
    if target is not None:
        bits = ''.join((str(row['bit']) for row in reversed(path)))
        word = ''.join((row['word'] for row in reversed(path)))
        t = len(bits)
        carry = 0
        for i, e in enumerate(bits):
            carry = p * carry + (d + int(e)) * q**i
        residue = -carry * pow(p**t, -1, q**t) % q**t or q**t
        s, c, _ = target
        u = A * 3**s
        intercept = C * 3**s + c
        if avoid_triples:
            if not ('000' not in bits and '111' not in bits):
                raise ArithmeticError(
                    "Certificate obligation failed: '000' not in bits and '111' not in bits"
                )
        if not (word.count('1') == h * t - s and len(word) == b * t):
            raise ArithmeticError(
                "Certificate obligation failed: word.count('1') == h * t - s and len(word) == b * t"
            )
        for lift in (0, 1):
            g = residue + lift * q**t
            y = F(u * g + intercept)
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
        floor = F(1 - intercept, u)
        if not floor > G:
            raise ArithmeticError('Certificate obligation failed: floor > G')
        report['witness'] = dict(
            bits=bits,
            word=word,
            length=t,
            u=u,
            c=intercept,
            floor=str(floor),
            original_residue=residue,
            initial_value_at_test_source=u * G + intercept,
        )
    return report
