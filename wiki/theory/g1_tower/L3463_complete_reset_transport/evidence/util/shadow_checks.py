"""Exact auxiliary checks for the retained failure analysis."""

import json
import math
from fractions import Fraction as F
from reset_common import qm, ex, ROOT, ck

qmod = qm


def valuation(x):
    return None if x == 0 else (abs(x) & -abs(x)).bit_length() - 1


def log(x):
    return math.log2(x.numerator) - math.log2(x.denominator)


def word_from_depths(ds, gs):
    return [b for d, g in zip(ds, gs) for b in [1] * d + [0] * g]


def shadows(word, a, s, original_bank=None):
    k = c = 0
    hist = []
    for n, b in enumerate(word):
        if b and (n == 0 or not word[n - 1]):
            D = 0
            while n + D < len(word) and word[n + D]:
                D += 1
            if n + D < len(word):
                hist.append(
                    dict(
                        n=n,
                        D=D,
                        h=n + D,
                        coeff=[(a - 2) * c + s * 2**n, (a - 2) * a**k],
                    )
                )
        if b:
            c = a * c + s * 2**n
            k += 1
    N = len(word)
    M = -c * pow(a, -k, 2**N) % 2**N
    if M == 0:
        M = 2**N
    d0 = hist[0]['D']
    if original_bank is not None:
        M = (2**d0 * original_bank - s) // (a - 2)
    x = M
    for b in word:
        ck(x % 2 == b, 'shadows: exact obligation 50')
        x = (a * x + s) // 2 if b else x // 2
        ck(x > 0, 'shadows: exact obligation 52')
    x0 = M
    M = ((a - 2) * x0 + s) // 2**d0
    ck(2**d0 * M == (a - 2) * x0 + s and M > 0, 'shadows: exact obligation 55')
    for r in hist:
        p, q = r['coeff']
        ck(q % (a - 2) == 0, 'shadows: exact obligation 58')
        p, q = (p - s * q // (a - 2), 2**d0 * q // (a - 2))
        r['coeff'] = [p, q]
        ck(valuation(p + q * M) == r['h'], 'shadows: exact obligation 61')
        r['g'] = math.gcd(p, q)
        r['gain'] = F(2 ** r['h'] * (r['g'] >> valuation(r['g'])), abs(p) + abs(q))
        if p + q * M:
            ck(r['gain'] <= M, 'shadows: exact obligation 65')
    return (M, hist)


def search(word, label, a, s, original_bank=None):
    M, hist = shadows(word, a, s, original_bank)
    bestscore = -(10**9)
    candidates = []
    for r in reversed(hist):
        score = 3 * r['D'] - 2 * r['n']
        if score >= bestscore:
            candidates.append(r)
            bestscore = score
    candidates.reverse()
    candidates = [r for r in candidates if r['h'] <= len(word) - 32]
    if label == 'burst':
        candidates = [r for r in candidates if r['D'] > 3]
    pairs = []
    for r, t in zip(candidates, candidates[1:]):
        h, hh = (r['h'], t['h'])
        if hh < h:
            continue
        pair = dict(
            n=r['n'],
            n_next=t['n'],
            D=r['D'],
            D_next=t['D'],
            h_gap=hh - h,
            raw_extra_bits=0,
        )
        single = max(r['gain'], t['gain'])
        for align in [False, True]:
            scale = 2 ** (hh - h) if align else 1
            best = F(0)
            witness = None
            maxextra = -(10**9)
            for alpha in range(1, 32):
                for beta in range(1, 32):
                    p = alpha * scale * r['coeff'][0] + beta * t['coeff'][0]
                    q = alpha * scale * r['coeff'][1] + beta * t['coeff'][1]
                    val = p + q * M
                    if not val:
                        continue
                    ev = valuation(val)
                    ck(ev < len(word), 'shadows: exact obligation 106')
                    base = min(h + valuation(alpha * scale), hh + valuation(beta))
                    maxextra = max(maxextra, ev - base)
                    if not align and hh - h > 4:
                        ck(ev == h + valuation(alpha), 'shadows: exact obligation 110')
                    g = math.gcd(p, q)
                    raw = F(2**ev, abs(p) + abs(q))
                    gain = raw * (g >> valuation(g))
                    ck(gain <= M, 'shadows: exact obligation 114')
                    if gain > best:
                        best = gain
                        witness = dict(
                            alpha=alpha,
                            beta=beta,
                            valuation=ev,
                            odd_content=g >> valuation(g),
                            content_bits=log(F(g >> valuation(g))),
                            gain_bits=log(gain),
                        )
            pair['aligned' if align else 'raw'] = dict(
                best_gain_bits=log(best),
                improvement_over_single_bits=log(best / single),
                max_dyadic_extra=maxextra,
                witness=witness,
            )
        pairs.append(pair)
    result = dict(
        label=label,
        a=a,
        s=s,
        word_length=len(word),
        bank=M,
        finite_suffix_dominant_pairs=pairs,
        all_shadow_roots_nonpositive=all(
            (r['coeff'][0] * r['coeff'][1] >= 0 for r in hist)
        ),
    )
    print(
        label,
        a,
        s,
        'pairs',
        len(pairs),
        'unscaled cancellation pairs',
        sum((r['raw']['max_dyadic_extra'] > 0 for r in pairs)),
        'best aligned improvement',
        max(
            (r['aligned']['improvement_over_single_bits'] for r in pairs), default=None
        ),
        'nonpositive roots',
        result['all_shadow_roots_nonpositive'],
        flush=True,
    )
    return result


def check_shadows():
    phi = ex.binary(1200)
    support = [j for j, c in enumerate(phi) if c]
    ds = [3] + [b - a for a, b in zip(support, support[1:])]
    binary = word_from_depths(ds, [1] * len(ds))
    asset = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    burst = word_from_depths(asset['depths'], asset['gaps'] + [1])
    out = []
    for name, word in [('binary', binary), ('burst', burst)]:
        for a, s in [(3, 1), (3, -1), (5, 1)]:
            original_bank = asset['M'] if name == 'burst' and (a, s) == (3, 1) else None
            out.append(search(word, name, a, s, original_bank))
    M = 7
    p = q = 3
    e = 3
    ck(
        valuation(p + q * M) == e,
        'shadow content example has the stated actual precision',
    )
    ck(F(2**e * math.gcd(p, q), p + q) == 4, 'shadows: exact obligation 149')
    ck(F(2**e, p + q) == F(4, 3), 'shadows: exact obligation 150')
    return out
