"""Positive-inverse rank inequalities, complete run-profile families, and controls."""
from checks import require
import itertools
import json
from math import gcd
from common import F, Y, HERE, rho, states, prefixes, polynomial, period
from complements import certificate

def rotate_to_boundary(e):
    i = next((i for i, a in enumerate(e) if a >= 2))
    return list(e[i:] + e[:i])

def source_runs(e):
    out = []
    i = 1
    while i < len(e):
        if e[i] != 1:
            i += 1
            continue
        p = i
        while i < len(e) and e[i] == 1:
            i += 1
        out.append((p, i - p))
    return out

def analyze(name, e, b, m=3):
    e = rotate_to_boundary(e)
    K, A = (len(e), sum(e))
    D = 2 ** A - m ** K
    S = prefixes(e)
    W = [2 ** s for s in S]
    xs = states(e, b, m)
    M = max(xs)
    rs = source_runs(e)
    require(b * D > 0 and all((x > 0 and x.denominator == 1 and int(x) % 2 for x in xs)), 'b * D > 0 and all((x > 0 and x.denominator == 1 and int(x) % 2 for x in xs))')
    E = abs(D) // gcd(abs(D), abs(b))
    kernels = []
    charges = []
    low = []
    for j, (p, r) in enumerate(rs):
        z = [W[i] if p <= i < p + r else 0 for i in range(K)]
        total = [F(0)] * K
        for ell in range(K):
            total = [v + m ** (K - 1 - ell) * w for v, w in zip(total, z)]
            z = z[1:] + [2 ** A * z[0]]
        q = [F(b * v, 2 * D * w) for v, w in zip(total, W)]
        require(all((a > 0 for a in q)), 'all((a > 0 for a in q))')
        kernels.append(q)
        charge = 2 ** (S[p] - 1) * m ** (K - p - r) * (m ** r - 2 ** r) // (m - 2)
        charges.append(charge)
        h = [-int(p <= i < p + r) for i in range(K)]
        v = [a + h[(i + 1) % K] - h[i] for i, a in enumerate(e)]
        require(min(v) >= 1 and sum(v) == A, 'min(v) >= 1 and sum(v) == A')
        require(rho(e, m) - rho(v, m) == charge, 'rho(e, m) - rho(v, m) == charge')
        peak = xs[(p + r) % K]
        require(all((xs[i] < xs[i + 1] for i in range(p, p + r - 1))), 'all((xs[i] < xs[i + 1] for i in range(p, p + r - 1)))')
        require(2 * xs[p + r - 1] == F(4 * peak - 2 * b, m), '2 * xs[p + r - 1] == F(4 * peak - 2 * b, m)')
        if 4 * peak < m * M + 2 * b:
            low.append(j)
    counts = dict(profiles=0, rational_strict_maximum=0, actual_integral=0, proper_integral=0, strict_nonfixed=0, low_nonempty_profiles=0, low_actual_integral=0, low_strict_nonfixed=0)
    admitted = []
    low_witnesses = []
    for bits in itertools.product((0, 1), repeat=len(rs)):
        selected = {i for bit, (p, r) in zip(bits, rs) if bit for i in range(p, p + r)}
        h = [-int(i in selected) for i in range(K)]
        v = [a + h[(i + 1) % K] - h[i] for i, a in enumerate(e)]
        q = [sum((kernels[j][i] for j, bit in enumerate(bits) if bit)) for i in range(K)]
        ys = [2 ** int(i in selected) * (x - a) for i, (x, a) in enumerate(zip(xs, q))]
        require(min(v) >= 1 and sum(v) == A and all((y > 0 for y in ys)), 'min(v) >= 1 and sum(v) == A and all((y > 0 for y in ys))')
        require(ys == states(v, b, m), 'ys == states(v, b, m)')
        require(all((m * ys[i] + b == 2 ** v[i] * ys[(i + 1) % K] for i in range(K))), 'all((m * ys[i] + b == 2 ** v[i] * ys[(i + 1) % K] for i in range(K)))')
        counts['profiles'] += 1
        integral = sum((c * bit for c, bit in zip(charges, bits))) % E == 0
        require(integral == all((y.denominator == 1 for y in ys)), 'integral == all((y.denominator == 1 for y in ys))')
        low_profile = bool(selected) and all((j in low for j, bit in enumerate(bits) if bit))
        counts['low_nonempty_profiles'] += low_profile
        cone = bool(selected) and all((q[i] > xs[i] - M / 2 for i in selected))
        if selected:
            require(cone == (max(ys) < M), 'cone == (max(ys) < M)')
        counts['rational_strict_maximum'] += cone
        if low_profile:
            require(cone, 'cone')
        if not integral:
            continue
        require(all((int(y) % 2 for y in ys)), 'all((int(y) % 2 for y in ys))')
        counts['actual_integral'] += 1
        counts['proper_integral'] += 0 < sum(bits) < len(bits)
        strict = period(v) > 1 and (period(v), max(ys)) < (period(e), M)
        counts['strict_nonfixed'] += strict
        counts['low_actual_integral'] += low_profile
        counts['low_strict_nonfixed'] += low_profile and strict
        rec = dict(bits=bits, target=v, period=period(v), maximum=str(max(ys)), strict_nonfixed=strict, strict_maximum=cone, low_profile=low_profile)
        admitted.append(rec)
        if low_profile:
            low_witnesses.append(rec)
    out = dict(name=name, m=m, b=b, source=e, K=K, A=A, D=D, E=E, runs=rs, source_maximum=str(M), source_peaks=[str(xs[(p + r) % K]) for p, r in rs], threshold=str(F(m * M + 2 * b, 4)), low_runs=low, charges=list(map(str, charges)), charge_residues=[c % E for c in charges], counts=counts, admitted=admitted, low_witnesses=low_witnesses)
    if name in ('K30', 'K34'):
        if name == 'K30':
            require(len(low_witnesses) == 1, 'len(low_witnesses) == 1')
        certs = certificate(e, [w['target'] for w in low_witnesses])
        require(certs is not None and all((c['safe'] for c in certs)), "certs is not None and all((c['safe'] for c in certs))")
        out['full_certificates'] = certs
        out['kernel_matrix'] = [[str(x) for x in row] for row in kernels]
    return out

