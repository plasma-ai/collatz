"""Native prefix junctions via their common formal preimage of center 1.

The actual original is specified by h=3940 and positive odd t. We never
expand it: its residual v is computed modulo the full binary word guard.
This bounded experiment supplies no assertion of eventual coverage.
"""

from fractions import Fraction as Q

from util.common import require as need


def prefixes(vmod, multiplier, count):
    x = 1 + multiplier * vmod
    A, B, D = multiplier, 1, 1
    out = []
    word = ''
    for i in range(count + 1):
        out.append(dict(clock=i, word=word, A=A, B=B, D=D, root=Q(D - B, A)))
        if x & 1:
            word += 'O'
            x = (3 * x + 1) // 2
            A *= 3
            B = 3 * B + D
        else:
            word += 'E'
            x //= 2
        D *= 2
    return out


def run(t=7429, length=512):
    need(t > 0 and t % 2 == 1, 'positive odd original t')
    h = 3940
    K = length
    Delta = 243 * (1 << h) * t
    Wmod = (pow(3, Delta, 1 << (h + 2 + K)) - 1) >> (h + 2)
    vmod = pow(3, 2479, 1 << K) * Wmod % (1 << K)
    left = prefixes(vmod, 1, K)
    right = prefixes(vmod, 6561, K)
    byroot = {}
    for p in right:
        byroot.setdefault(p['root'], []).append(p)
    last_left = left[0]
    last_right = right[0]
    lower = 3**2479
    rows = []
    first_unpaid = []
    for lp in left[1:]:
        candidates = [
            q for q in byroot.get(lp['root'], []) if q['clock'] >= last_right['clock']
        ]
        if not candidates:
            continue
        rp = min(candidates, key=lambda q: q['clock'])
        slope = Q(lp['A'], lp['D']) - Q(last_left['A'], last_left['D'])
        offset = Q(lp['B'], lp['D']) - Q(last_left['B'], last_left['D'])
        down = slope <= 0 and slope * lower + offset < 0
        if not down:
            if len(first_unpaid) < 4:
                first_unpaid.append([lp['clock'], rp['clock'], str(lp['root'])])
            continue
        ratio = Q(rp['A'] * lp['D'], rp['D'] * lp['A'])
        root = lp['root']
        need(Q(rp['B'] - rp['D'], rp['A']) == -root, 'zero affine defect')
        rows.append(
            dict(
                source_clock=lp['clock'],
                head_clock=rp['clock'],
                source_suffix=lp['word'][last_left['clock'] :],
                head_suffix=rp['word'][last_right['clock'] :],
                new_ratio=str(ratio),
                common_root=str(root),
                source_affine=[lp['A'], lp['B'], lp['D']],
                head_affine=[rp['A'], rp['B'], rp['D']],
                guard_bits=max(lp['clock'], rp['clock']),
                source_decrease=True,
            )
        )
        last_left, last_right = lp, rp
    normalization = None
    ratio = Q(last_right['A'] * last_left['D'], last_right['D'] * last_left['A'])
    if ratio == 16 and last_right['clock'] + 4 <= K:
        rp = right[last_right['clock'] + 4]
        need(rp['word'][last_right['clock'] :] == 'OEOE', 'native final normalization')
        need(rp['root'] == last_left['root'], 'normalization keeps center')
        ratio = Q(rp['A'] * last_left['D'], rp['D'] * last_left['A'])
        need(ratio == 9, 'final normalized ratio')
        normalization = dict(
            source_clock=last_left['clock'],
            head_clock=rp['clock'],
            word='OEOE',
            new_ratio='9',
            source_decrease=False,
        )
    return dict(
        t=t,
        h=h,
        length=K,
        v_mod=vmod,
        steps=rows,
        nondecreasing_matches=first_unpaid,
        last_clocks=[last_left['clock'], last_right['clock']],
        final_normalization=normalization,
        all_remaining_clocks='bounded search only; no eventual absence',
    )
