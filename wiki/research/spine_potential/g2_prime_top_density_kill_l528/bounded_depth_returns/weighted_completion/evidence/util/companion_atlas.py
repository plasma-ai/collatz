"""First test beyond complement-centered block maps; complete guards retained."""

from __future__ import annotations

from bisect import bisect_left
from itertools import combinations, product
from math import gcd

from util.binary_carry_controls import literal

P, Q, D = 243, 128, 115


def weight(w):
    r = 0
    qi = 1
    for s in w:
        r = P * r + int(s) * qi
        qi *= Q
    return r


def classify(a, b, c, k):
    for j in range(1, k + 1):
        if a == Q**j and b == P**j:
            if c in {-D * weight(w) for w in product((0, 1), repeat=j)}:
                return 'ordinary_predecessor'
    if 2 * c == a - b:
        return 'complement_center'
    return 'other_center'


def run(panel):
    results = []
    for row in panel:
        y = row['source']
        for j, s in enumerate(row['word']):
            if y % Q != int(s):
                raise ArithmeticError('retained source has wrong branch')
            y = P * (y // Q) + int(s)
            if j == 23 and y != row['center']:
                raise ArithmeticError('retained source has wrong center')
        if y != row['terminal']:
            raise ArithmeticError('retained source has wrong terminal')
    for k in range(1, 7):
        H = (P**k - Q**k) // D
        words = sorted(
            (weight(w), ''.join(map(str, w))) for w in product((0, 1), repeat=k)
        )
        pairs = sorted(
            (rv - ru, ru, u, v) for (ru, u), (rv, v) in combinations(words, 2)
        )
        diffs = [r[0] for r in pairs]
        kept = {}
        for dx, ru, u, v in pairs:
            for ix in range(bisect_left(diffs, dx)):
                dy, rt, t, w = pairs[ix]
                g = gcd(dx, dy)
                a, b = dy // g, dx // g
                num = a * ru - b * rt
                if num % H:
                    continue
                c = num // H
                if (c - (a - b) * 107) % D:
                    continue
                key = (a, b, c)
                if key not in kept:
                    kept[key] = dict(
                        a=a,
                        b=b,
                        c=c,
                        kind=classify(a, b, c, k),
                        input=[u, v],
                        output=[t, w],
                    )
        counts = {
            tag: sum(r['kind'] == tag for r in kept.values())
            for tag in ('ordinary_predecessor', 'complement_center', 'other_center')
        }
        other = [r for r in kept.values() if r['kind'] == 'other_center']
        for rr in kept.values():
            for src, dst in zip(rr['input'], rr['output']):
                carry = rr['c']
                for s, t in zip(src, dst):
                    num = P * carry - D * (rr['a'] * int(s) - rr['b'] * int(t))
                    if num % Q:
                        raise ArithmeticError('nonintegral block carry')
                    carry = num // Q
                    if not -rr['b'] <= carry <= rr['a']:
                        raise ArithmeticError('block carry outside full bound')
                if carry != rr['c']:
                    raise ArithmeticError('block carry did not close')
        eligible = grammar_hits = guard_hits = combined_hits = 0
        max_domain = 0
        coverage = []
        inverse = dict(words)
        for rr in kept.values():
            if rr['kind'] == 'ordinary_predecessor' or rr['b'] % 2 == 0:
                continue
            eligible += 1
            a, b, c = rr['a'], rr['b'], rr['c']
            domain = {}
            for ru, u in words:
                num = a * ru - c * H
                if num % b == 0 and num // b in inverse:
                    domain[u] = inverse[num // b]
            max_domain = max(max_domain, len(domain))
            for row in panel:
                y, w = row['source'], row['word']
                guard = (a * y - c - b * 107) % (b * D) == 0
                compatible = all(
                    any(v.startswith(w[i : i + k]) for v in domain)
                    for i in range(0, len(w), k)
                )
                grammar_hits += compatible
                guard_hits += guard
                combined_hits += guard and compatible
                if guard and compatible:
                    yp = (a * y - c) // b
                    yy = yp
                    for _ in w:
                        if yy % Q not in (0, 1):
                            raise ArithmeticError(
                                'odd-denominator code did not preserve known precision'
                            )
                        yy = P * (yy // Q) + yy % Q
                    coverage.append(
                        dict(a=a, b=b, c=c, source=y, companion=yp, smaller=0 < yp < y)
                    )
        results.append(
            dict(
                block_length=k,
                block_pairs=len(pairs),
                distinct_maps=len(kept),
                counts=counts,
                other_maps=other,
                ratios=sorted(
                    {
                        (r['a'], r['b'])
                        for r in kept.values()
                        if r['kind'] != 'ordinary_predecessor'
                    }
                ),
                coverage=dict(
                    odd_nonpredecessor_rules=eligible,
                    max_domain=max_domain,
                    grammar_rule_cell_hits=grammar_hits,
                    full_guard_rule_cell_hits=guard_hits,
                    combined_rule_cell_hits=combined_hits,
                    rows=coverage,
                ),
                examples={
                    tag: next((r for r in kept.values() if r['kind'] == tag), None)
                    for tag in counts
                },
            )
        )

    # Positive original-source test for a non-complement center.
    rr = results[2]['other_maps'][0]
    a, b, c = rr['a'], rr['b'], rr['c']
    src = ''.join(rr['input'][int(s)] for s in '0101')
    dst = ''.join(rr['output'][int(s)] for s in '0101')
    N = len(src)
    M = Q**N
    low = D * weight(src) * pow(P, -N, M) % M
    k0 = ((c - (a - b) * 107) // D) * pow(a, -1, b) % b
    odd_residue = 107 + D * k0
    y = low + M * ((odd_residue - low) * pow(M, -1, b * D) % (b * D))
    yp = (a * y - c) // b
    if not (a * y - c == b * yp and 1 < yp < y and yp % D == y % D == 107):
        raise ArithmeticError('other-center full guard')
    literal(y, src)
    literal(yp, dst)
    results[2]['other_center_literal'] = dict(
        source=y,
        companion=yp,
        input_word=src,
        output_word=dst,
        a=a,
        b=b,
        c=c,
        native_steps=7 * N,
        full_source_guard=(a * y - c - b * 107) % (b * D),
    )
    return results