def run():
    paired = sum(([1, 1] + [2] * t for t in (2, 3, 4, 5, 6)), [])
    mech = [(i + 1) * 27 // 17 - i * 27 // 17 for i in range(17)]
    mech_b = (2 ** 27 - 3 ** 17) // gcd(2 ** 27 - 3 ** 17, rho(mech))
    cases = [('K30', paired[3:] + paired[:3], 36800350989919, 3), ('K34', sum(([1, 1] + [2] * t for t in (2, 2, 2, 2, 2, 5, 5)), []), 267443361963083, 3), ('mechanical17', mech, mech_b, 3), ('complement_counterexample', [2, 1, 1, 2, 2, 1, 1, 2, 2, 2, 1, 1, 2, 2, 2], 2428309, 3), ('least14303', [1, 1, 2, 1, 2, 1, 2, 2, 1, 3, 1, 1, 2, 2, 1, 1, 3], 14303, 3), ('minus5', [1, 2], -1, 3), ('minus17', [1, 1, 1, 2, 1, 1, 4], -1, 3), ('five13', [1, 1, 5], 1, 5), ('five17', [1, 3, 3], 1, 5)]
    out = [analyze(*args) for args in cases]
    (HERE / 'rank_checks.json').write_text(json.dumps(out, indent=2) + '\n')
    for row in out:
        print(json.dumps({k: v for k, v in row.items() if k in ('name', 'K', 'A', 'b', 'E', 'runs', 'source_peaks', 'threshold', 'low_runs', 'counts', 'charge_residues')}))
    supply = []
    for K, A in ((17, 27), (29, 46), (41, 65), (306, 485)):
        e = rotate_to_boundary([(i + 1) * A // K - i * A // K for i in range(K)])
        D = 2 ** A - 3 ** K
        b = D // gcd(D, rho(e))
        xs = states(e, b)
        M = max(xs)
        ps = [xs[(p + r) % K] for p, r in source_runs(e)]
        lows = sum((4 * p < 3 * M + 2 * b for p in ps))
        require(all((x.denominator == 1 and x > 0 and int(x) % 2 for x in xs)), 'all((x.denominator == 1 and x > 0 and int(x) % 2 for x in xs))')
        require(lows == 0, 'lows == 0')
        if K == 306:
            require(min(xs) > 72000 * b, 'min(xs) > 72000 * b')
        supply.append(dict(K=K, A=A, b=str(b), D=str(D), period=period(e), minimum_over_b=str(min(xs) / b), maximum_over_b=str(M / b), runs=len(ps), low_runs=lows, peak_ratio=str(max(ps) / min(ps)), word=e))
    (HERE / 'low_supply_controls.json').write_text(json.dumps(supply, indent=2) + '\n')
if __name__ == '__main__':
    run()
