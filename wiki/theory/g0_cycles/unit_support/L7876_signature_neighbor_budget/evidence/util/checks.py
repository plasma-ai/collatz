"""Exact first tests for the signature consumer and the proposed repairs.

Exploratory scratch, not a retained independent verification record.
"""

from __future__ import annotations

import json
from collections import deque
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'output'


def need(test, context):
    if not test:
        raise AssertionError(context)


def step(n, m=3, c=1):
    z = m * n + c
    a = 0
    while z % 2 == 0:
        z //= 2
        a += 1
    return z, a


def literal(n, m=3, c=1, length=None):
    ns, aa = [], []
    while n not in ns and (length is None or len(ns) < length):
        need(len(ns) < 10000, 'literal orbit safety cap')
        ns.append(n)
        n, a = step(n, m, c)
        aa.append(a)
    return ns, aa, n


def factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def valuation(n, p):
    z = 0
    while n % p == 0:
        n //= p
        z += 1
    return z


def ternary(e):
    return 0 if e == 0 else 1 if e % 2 else 2


def rank(rows):
    rows = [[Fraction(x) for x in row] for row in rows]
    if not rows:
        return 0
    pos = 0
    for col in range(len(rows[0])):
        pivot = next((j for j in range(pos, len(rows)) if rows[j][col]), None)
        if pivot is None:
            continue
        rows[pos], rows[pivot] = rows[pivot], rows[pos]
        z = rows[pos][col]
        rows[pos] = [x / z for x in rows[pos]]
        for j in range(pos + 1, len(rows)):
            z = rows[j][col]
            if z:
                rows[j] = [x - z * y for x, y in zip(rows[j], rows[pos])]
        pos += 1
        if pos == len(rows):
            break
    return pos


