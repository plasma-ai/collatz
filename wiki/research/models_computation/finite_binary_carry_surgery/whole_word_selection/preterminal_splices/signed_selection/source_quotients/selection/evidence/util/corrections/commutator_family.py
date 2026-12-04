"""Exact conjugate-commutator family with literal source-cut substitutions."""
from .block_circuits import *
from itertools import product

def circuit_family():
    C = 'abAB'
    ans = {}
    for length in (1, 2):
        for gs in product('abAB', repeat=length):
            g = ''.join(gs)
            if len(free_reduce(g)) != length:
                continue
            Cg = free_reduce(g + C + inv(g))
            group = free_reduce(C + Cg + inv(C) + inv(Cg))
            pos = ''.join(({'a': 'a', 'b': 'b', 'A': 'bc', 'B': 'ca'}[c] for c in group))
            red = relator_reduce(pos)
            if not red:
                continue
            if not old_coeff(red) == ({}, {}):
                raise RuntimeError('old_coeff(red) == ({}, {})')
            can = min((red[i:] + red[:i] for i in range(len(red))))
            ans.setdefault(can, g)
    return ans

def fast_phases(w, m, d):
    a, s, q = md(w, m)
    D = q - a
    z = d * s
    vals = []
    for e in w:
        vals.append(z)
        num = m * z + d * D if e else z
        if not num % 2 == 0:
            raise RuntimeError('num % 2 == 0')
        z = num // 2
    if not z == d * s:
        raise RuntimeError('z == d * s')
    return (vals, D)

def family_tests(family):
    fixtures = [('11010101', 13), ('11100', 235), ('0000111111101', 233)]
    summaries = []
    for source, d in fixtures:
        word = w_(source)
        M = int(max(mp(word, 3, d)))
        rows = []
        for meta, g in family.items():
            count = 0
            cap = 0
            ints = 0
            best = None
            bestcap = None
            for start in range(len(word)):
                w = word[start:] + word[:start]
                xs = mp(w, 3, d)
                for i, j in combinations(range(1, len(word)), 2):
                    parts = [w[:i], w[i:j], w[j:]]
                    W = sum((parts['abc'.index(c)] for c in meta), [])
                    nums, Dp = fast_phases(W, 3, d)
                    maximum = F(max(nums), Dp)
                    minimum = F(min(nums), Dp)
                    capped = 0 < minimum and maximum < M
                    integer = nums[0] % Dp == 0
                    R, H = circuit_coeff(parts, meta)
                    boundaries = [xs[0], xs[i], xs[j]]
                    quotient = sum((r * x for r, x in zip(R, boundaries)))
                    if not quotient.denominator == 1:
                        raise RuntimeError('quotient.denominator == 1')
                    if not quotient / H == F(nums[0], Dp):
                        raise RuntimeError('quotient / H == F(nums[0], Dp)')
                    count += 1
                    cap += capped
                    ints += integer
                    if best is None or maximum < F(best['maximum']):
                        row = dict(start=start, cuts=[i, j], parts=list(map(s_, parts)), word=s_(W), R=R, H=H, boundaries=list(map(str, boundaries)), quotient=str(quotient), remainder=str(quotient % H), maximum=str(maximum), minimum=str(minimum), capped=capped, integer=integer)
                        best = row
                    if capped and (bestcap is None or maximum < F(bestcap['maximum'])):
                        bestcap = dict(start=start, cuts=[i, j], word=s_(W), R=R, H=H, quotient=str(quotient), remainder=str(quotient % H), maximum=str(maximum), integer=integer)
                    if not not (capped and integer):
                        raise RuntimeError('A supplier candidate: inspect!')
            rows.append(dict(meta=meta, conjugator=g, tests=count, capped=cap, integral=ints, best=best, best_capped=bestcap))
        summaries.append(dict(source=source, d=d, M=M, circuits=rows))
    return summaries
