"""Exact fixed-conductor targets and adaptive-pivot controls."""

import json
import math
import random
from fractions import Fraction as F
from pathlib import Path

from operation_checks import word


def check(test, message):
    if not test:
        raise ValueError(message)


def residual(vals, c, offset=1):
    _, _, rho, delta = word(vals)
    return offset * ((c - 3) * rho - delta)


def normalize(x, modulus, centered):
    result = x % modulus
    if centered and 2 * result > modulus:
        result -= modulus
    return result


def odd_cycle(vals, offset):
    _, _, rho, D = word(vals)
    start = F(offset * rho, D)
    n, yy = start, []
    for a in vals:
        yy.append(n)
        n = (3 * n + offset) / 2**a
    check(n == start, 'Odd cycle failed to close')
    check(all(y.denominator == 1 and y.numerator % 2 for y in yy),
          'Control does not have literal odd integer entries')
    return yy


def blocks_of(vals):
    out = []
    for a in vals:
        if out and out[-1][0] == a:
            out[-1] = (a, out[-1][1] + 1)
        else:
            out.append((a, 1))
    return out


def trace(vals, offset, centered):
    A, qs, rho, D = word(vals)
    check(D > 0 and offset > 0 and offset % 2 == 1, 'Wrong control domain')
    check(offset * rho % D == 0, 'No full integral affine point')
    n = offset * rho // D
    initial_q = {c: residual(vals, c, offset) // D for c in (4, 8)}
    targets = {4: 0, 8: 0}
    remaining, prefix = list(vals), []
    rows = []

    def record():
        Av, _, rv, Dv = word(remaining)
        Ap, _, rp, Dp = word(prefix)
        current = {c: residual(remaining, c, offset) for c in (4, 8)}
        quotients = {}
        raw_targets, raw_quotients = {}, {}
        for c in (4, 8):
            check((current[c] - targets[c]) % D == 0,
                  'Exact target transport lost divisibility')
            quotients[c] = (current[c] - targets[c]) // D
            raw_targets[c] = F(-3**len(remaining) * residual(prefix, c, offset), 2**Ap)
            raw_quotients[c] = (current[c] - raw_targets[c]) / D
            check(raw_quotients[c] == F(initial_q[c], 2**Ap),
                  'Homogeneous dyadic contraction identity failed')
        check((targets[8] - 5 * targets[4] - 4 * offset * Dv) % D == 0,
              'Pair compatibility failed')
        if Ap >= 3:
            check(not all(raw_quotients[c].denominator == 1 for c in (4,8)),
                  'Odd-offset pair unexpectedly survived division by eight')
        rows.append(dict(prefix_A=Ap, remaining=list(remaining),
                         rho=rv, Delta_suffix=Dv,
                         residuals=current, targets=dict(targets), quotients=quotients,
                         norm=max(abs(v) for v in quotients.values()),
                         raw_targets={c: str(x) for c,x in raw_targets.items()},
                         raw_quotients={c: str(x) for c,x in raw_quotients.items()}))

    record()
    for a, L in blocks_of(vals):
        d = 2**a
        remaining = remaining[L:]
        prefix += [a]*L
        for c in (4,8):
            E = offset * (c-d) * 3**len(remaining) * ((d**L-3**L)//(d-3))
            targets[c] = normalize(pow(d**L, -1, D) * (targets[c]-E), D, centered)
        record()
    check(targets == {4:0,8:0}, 'Integral affine control did not reach zero target')
    check(rows[-1]['quotients'] == {4:0,8:0}, 'Empty suffix has nonzero quotient')
    return dict(vals=list(vals), A=A, K=len(vals), Delta=D, rho=rho,
                offset=offset, n=n, centered=centered, rows=rows)


def identity_checks():
    rng = random.Random(1024)
    tested = 0
    for _ in range(2000):
        vals = [rng.randint(1,5) for _ in range(rng.randint(2,25))]
        cut = rng.randint(0,len(vals))
        prefix, suffix = vals[:cut], vals[cut:]
        Ap, _, rp, Dp = word(prefix)
        _, _, rv, Dv = word(suffix)
        _, _, rho, D = word(vals)
        for c in (2,4,8,16):
            check(residual(vals,c) == 2**Ap * residual(suffix,c) + 3**len(suffix)*residual(prefix,c),
                  'Prefix cocycle identity failed')
            modulus = abs(D)
            t = -pow(2**Ap, -1, modulus) * 3**len(suffix) * residual(prefix,c) % modulus
            defect = (residual(suffix,c)-t) % modulus
            expected = pow(2**Ap, -1, modulus) * (c-3) * rho % modulus
            check(defect == expected, 'Congruence defect is not the original numerator')
            check(math.gcd(modulus, defect) == math.gcd(modulus, (c-3)*rho),
                  'Preserved denominator gcd failed')
        check(residual(suffix,8)-5*residual(suffix,4) == 4*Dv,
              'Two-pivot affine dependence failed')
        tested += 1
    return tested


def v2(n):
    check(n != 0, 'The valuation of zero was requested')
    n = abs(n)
    return (n & -n).bit_length() - 1


def adaptive_checks():
    """Check the valuation obstruction and the non-dyadic repair exactly."""
    tested = 0
    local_examples = []
    for n in range(3, 2048, 2):
        b = v2(3*n+1)
        Qb = (2**b-3)*n-1
        e = v2(Qb)
        check(e >= b+1, 'Matching pivot lost the odd-endpoint congruence')
        for a in range(1, max(21, b+2)):
            qa = (2**a-3)*n-1
            check(qa != 0, 'Nontrivial unit-offset point is a dyadic fixed point')
            expected = e if a == b else min(a,b)
            check(v2(qa) == expected, 'All-pivot valuation classification failed')
        y, L = n, 0
        while v2(3*y+1) == b:
            y = (3*y+1)//2**b
            L += 1
        next_b = v2(3*y+1)
        check(e == b*L+min(b,next_b), 'Exact first-block valuation failed')

        last_z = None
        for M in range(1,21):
            modulus = 2**M
            k = pow(n, -1, modulus)
            z = (k*n-1)//modulus
            check(0 < z < n, 'Inverse-pivot first decrease failed')
            check(z == (-pow(modulus,-1,n)) % n,
                  'Inverse-pivot quotient is not the modular orbit')
            if last_z is not None:
                expected = (last_z + (last_z % 2)*n)//2
                check(z == expected, 'Binary modular orbit transition failed')
            # Affine conjugation retains exactly this source at each branch.
            for a in (1,2,3,4):
                old_next = F(3*n+1, 2**a)
                new_direct = F(k*old_next-1, modulus)
                theta_a = F(k+3-2**a,modulus)
                check(new_direct == (3*z+theta_a)/2**a,
                      'Conjugated source formula failed')
            last_z = z
        tested += 1
        if n in (7,13):
            local_examples.append(dict(n=n, first_valuation=b,
                                       first_block_length=L, next_valuation=next_b,
                                       max_pivot_v2=e,
                                       inverse_quotients=[(M, pow(n,-1,2**M),
                                                          (pow(n,-1,2**M)*n-1)//2**M)
                                                         for M in range(1,9)]))
    return dict(unit_offset_starts=tested,
                dyadic_pivots='1 <= a < max(21,b+2)',
                inverse_exponents='1 <= M <= 20', examples=local_examples)


def retained_controls():
    """Reconstruct accepted witnesses, without replaying their discovery search."""
    assets = Path(__file__).resolve().parents[1] / 'assets/paired_controls.json'
    controls = json.loads(assets.read_text())
    rows = []
    for control in controls:
        p,q,r,s = (control[key] for key in ('p','q','r','s'))
        vals = [3]*p+[1]*q+[2]*r+[1]*s
        A, _, rho, D = word(vals)
        check(A == control['A'] and len(vals) == control['K'], 'Control cell changed')
        common = math.gcd(D,rho)
        offset = D//common
        check(D == control['Delta'] and common == control['gcd']
              and offset == control['offset'], 'Control denominator changed')
        yy = odd_cycle(vals, offset)
        check(min(yy) == control['minimum'] and min(yy) > 3*offset,
              'Actual control minimum failed')
        for period in range(1,len(vals)):
            if len(vals) % period == 0:
                check(vals != vals[:period]*(len(vals)//period), 'Nonprimitive control')
        for event in control['events']:
            cut = event['rotation']
            rotated = vals[cut:]+vals[:cut]
            actual = trace(rotated,offset,event['centered'])
            check(actual['n'] == event['start'], 'Starting point changed')
            by_prefix = {row['prefix_A']:row for row in actual['rows']}
            selected = []
            for expected in event['cuts']:
                row = by_prefix[expected['prefix_A']]
                check(row['remaining'], 'Witness cut must leave a nonempty suffix')
                check(row['quotients'] == {4:expected['Q'][0],8:expected['Q'][1]},
                      'Witness quotients failed')
                check(row['targets'] == {4:expected['target'][0],8:expected['target'][1]},
                      'Witness targets failed')
                selected.append(row)
            kind = event['kind']
            if kind == 'zero':
                check(selected[0]['norm'] == 0, 'No premature zero')
            elif kind == 'increase':
                check(selected[0]['norm'] < selected[1]['norm'], 'No increase')
            elif kind == 'positive_plateau':
                check(selected[0]['norm'] == selected[1]['norm'] > 0, 'No positive plateau')
            else:
                raise ValueError('Unknown witness obligation')
            rows.append(actual)
    rows.append(trace([1,1,3]*3,5,centered=True))
    return rows