def signature_classes(rs):
    fs = [(factor(r.numerator), factor(r.denominator)) for r in rs]
    ps = sorted(set().union(*(set(u) | set(v) for u, v in fs)))
    ans = {}
    for p in ps:
        row = tuple(u.get(p, 0) - v.get(p, 0) for u, v in fs)
        scale = gcd(*row)
        if next(x for x in row if x) < 0:
            scale = -scale
        base = tuple(x // scale for x in row)
        ans.setdefault(base, []).append((p, scale))
    return ans


def control_test():
    out = {}
    for name, n, m, c in [
        ('T1', 1, 3, 1),
        ('M5', 5, 3, -1),
        ('M17', 17, 3, -1),
        ('F13', 13, 5, 1),
        ('F17', 17, 5, 1),
        ('F1', 1, 5, 1),
        ('Q47', 65, 3, 47),
    ]:
        ns, aa, endpoint = literal(n, m, c)
        k, A = len(ns), sum(aa)
        need(endpoint == n, (name, 'cycle'))
        rs = [Fraction(m * x + c, m * x) for x in ns]
        classes = signature_classes(rs)
        eligible, all_pairs, arc_width = {}, {}, []
        coeffs = range(-2, 3) if k <= 4 else range(-1, 2)
        for h in product(coeffs, repeat=k):
            if not any(h):
                continue
            r = prod((x**z for x, z in zip(rs, h)), start=Fraction(1))
            for row, members in classes.items():
                z = sum(x * y for x, y in zip(row, h))
                for p, scale in members:
                    v = valuation(r.numerator, p) - valuation(r.denominator, p)
                    need(v == scale * z, (name, 'signature'))
                    need(ternary(abs(v)) == ternary(abs(scale * z)), 'label')
            P, Q = r.numerator, r.denominator
            if abs(P - Q) != 1:
                continue
            t = min(P, Q)
            label = tuple(
                sorted((p, ternary(e)) for p, e in factor(4 * t * (t + 1)).items())
            )
            if label in all_pairs:
                need(all_pairs[label] == t, (name, 'finite injectivity check'))
            all_pairs[label] = t
            beta, E = sum(h), sum(x * y for x, y in zip(h, aa))
            if beta == 1 and E > 0 and P - Q == (c if abs(c) == 1 else 1):
                need(Q % m == 0 and Q // m % 2 == 1, (name, 'eligible'))
                eligible[t] = list(h)
        for ell in range(1, k):
            if gcd(ell, k) != 1:
                continue
            for shift in range(-2, 3):
                d = pow(ell, -1, k) + shift * k
                if d == 0:
                    continue
                b = (1 - d * ell) // k
                for i in range(k):
                    arc = {(i + t) % k for t in range(ell)}
                    h = [b + d if t in arc else b for t in range(k)]
                    delta = [h[(j - 1) % k] - h[j] for j in range(k)]
                    jumps = [j for j in range(k) if delta[j]]
                    need(len(jumps) == 2, (name, 'arc is two-jump'))
                    E = sum(x * y for x, y in zip(h, aa))
                    r = prod((x**z for x, z in zip(rs, h)), start=Fraction(1))
                    closed = (
                        Fraction(2) ** E / m * Fraction(ns[(i + ell) % k], ns[i]) ** d
                    )
                    need(r == closed, (name, 'endpoint identity'))
                    arc_width.append([sum(x != 0 for x in h), len(jumps)])
        pc = all(gcd(x, y) == 1 for x, y in combinations(ns, 2))
        b = len(classes)
        budget = 2 * 3 ** (b - 2) if k > 1 else None
        if budget is not None:
            need(len(eligible) <= budget, (name, 'signature budget'))
        if pc and k > 1:
            if k % 2:
                parity_budget = (3**k + 1) // 2
            else:
                parity_budget = ((3 ** (k // 2) - 1) // 2) ** 2 * (2 if A % 2 else 1)
            need(len(eligible) <= parity_budget, (name, 'parity budget'))
        else:
            parity_budget = None
        out[name] = dict(
            states=ns,
            exponents=aa,
            source_offset=c,
            signature_classes=b,
            classes={str(k): v for k, v in classes.items()},
            signature_budget=budget,
            parity_budget=parity_budget,
            finite_eligible=eligible,
            finite_pairs=len(all_pairs),
            max_arc_coefficient_support=max((x[0] for x in arc_width), default=0),
            arc_jump_counts=sorted(set(x[1] for x in arc_width)),
        )
    return out


def label_parity_test():
    out = {}
    for k in range(2, 10):
        count = 0
        for label in product(range(3), repeat=k):
            odd = [x == 1 for x in label]
            if sum(odd) % 2:
                continue
            if k % 2 == 0 and sum(odd[1::2]) % 2 != 1:
                continue
            count += 1
        expected = (3**k + 1) // 2 if k % 2 else ((3 ** (k // 2) - 1) // 2) ** 2
        need(count == expected, (k, count, expected))
        out[k] = count
        # Direct parity equations: beta odd, delta = cyclic differences.
        for h in product(range(2), repeat=k):
            if sum(h) % 2 != 1:
                continue
            delta = [(h[j - 1] + h[j]) % 2 for j in range(k)]
            need(sum(delta) % 2 == 0, 'cyclic parity')
            if k % 2 == 0:
                need(sum(delta[1::2]) % 2 == 1, 'even-length parity')
            else:
                solutions = [
                    q for q in (0, 1) if sum((h[j] + q) % 2 for j in range(k)) % 2 == 1
                ]
                need(solutions == [0], 'odd-length uniqueness')
    return out


def cyclic_block_budget():
    out = {}

    def mobius(n):
        fs = factor(n)
        return 0 if any(e > 1 for e in fs.values()) else (-1) ** len(fs)

    for k in range(2, 13):
        F, admitted = 0, 0
        by_j = {}
        for mask in range(1, 1 << k):
            T = [j for j in range(k) if mask >> j & 1]
            J = len(T)
            gaps = [(T[(i + 1) % J] - T[i]) % k or k for i in range(J)]
            if gcd(*gaps) != 1:
                continue
            need(J >= 2, 'nonconstant weight-one vector')
            F += 2**J
            admitted += 1
            by_j[J] = by_j.get(J, 0) + 1
            # Every feasible parity of the block values maps to delta parity,
            # augmented by exponent parity when the total A is odd.
            if k <= 8:
                for A_odd in (False, True):
                    # A representative block exponent-parity vector with this sum.
                    aa_mod2 = [int(A_odd)] + [0] * (J - 1)
                    labels = set()
                    for x in product(range(2), repeat=J):
                        if sum(a * b for a, b in zip(gaps, x)) % 2 != 1:
                            continue
                        delta = tuple((x[i - 1] + x[i]) % 2 for i in range(J))
                        E = sum(a * b for a, b in zip(aa_mod2, x)) % 2
                        labels.add((delta, E))
                    expected = 2 ** (J - 2 if k % 2 == 0 and not A_odd else J - 1)
                    need(
                        len(labels) == expected, (k, gaps, A_odd, len(labels), expected)
                    )
        formula = sum(
            mobius(d) * d * (3 ** (k // d) - 1) for d in range(1, k + 1) if k % d == 0
        )
        need(F == formula, (k, F, formula))
        out[k] = dict(
            admissible_jump_sets=admitted,
            by_jump_count=by_j,
            budget_if_k_or_A_odd=F // 2,
            budget_if_both_even=F // 4 if k % 2 == 0 else None,
        )
    return out


def widths():
    out = {}
    for W in [2, 5, 10, 20, 50, 100, 200, 500, 1000]:
        target = 2 * 3 ** (W + 1) - 2 ** (W + 1)
        total = 0
        for j in range(W + 1):
            total += comb(W, j) * (2 * 3 ** (j + 1) - 2 ** (j + 1))
            if total >= target:
                out[W] = j
                break
    return out


def avoidance():
    M, aa = 5 * 7 * 11, range(1, 9)
    good = [x for x in range(M) if gcd(x * (3 * x + 1), M) == 1]
    goodset = set(good)
    adj = {
        x: [(y, a) for a in aa if (y := (3 * x + 1) * pow(2, -a, M) % M) in goodset]
        for x in good
    }

    def route(start, end):
        prev = {start: None}
        q = deque([start])
        while q:
            x = q.popleft()
            if x == end:
                out = []
                while prev[x] is not None:
                    y, a = prev[x]
                    out.append((y, a, x))
                    x = y
                return list(reversed(out))
            for y, a in adj[x]:
                if y not in prev:
                    prev[y] = (x, a)
                    q.append(y)
        return None

    forward, backward = route(M - 1, 1), route(1, M - 1)
    need(forward and backward, 'fixed points in same component')
    need((M - 1, 1) in adj[M - 1] and (1, 2) in adj[1], 'mean-one/two loops')
    selected = None
    for t, u in product(range(31), repeat=2):
        cycle = [(M - 1, 1, M - 1)] * t + forward + [(1, 2, 1)] * u + backward
        word = [a for _, a, _ in cycle]
        k, A = len(word), sum(word)
        if 2**A <= 3**k or gcd(2**A - 3**k, M) != 1:
            continue
        selected = cycle, word, k, A
        break
    need(selected is not None, 'nonresonant positive word')
    cycle, word, k, A = selected
    C, B = 0, 0
    for a in word:
        C = 3 * C + 2**B
        B += a
    x = Fraction(C, 2**A - 3**k)
    ns, y = [], x
    for a in word:
        ns.append(y)
        need(gcd(y.numerator * y.denominator, M) == 1, 'unit residue')
        y = (3 * y + 1) / 2**a
    need(y == x and x > 0, 'positive rational closure')
    residues = [z.numerator * pow(z.denominator, -1, M) % M for z in ns]
    need(residues == [r for r, _, _ in cycle], 'literal residue walk')
    return dict(
        modulus=M,
        vertices=len(good),
        forward=forward,
        backward=backward,
        word=word,
        numerator=x.numerator,
        denominator=x.denominator,
        states=[str(z) for z in ns],
        mean=Fraction(A, k).__str__(),
    )


def sign_word():
    word = [1, 1, 1, 4]
    ns = [Fraction(x, 47) for x in [65, 121, 205, 331]]
    positive = [Fraction(3 * x + 1, 3 * x) for x in ns]
    negative = [Fraction(3 * (-x) - 1, 3 * (-x)) for x in ns]
    need(positive == negative, 'same word sign conjugation')
    for i, a in enumerate(word):
        need((3 * ns[i] + 1) / 2**a == ns[(i + 1) % 4], 'positive literal row')
        need((3 * (-ns[i]) - 1) / 2**a == -ns[(i + 1) % 4], 'negative literal row')
    return dict(
        word=word,
        positive_states=[str(x) for x in ns],
        negative_states=[str(-x) for x in ns],
        ratios=[str(r) for r in positive],
    )


def flat_rank_bound():
    out = {}
    for n, length in [(7, 5), (143, 5), (2375, 7)]:
        ns, aa, endpoint = literal(n, length=length)
        rs = [Fraction(3 * x + 1, 3 * x) for x in ns]
        classes = signature_classes(rs)
        rows = list(classes)
        fixed = [
            j for j, row in enumerate(rows) if any(p in (2, 3) for p, _ in classes[row])
        ]
        need(len(fixed) == 2, 'distinct 2/3 classes')
        r, b = rank(rows), len(rows)
        parity, zeros, accepted, local_parity = set(), set(), set(), {}
        for h in product(range(-1, 2), repeat=len(ns)):
            if sum(h) != 1 or sum(x * y for x, y in zip(h, aa)) <= 0:
                continue
            vals = [sum(x * y for x, y in zip(row, h)) for row in rows]
            parity.add(tuple(v % 2 for v in vals))
            zero = tuple(j for j, v in enumerate(vals) if v == 0)
            need(not set(zero) & set(fixed), 'fixed classes nonzero')
            need(rank([rows[j] for j in zero]) <= r - 1, 'zero rank')
            zeros.add(zero)
            local_parity.setdefault(zero, set()).add(tuple(v % 2 for v in vals))
            R = prod((x**z for x, z in zip(rs, h)), start=Fraction(1))
            if R.numerator - R.denominator == 1:
                accepted.add(R.denominator)
        F = sum(comb(b - 2, j) for j in range(min(r - 1, b - 2) + 1))
        need(len(parity) <= 2 ** (r - 1), 'parity image bound')
        need(len(zeros) <= F, 'flat count bound')
        observed_by_rank = {}
        for zero, parities in local_parity.items():
            d = rank([rows[j] for j in zero])
            observed_by_rank[d] = observed_by_rank.get(d, 0) + 1
            need(len(parities) <= 2 ** (r - d - 1), 'parity after zero constraints')
        for d, count in observed_by_rank.items():
            need(count <= comb(b - 2, d), 'flats of a given rank')
        bound = sum(
            comb(b - 2, d) * 2 ** (r - d - 1) for d in range(min(r - 1, b - 2) + 1)
        )
        need(len(accepted) <= bound, 'conditional finite consumer check')
        out[n] = dict(
            rows=len(ns),
            ratio_rank=r,
            signature_classes=b,
            flat_count_bound=F,
            observed_zero_sets=len(zeros),
            parity_count_bound=2 ** (r - 1),
            observed_parities=len(parity),
            label_budget=2 * 3 ** (b - 2),
            rank_budget=2 ** (r - 1) * F,
            weighted_flat_budget=bound,
            observed_zero_sets_by_rank=observed_by_rank,
            finite_accepted=sorted(accepted),
        )
    return out


def main():
    out = {
        'controls': control_test(),
        'parity_labels': label_parity_test(),
        'correct_width_threshold': widths(),
        'joint_avoidance': avoidance(),
        'same_word_sign': sign_word(),
        'flat_rank_bound': flat_rank_bound(),
        'cyclic_block_budget': cyclic_block_budget(),
    }
    (ROOT / 'checks.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(
            {
                'controls': {
                    key: {
                        k: v
                        for k, v in val.items()
                        if k
                        in (
                            'signature_classes',
                            'signature_budget',
                            'parity_budget',
                            'finite_pairs',
                            'finite_eligible',
                            'arc_jump_counts',
                        )
                    }
                    for key, val in out['controls'].items()
                },
                **{key: val for key, val in out.items() if key != 'controls'},
            },
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
