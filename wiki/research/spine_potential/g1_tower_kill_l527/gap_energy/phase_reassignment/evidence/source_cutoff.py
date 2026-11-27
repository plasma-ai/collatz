"""Direct replay of the bounded original-source absorption repair.

The source stays unsplit. Only its actual complete initial prefix is
absorbed, and every dyadic and outside-factor cost is checked exactly.
"""

import itertools
import json

from arithmetic import (
    HERE,
    c,
    check,
    fixture,
    out,
    prefix,
    valuation,
    chart_chain,
    stretch_ledger,
)
from operations import normalize_tolls
from phase_family import instance


def certificate(rows, q=3):
    B0, Bn, K, O, tolls = prefix(rows, len(rows), q)
    d0, dj = rows[0]['depth'], rows[-1]['d']
    M = B0 // q**d0
    D = sum(row['depth'] + row['o'] for row in rows)
    check(O + d0 == D + dj, 'same original bank in both source charts')
    original, blocks, description = normalize_tolls(rows, q)
    check(original == tolls, 'the same complete original toll list')
    blocks = [x // q**dj for x in blocks]
    source = q**D * M
    endpoint = (Bn // q**dj) << K
    check(source + sum(blocks) == endpoint, 'complete anchor-chart row')
    P = D + valuation(M, q)
    phases = [valuation(x, q) for x in blocks]
    high_count = sum(q >= P for q in phases)
    check(
        all(q >= P for q in phases[:high_count])
        and all(q < P for q in phases[high_count:]),
        'high phases form an initial segment',
    )
    J = description['blocks'][high_count - 1]['hi'] if high_count else 0
    KJ = sum(row['k'] for row in rows[:J])
    DJ = sum(row['depth'] + row['o'] for row in rows[:J])
    mJ = rows[J - 1]['m'] if J else M
    bank_out = out(M, q)
    if any(row['toll'] < 0 for row in rows):
        check(
            high_count == 0,
            'negative control uses only the empty absorption; no positive bound is imported',
        )
    check(
        valuation(mJ, q) >= DJ + valuation(M, q),
        'positive integral high-prefix bank has full ternary content',
    )
    check((2 * q - 3) ** KJ <= bank_out * (q - 1) ** KJ, 'exact original-source cutoff')
    check(out(mJ, q) <= bank_out, 'absorbed source outside price cannot increase')
    # Positive even states have y >= 2q-3, so the correction is at most
    # ((2q-2)/(2q-3))^KJ. The negative control has KJ=0; it does not
    # import this positive-state argument. No floating logarithm is used.
    check(
        (mJ << KJ) * (2 * q - 3) ** KJ <= q**DJ * M * (2 * q - 2) ** KJ,
        'complete positive-prefix multiplicative correction paid',
    )
    absorbed = source + sum(blocks[:high_count])
    check(
        absorbed == (q ** (D - DJ) * mJ) << KJ,
        'absorbed source is an actual prefix state',
    )
    remaining = blocks[high_count:]
    check(
        all(x % (1 << KJ) == 0 for x in remaining),
        'every remaining dyadic start pays division',
    )
    new_terms = [absorbed >> KJ] + [x >> KJ for x in remaining]
    check(sum(new_terms) == endpoint >> KJ, 'full divided normal-form identity')
    check(
        all(
            valuation(a, q) > valuation(b, q) for a, b in zip(new_terms, new_terms[1:])
        ),
        'strict full-row normalized phase order',
    )
    if remaining:
        check(
            valuation(new_terms[1], 2) == 0,
            'first remaining toll starts at the paid cut',
        )
    else:
        check(K == KJ, 'absorbing every block makes the entire clock bounded')
    # For an unsplit source, only subsets containing its equal-phase block
    # and no lower block can have excess. Enumerate all choices of higher
    # blocks in those cases; all other subsets have a unique least phase.
    groups = excess = 0
    if P in phases:
        equal = phases.index(P)
        check(equal < 20, 'declared finite subset replay bound')
        for bits in itertools.product((0, 1), repeat=equal):
            chosen = [source, blocks[equal]] + [
                x for take, x in zip(bits, blocks[:equal]) if take
            ]
            gamma = valuation(sum(chosen), q) - P
            check(q**gamma <= bank_out**2, 'full normalized source-excess price')
            groups += 1
            excess = max(excess, gamma)
    return dict(
        rows=len(rows),
        high_blocks=high_count,
        absorbed_rows=J,
        absorbed_clock=KJ,
        source_groups=groups,
        maximum_source_excess=excess,
    )


def run():
    results = []
    for name in ('crt', 'deep'):
        rows = fixture(name)
        for stop in range(1, len(rows) + 1):
            results.append(dict(family=name, **certificate(rows[:stop])))
    for t in (2, 4, 6, 20, 100):
        x = 2 * (8 * 3 ** (t - 1) - 1) - 1
        orbit = [x]
        for bit in (1, 0, 0, 1, 0, 1, 0):
            check(x & 1 == bit, 'source-cancellation family actual parity')
            x = (3 * x + 1) // 2 if bit else x // 2
            orbit.append(x)
        result = certificate(c.chain_rows(orbit, [0, 3, 5]))
        check(
            result['absorbed_clock'] == 3 and result['absorbed_rows'] == 1,
            'source-cancellation family pays exactly its first complete prefix',
        )
        results.append(dict(family='source_cancellation', t=t, **result))
    for D, s in ((6, 0), (6, 1), (6, 2), (9, 0)):
        data = instance(D, s)
        x = int(data['seed_hex'], 16)
        word = (
            [1] * D + [0] + [1] * D + [0] * data['g'] + [1] * data['next_depth'] + [0]
        )
        orbit = [x]
        for bit in word:
            check(x & 1 == bit, 'phase-reversal family actual parity')
            x = (3 * x + 1) // 2 if bit else x // 2
            orbit.append(x)
        rows = c.chain_rows(orbit, [0, D + 1, 2 * D + 1 + data['g']])
        results.append(dict(family='phase_reversal', D=D, s=s, **certificate(rows)))
    for q, sign, seed, period in [(3, -1, 5, [1, 1, 0]), (5, 1, 1, [1, 1, 0, 0, 0])]:
        word = period * 4
        x = seed
        xs = [x]
        for bit in word:
            check(x & 1 == bit, 'absorption control actual parity')
            x = (q * x + sign) // 2 if bit else x // 2
            xs.append(x)
        ys = [(q - 2) * x + sign for x in xs]
        check(
            ys == chart_chain(word, q, sign, ys[0]), 'absorption control source chart'
        )
        if q == 5:
            check(all(y % 3 == 1 for y in ys), 'five absorption source congruence')
        rows = stretch_ledger(ys, word, [i * len(period) for i in range(4)], q, sign)
        results.append(dict(family='control', q=q, sign=sign, **certificate(rows, q)))
    sampled = positive_cuts = source_groups = 0
    for seed in range(1, 501):
        orbit = c.tolls.complete_orbit(seed)
        anchors = c.tolls.pd_anchors(orbit)
        if len(anchors) < 2:
            continue
        rows = c.chain_rows(orbit, anchors)
        for stop in range(1, len(rows) + 1):
            result = certificate(rows[:stop])
            sampled += 1
            positive_cuts += result['absorbed_clock'] > 0
            source_groups += result['source_groups']
    check(
        (sampled, positive_cuts, source_groups) == (4970, 344, 330),
        'complete declared actual-prefix cutoff domain',
    )
    summary = dict(
        actual_prefixes=sampled,
        positive_cuts=positive_cuts,
        exceptional_source_groups=source_groups,
        fixtures=results,
    )
    (HERE / 'source_cutoff.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary))
