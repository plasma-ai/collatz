"""Literal first tests of changed inverse words on canonical native histories.

This does not construct an infinite original from finite cylinder tests.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from .inverse import splice
from .native import source, word_data
from .obligations import require


def val(n):
    a = 0
    while n and n % 3 == 0:
        n //= 3
        a += 1
    return a


def peel(z):
    """Strip all 3s; use the shortest zero bridge; stop at a 1 mod 3 leaf."""
    endpoint = z
    word = ''
    best = z
    best_word = ''
    seen = set()
    while z >= 2 and (z, word.count('1')) not in seen:
        seen.add((z, word.count('1')))
        if len(word) > 2000:
            return dict(status='cap', best=best, word=best_word)
        if z % 3 == 0:
            z = 2 * z // 3
            word = '1' + word
        elif z % 3 == 2:
            z = 2 * z - 1
            word = '0' + word
        else:
            break
        if z < best:
            best, best_word = (z, word)
    end, actual, _, _ = word_data(best, len(best_word))
    require(
        end == endpoint and actual == best_word,
        'end == endpoint and actual == best_word',
    )
    return dict(
        status='leaf',
        best=best,
        word=best_word,
        leaf=z,
        total_word=word,
        ternary_leaf=z % 3,
    )


def identities():
    checks = 0
    examples = {}
    greedy = []
    for N in range(2, 11):
        for bits in product((0, 1), repeat=N):
            zs, _ = source(list(bits) + [0])
            zs = zs[:-1]
            vv = [(z + 4) // 36 for z in zs]
            require(
                all((36 * v - 4 == z for v, z in zip(vv, zs))),
                'all((36 * v - 4 == z for v, z in zip(vv, zs)))',
            )
            for i, bit in enumerate(bits):
                v, vn = vv[i : i + 2]
                W = 17 * vn - 4
                require(128 * vn == 243 * v - 8 - bit, '128 * vn == 243 * v - 8 - bit')
                if bit == 0:
                    require(val(W) == 4, 'val(W) == 4')
                    A = Q(51 * v - 8, 8)
                    require(A.denominator == 1, 'A.denominator == 1')
                    A = int(A)
                    require(
                        word_data(A, 4)[:2] == (W, '1111'),
                        "word_data(A, 4)[:2] == (W, '1111')",
                    )
                    checks += 1
                    if i:
                        Ap = Q(51 * vv[i - 1] - 8, 8)
                        if bits[i - 1] == 0:
                            C = Ap / 2
                            require(C.denominator == 1, 'C.denominator == 1')
                            require(
                                word_data(int(C), 6)[:2] == (A, '111110'),
                                "word_data(int(C), 6)[:2] == (A, '111110')",
                            )
                            checks += 1
                        else:
                            D = (17 * v - 4) // 2
                            require(
                                word_data(D, 2)[:2] == (A, '10'),
                                "word_data(D, 2)[:2] == (A, '10')",
                            )
                            require(D % 3 == 1 and D > A, 'D % 3 == 1 and D > A')
                            examples.setdefault(
                                '10_leaf',
                                dict(
                                    bits=list(bits), i=i, original=zs[0], v=v, A=A, D=D
                                ),
                            )
                            checks += 1
                else:
                    B = Q(17 * v - 3, 2)
                    require(B.denominator == 1, 'B.denominator == 1')
                    require(
                        word_data(int(B), 6)[:2] == (W, '111110'),
                        "word_data(int(B), 6)[:2] == (W, '111110')",
                    )
                    checks += 1
                    if i:
                        require(
                            val(2 * W - 1) == (5 if bits[i - 1] == 0 else 6),
                            'val(2 * W - 1) == (5 if bits[i - 1] == 0 else 6)',
                        )
                        if bits[i - 1] == 1:
                            C = Q(17 * v - 3, 3)
                            require(C.denominator == 1, 'C.denominator == 1')
                            require(
                                word_data(int(C), 7)[:2] == (W, '1111110'),
                                "word_data(int(C), 7)[:2] == (W, '1111110')",
                            )
                            checks += 1
            end = 17 * vv[-1] - 4
            p = peel(end)
            row = dict(
                bits=''.join(map(str, bits)),
                original=zs[0],
                endpoint=end,
                ratio=str(Q(p['best'], zs[0])),
                **p,
            )
            if N in (2, 4, 6, 8, 10):
                greedy.append(row)
    worst = []
    for N in (2, 4, 6, 8, 10):
        rs = [r for r in greedy if len(r['bits']) == N]
        worst.append(
            dict(
                N=N,
                tests=len(rs),
                paid=sum((r['best'] < r['original'] for r in rs)),
                worst=max(rs, key=lambda r: Q(r['ratio'])),
                best=min(rs, key=lambda r: Q(r['ratio'])),
            )
        )
    return dict(checks=checks, examples=examples, greedy=worst)


def repair():
    records = []
    for bits in (
        [0] * 5,
        [1] * 5,
        [0, 1] * 3,
        [1, 0] * 3,
        [0, 0, 1, 1, 0, 0],
        [1, 1, 0, 0, 1, 1],
        [0, 1, 0, 1, 1, 0],
        [1, 0, 1, 0, 0, 1],
    ):
        zs, _ = source(list(bits) + [0])
        zs = zs[:-1]
        require(
            all(((z + 4) % 36 == 0 for z in zs)), 'all(((z + 4) % 36 == 0 for z in zs))'
        )
        W = 17 * ((zs[-1] + 4) // 36) - 4
        for denominator in (8, 16, 32):
            ceiling = (zs[0] + denominator - 1) // denominator
            budget = 5 * len(bits) + 8
            result = splice(W, ceiling, budget, 250000)
            row = dict(
                bits=''.join(map(str, bits)),
                original=zs[0],
                endpoint=W,
                denominator=denominator,
                ceiling=ceiling,
                result=result,
            )
            records.append(row)
    return records


def original_price():
    records = []
    for bits in (
        [0, 0],
        [1, 1],
        [0, 1],
        [1, 0],
        [0, 1, 0, 1, 0, 1],
        [1, 0, 1, 0, 0, 1],
        [0, 1, 0, 1, 1, 0],
    ):
        zs, _ = source(list(bits) + [0])
        zs = zs[:-1]
        W = 17 * ((zs[-1] + 4) // 36) - 4
        height = 0
        while 3**height < zs[0]:
            height += 1
        budget = 5 * len(bits) + height
        for denominator in (8, 16, 32):
            ceiling = (zs[0] + denominator - 1) // denominator
            result = splice(W, ceiling, budget, 1000000)
            row = dict(
                bits=''.join(map(str, bits)),
                original=zs[0],
                endpoint=W,
                height=height,
                denominator=denominator,
                ceiling=ceiling,
                result=result,
            )
            records.append(row)
    return records


def certificate():

    def valuation(q):
        if not q:
            return 10**9
        return val(abs(q.numerator)) - val(q.denominator)

    records = []
    for bits in product((0, 1), repeat=3):
        A, B = (Q(1), Q(0))
        for s in bits:
            A, B = (243 * A / 128, (243 * B - 8 - s) / 128)
        A, B = (17 * A, 17 * B - 4)
        word = ''
        path = [(str(A), str(B), word)]
        while True:
            va, vb = (valuation(A), valuation(B))
            require(vb < va, '(bits, A, B, word)')
            if vb > 0:
                A, B = (2 * A / 3, 2 * B / 3)
                word = '1' + word
            else:
                res = B.numerator * pow(B.denominator, -1, 3) % 3
                if res == 1:
                    break
                require(res == 2, 'res == 2')
                A, B = (2 * A, 2 * B - 1)
                word = '0' + word
            path.append((str(A), str(B), word))
        require(
            word.count('1') <= 14 and len(word) <= 17,
            "word.count('1') <= 14 and len(word) <= 17",
        )
        zs, _ = source(list(bits) + [0])
        W = 17 * ((zs[3] + 4) // 36) - 4
        got = peel(W)
        require(got['total_word'] == word, "got['total_word'] == word")
        records.append(
            dict(
                bits=''.join(map(str, bits)),
                word=word,
                ones=word.count('1'),
                length=len(word),
                leaf_A=str(A),
                leaf_B=str(B),
                path=path,
            )
        )
    lam = Q(243, 128)
    coarse_factor = Q(2, 3) ** 14 * lam**11 * Q(13, 32)
    require(coarse_factor > 1, 'coarse_factor > 1')
    return dict(rows=records, late_threshold=11, coarse_factor=str(coarse_factor))
