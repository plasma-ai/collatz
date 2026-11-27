"""Exact finite controls; logarithmic height ratios are diagnostics only.

No finite fixture is asserted to be a divergent H1 integer orbit.
Run through the evidence producer; all finite checks use explicit exceptions.
"""

from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from pathlib import Path

from artifacts import artifact_path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def v2(n):
    require(n > 0, 'v2 requires positive input')
    return (n & -n).bit_length() - 1


def orbit(n, count, a=3, c=1):
    xs = [n]
    for _ in range(count - 1):
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs


def through_repeat(n, a=3, c=1, limit=10000):
    xs, seen = [], {}
    while n not in seen:
        require(len(xs) < limit, 'fixture did not finish')
        seen[n] = len(xs)
        xs.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return xs, seen[n], len(xs) - seen[n]


def primitive_23(n):
    n = abs(n)
    if not n:
        return n
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def return_rows(n):
    xs, preperiod, period = through_repeat(n)
    depths = [v2(x + 1) for x in xs]
    # One complete cycle suffices: every later cycle has its scores lower.
    score = [3 * d - 2 * t for t, d in enumerate(depths)]
    best = -(10**100)
    pd = []
    for t in range(len(xs) - 1, -1, -1):
        best = max(best, score[t])
        if score[t] == best and depths[t] and (t == 0 or xs[t - 1] % 2 == 0):
            pd.append(t)
    pd.reverse()
    rows = []
    for t, q in zip(pd, pd[1:]):
        if t >= preperiod:
            continue
        D, Dnext = depths[t], depths[q]
        g = q - t - D
        require(g >= 1, 'separate maximal runs need a gap')
        m, mnext = (xs[t] + 1) >> D, (xs[q] + 1) >> Dnext
        e, toll = 0, 0
        for i in range(g):
            if xs[t + D + i] % 2:
                toll *= 3
                e += 1
            else:
                toll += 1 << i
        lhs = (1 << (g + Dnext)) * mnext
        rhs = 3 ** (D + e) * m
        require(lhs - rhs == toll, 'complete core return identity')
        require(toll > 0, 'positive return toll')
        require(
            all(xs[t + j] + 1 == 3**j * (xs[t] + 1) // 2**j for j in range(D + 1)),
            'literal full odd run',
        )
        H = max(lhs, rhs)
        rows.append(
            dict(
                t=t,
                next=q,
                D=D,
                Dnext=Dnext,
                g=g,
                e=e,
                clearance=3 * Dnext - 2 * g,
                m=str(m),
                mnext=str(mnext),
                A=g + Dnext,
                B=D + e,
                toll=str(toll),
                lhs=str(lhs),
                rhs=str(rhs),
                log_toll_over_log_H=math.log(toll) / math.log(H),
                core23_bits=primitive_23(m).bit_length(),
                next_core23_bits=primitive_23(mnext).bit_length(),
                toll23_bits=primitive_23(toll).bit_length(),
                relative_depth=D / math.log2(xs[t] + 1),
            )
        )
    return dict(n=str(n), preperiod=preperiod, period=period, returns=rows)


def nontrivial_quadruples(xs):
    pairs = Counter((i + j, x + y) for i, x in enumerate(xs) for j, y in enumerate(xs))
    N = len(xs)
    return sum(c * c for c in pairs.values()) - (2 * N * N - N)


def bank_test(n, N, a=3, c=1):
    xs = orbit(n, N, a, c)
    odd_count = 0
    slopes = []
    for x in xs:
        slopes.append((3 if a == 3 else a) ** odd_count)
        odd_count += x % 2
    shifts = [slopes[t] << (N - t) for t in range(N)]
    buckets = defaultdict(list)
    for i in range(N):
        for j in range(i, N):
            buckets[i + j].append((i, j, shifts[i] + shifts[j], xs[i] + xs[j]))
    forbidden = set()
    comparisons = 0
    for bucket in buckets.values():
        require(
            len({r[2] for r in bucket}) == len(bucket), 'symbolic slope Sidon property'
        )
        for i, row in enumerate(bucket):
            for other in bucket[i + 1 :]:
                da, db = row[2] - other[2], row[3] - other[3]
                comparisons += 1
                require(da != 0, 'no identity independent of source bank')
                if (-db) % da == 0 and (-db) // da >= 0:
                    forbidden.add((-db) // da)
    bank = 0
    while bank in forbidden:
        bank += 1
    new_n = n + (bank << N)
    ys = orbit(new_n, N, a, c)
    require(
        ys == [x + bank * d for x, d in zip(xs, shifts)], 'same-word bank transport'
    )
    require([x % 2 for x in xs] == [x % 2 for x in ys], 'literal parities retained')
    require(nontrivial_quadruples(ys) == 0, 'chosen bank has Sidon graph')
    return dict(
        n=str(n),
        N=N,
        a=a,
        c=c,
        comparisons=comparisons,
        original_nontrivial=nontrivial_quadruples(xs),
        forbidden_nonnegative_banks=sorted(forbidden),
        bank=bank,
        new_n=str(new_n),
        new_nontrivial=0,
    )


def corrected_tape(K=24):
    # Stage k (k>=1): D=3k+2 ones, then gap 0(110)^k0 of length D.
    tape, stages = [], []
    t, log_gain = 0, 0.0
    for k in range(1, K + 1):
        D = 3 * k + 2
        gap = [0] + [1, 1, 0] * k + [0]
        require(len(gap) == D and sum(gap) == 2 * k, 'literal bounded-run gap')
        tape.extend([1] * D + gap)
        stages.append((k, t, D))
        t += 2 * D
    depths = [0] * len(tape)
    for t in range(len(tape) - 1, -1, -1):
        depths[t] = (1 + (depths[t + 1] if t + 1 < len(tape) else 0)) if tape[t] else 0
    scores = [3 * d - 2 * t for t, d in enumerate(depths)]
    suffix = [0] * len(scores)
    current = -(10**100)
    for t in range(len(scores) - 1, -1, -1):
        current = max(current, scores[t])
        suffix[t] = current
    rows = []
    for k, t, D in stages[:-1]:
        cutoff = (4 * D - 9) // 5
        actual = [j for j in range(D) if scores[t + j] == suffix[t + j]]
        require(actual == list(range(cutoff + 1)), 'infinite-formula pd locations')
        require(
            all(scores[j] < suffix[j] for j in range(t + D, t + 2 * D)),
            'no gap time is pd',
        )
        gain = (5 * k + 2) * math.log2(3) - (6 * k + 4)
        log_gain += gain
        rows.append(
            dict(
                k=k,
                D=D,
                g=D,
                odd_gap=2 * k,
                clearance=D + 9,
                pd_min_depth=D - cutoff,
                log2_linear_gain=gain,
                cumulative_log2_gain=log_gain,
            )
        )
    # Reconstruct a positive finite realizer of the entire chosen word.
    L = len(tape)
    modulus = 1 << L
    residue, odd = 0, 0
    for t, bit in enumerate(tape):
        if bit:
            odd += 1
            residue -= (1 << t) * pow(3, -odd, modulus)
    residue %= modulus
    n = residue or modulus
    xs = orbit(n, L)
    require([x % 2 for x in xs] == tape, 'finite positive integer realization')
    return dict(
        stages=K,
        length=L,
        finite_source_bits=n.bit_length(),
        finite_source=str(n),
        rows=rows,
        warning='Different K gives a different source; no infinite integer is constructed.',
    )


def periodic_controls():
    out = []
    for a, c, n, p in [(3, 1, 1, 2), (3, -1, 5, 3), (5, 1, 13, 7)]:
        for N in (1, p, 2 * p + 3, 101):
            xs = orbit(n, N, a, c)
            coeff = Counter()
            for t, x in enumerate(xs):
                coeff[t, x] += 1
                coeff[t + p, x] -= 1
            energy = 2 + sum(v * v for v in coeff.values())
            require(energy <= 2 + 2 * p, 'complete periodic multiplier energy')
            # Check both literal graph identities, terminal row included.
            full = {(t, 2 * x): 1 for t, x in enumerate(xs)}
            shifted = Counter({(0, 2 * n): 1})
            for t, x in enumerate(xs):
                shifted[t + 1, x if x % 2 == 0 else a * x + c] += 1
            terminal_x = orbit(n, N + 1, a, c)[-1]
            shifted[N, 2 * terminal_x] -= 1
            require(
                {k: v for k, v in shifted.items() if v} == full, 'paid source identity'
            )
            out.append(dict(a=a, c=c, n=n, p=p, N=N, energy=energy))
    return out


def main():
    result = dict(
        returns=[
            return_rows(n)
            for n in (9785245695, 28421783759099645432693444557934690303, 27)
        ],
        banks=[
            bank_test(*args)
            for args in [
                (27, 40),
                (27, 60),
                (9785245695, 130),
                (28421783759099645432693444557934690303, 130),
                (5, 24, 3, -1),
                (13, 24, 5, 1),
            ]
        ],
        corrected_tape=corrected_tape(),
        periodic_controls=periodic_controls(),
    )
    output = artifact_path(Path(__file__).stem + '.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    for item in result['returns']:
        print('returns', item['n'], 'preperiod', item['preperiod'])
        for row in item['returns'][:4]:
            print(
                {
                    k: row[k]
                    for k in (
                        't',
                        'next',
                        'D',
                        'Dnext',
                        'g',
                        'e',
                        'clearance',
                        'log_toll_over_log_H',
                        'core23_bits',
                        'next_core23_bits',
                        'toll23_bits',
                    )
                }
            )
    print('banks', result['banks'])
    print(
        'tape',
        {
            k: result['corrected_tape'][k]
            for k in ('stages', 'length', 'finite_source_bits')
        },
    )
    print('periodic controls', len(result['periodic_controls']))
    print('all exact checks passed; ratios are diagnostic', output)


if __name__ == '__main__':
    main()
