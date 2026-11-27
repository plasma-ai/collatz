"""Exact two-dimensional transference tests; no external lattice theorem.

Endpoint dual minima are certified by exhaustive rational ellipse bounds.
All primal witnesses are pulled to the original source, with full clearing.
The finite witness search makes no claim to optimize the primal l1 norm.
"""
from exact_checks import require
from fractions import Fraction as F
from math import gcd, isqrt, lcm, log2
from pathlib import Path
import json
import sys
from first_tests import coefficients, source, word
sys.set_int_max_str_digits(0)
OUT = Path(__file__).resolve().parents[1] / 'output'

def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))

def norm(x):
    return sum(map(abs, x))

def add(x, y, c=1):
    return [a + c * b for a, b in zip(x, y)]

def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)

def gauss(v, w):
    """Euclidean-reduce a rational plane lattice, retaining Z coordinates."""
    v, w = (list(map(F, v)), list(map(F, w)))
    cv, cw = ([1, 0], [0, 1])
    steps = 0
    while True:
        if dot(w, w) < dot(v, v):
            v, w, cv, cw = (w, v, cw, cv)
        r = nearest(dot(v, w) / dot(v, v))
        if r == 0:
            break
        w, cw = (add(w, v, -r), add(cw, cv, -r))
        steps += 1
        require(steps < 10000, 'steps < 10000')
    require(abs(cv[0] * cw[1] - cv[1] * cw[0]) == 1, 'abs(cv[0] * cw[1] - cv[1] * cw[0]) == 1')
    require(dot(v, v) <= dot(w, w), 'dot(v, v) <= dot(w, w)')
    require(2 * abs(dot(v, w)) <= dot(v, v), '2 * abs(dot(v, w)) <= dot(v, v)')
    return (v, w, cv, cw, steps)

def sqrtfloor(x):
    require(x >= 0, 'x >= 0')
    return isqrt(x.numerator // x.denominator)

def endpoint_minimum(rho, Q, alpha, beta):
    v, w, cv, cw, steps = gauss([Q, Q], [rho + alpha, rho + beta])
    B = max(map(abs, v))
    vv, vw, ww = (dot(v, v), dot(v, w), dot(w, w))
    perp = ww - vw * vw / vv
    require(perp > 0, 'perp > 0')
    radius2 = 2 * B * B
    jbound = sqrtfloor(radius2 / perp)
    ibound = sqrtfloor(radius2 / vv) + 1
    candidates = []
    for j in range(-jbound, jbound + 1):
        center = -F(j) * vw / vv
        base = center.numerator // center.denominator
        for i in range(base - ibound, base + ibound + 2):
            if not (i or j):
                continue
            xy = [i * a + j * b for a, b in zip(v, w)]
            if dot(xy, xy) > radius2:
                continue
            ij = [i * a + j * b for a, b in zip(cv, cw)]
            p, q = (Q * ij[0] + rho * ij[1], ij[1])
            val = max(abs(p + q * alpha), abs(p + q * beta))
            require(xy == [p + q * alpha, p + q * beta], 'xy == [p + q * alpha, p + q * beta]')
            if val <= B:
                candidates.append((val, p, q))
    J, p, q = min(candidates)
    require(J > 0 and (p - q * rho) % Q == 0, 'J > 0 and (p - q * rho) % Q == 0')
    return (J, (p, q), dict(gauss_steps=steps, jbound=jbound, ibound=ibound, radius_squared=str(radius2), reduced_columns=[list(map(str, v)), list(map(str, w))], coordinate_columns=[cv, cw], candidates=[[str(x) for x in row] for row in candidates]))

def guarded_pair(lift_a, lift_m, M, Q):
    v, w, cv, cw, steps = gauss(lift_a, lift_m)
    candidates = []
    for i in range(-12, 13):
        for j in range(-12, 13):
            if gcd(i, j) != 1:
                continue
            a, m = [i * x + j * y for x, y in zip(cv, cw)]
            if a % 6 != 3 or m % 3 == 0:
                continue
            require(gcd(a, m) == 1, 'gcd(a, m) == 1')
            u = [i * x + j * y for x, y in zip(v, w)]
            candidates.append((norm(u), a, m, u))
    candidates.sort(key=lambda x: (x[0], abs(x[1]), abs(x[2])))
    require(candidates, 'candidates')
    first = candidates[0]
    second = next((z for z in candidates if first[1] * z[2] - z[1] * first[2]))
    odd = [z for z in candidates if z[2] % 2]
    require(odd, 'odd')
    oddfirst = odd[0]
    oddsecond = next((z for z in odd if oddfirst[1] * z[2] - z[1] * oddfirst[2]))
    return ((first, second), (oddfirst, oddsecond), dict(gauss_steps=steps, coordinate_columns=[cv, cw], finite_box=12, candidate_count=len(candidates)))

def verify_pair(pair, beta, weighted, N, D, M, Q, H, w):
    result = []
    for cost, a, m, u in pair:
        b = m * Q - M * a
        require(sum(u) == a, 'sum(u) == a')
        require(sum((x * y for x, y in zip(u, beta))) == b, 'sum((x * y for x, y in zip(u, beta))) == b')
        require(all((sum((u[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D))), 'all((sum((u[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D)))')
        require(gcd(a, b) == 1 and a % 6 == 3 and b % 3, 'gcd(a, b) == 1 and a % 6 == 3 and b % 3')
        require(a * M + b == m * Q and m != 0 and (norm(u) == cost), 'a * M + b == m * Q and m != 0 and (norm(u) == cost)')
        poly = [u[D - k] / (2 ** k * 3 ** (D - k)) for k in range(D + 1)]
        clearing = lcm(*(x.denominator for x in poly))
        require(gcd(clearing * a, clearing * b) == clearing, 'gcd(clearing * a, clearing * b) == clearing')
        at_M = H + (abs(m) & -abs(m)).bit_length() - 1
        val = H
        while val < len(w):
            r = source(w[:val + 1])
            if (a * r + b) % (1 << val + 1):
                break
            val += 1
        require(val < len(w), 'val < len(w)')
        require((a * source(w[:val]) + b) % (1 << val) == 0, '(a * source(w[:val]) + b) % (1 << val) == 0')
        result.append(dict(a=str(a), b=str(b), multiple=str(m), cost=str(cost), exact_valuation_at_representative=at_M, exact_valuation_on_word=val, full_gcd=str(clearing), coefficients=list(map(str, poly))))
    determinant = pair[0][1] * pair[1][2] - pair[1][1] * pair[0][2]
    require(determinant, 'determinant')
    return (result, F(Q) / max((z[0] for z in pair)))

def endpoint_case(kind, N, custom_word=None):
    w = word(kind) if custom_word is None else custom_word
    D = N - 1
    f = coefficients(w, N + 1)
    weighted = [F(c * 2 ** k, 3 ** k) for k, c in enumerate(f)]
    beta, acc = ([], F(1))
    for x in weighted:
        acc += x
        beta.append(acc)
    H = [t for t, bit in enumerate(w) if bit][N] + 1
    Q, rho = (1 << H, source(w[:H]))
    M = int(kind[4:]) if kind.startswith('seed') else rho
    require(M % Q == rho, 'M % Q == rho')
    alpha, last = (beta[0], beta[D])
    delta = last - alpha
    require(delta > 0, 'delta > 0')
    J, pin, cert = endpoint_minimum(rho, Q, alpha, last)
    root = [F(0)] * (D + 1)
    root[0], root[D] = ((last + M) / delta, -(alpha + M) / delta)
    unit = [F(0)] * (D + 1)
    unit[0], unit[D] = (-F(Q) / delta, F(Q) / delta)
    pair, oddpair, search = guarded_pair(root, unit, M, Q)
    forms, gain = verify_pair(pair, beta[:D + 1], weighted, N, D, M, Q, H, w)
    oddforms, oddgain = verify_pair(oddpair, beta[:D + 1], weighted, N, D, M, Q, H, w)
    require(J / 28 <= gain <= J, 'J / 28 <= gain <= J')
    if pin[1]:
        require(pin[0] * pin[1] < 0 or kind.startswith('seed') or custom_word is not None, "pin[0] * pin[1] < 0 or kind.startswith('seed') or custom_word is not None")
    row = dict(kind=kind, N=N, D=D, H=H, M=str(M), alpha=str(alpha), beta=str(last), exact_dual_minimum=str(J), minimizing_pin=list(map(str, pin)), dual_minimum_certificate=cert, paired_gain=str(gain), odd_multiple_paired_gain=str(oddgain), paired_forms=forms, odd_multiple_forms=oddforms, construction=search, gain_decimal=float(gain), minimum_decimal=float(J))
    (OUT / f'endpoint_{kind}_{N}.json').write_text(json.dumps(row, indent=2) + '\n')
    print(kind, N, 'dual minimum', float(J), 'paired gain', float(gain), 'pin', pin, 'odd gain', float(oddgain), flush=True)
    return {k: row[k] for k in ('kind', 'N', 'H', 'exact_dual_minimum', 'minimizing_pin', 'paired_gain', 'odd_multiple_paired_gain')}

def contact_case(kind, N, D):
    data = json.loads((OUT / f'dual_{kind}_{N}_{D}.json').read_text())
    M, H = (int(data['M']), data['H'])
    Q = 1 << H
    Gamma, R = (F(data['Gamma']), F(data['root_lift_cost']))
    root = list(map(F, data['root_lift']))
    ext = [F(Q) * F(x) / Gamma for x in data['u']]
    astar = sum(ext)
    unit = [x - astar * y for x, y in zip(ext, root)]
    pair, oddpair, search = guarded_pair(root, unit, M, Q)
    w = word(kind)
    f = coefficients(w, N + 1)
    weighted = [F(c * 2 ** k, 3 ** k) for k, c in enumerate(f)]
    beta, acc = ([], F(1))
    for x in weighted:
        acc += x
        beta.append(acc)
    forms, gain = verify_pair(pair, beta[:D + 1], weighted, N, D, M, Q, H, w)
    oddforms, oddgain = verify_pair(oddpair, beta[:D + 1], weighted, N, D, M, Q, H, w)
    require(R * Gamma < Q, 'R * Gamma < Q')
    require(Gamma / 28 <= gain <= Gamma, 'Gamma / 28 <= gain <= Gamma')
    row = dict(kind=kind, N=N, D=D, H=H, exact_dual_minimum=str(Gamma), minimizing_pin=[str(M), '1'], relative_root_price=str(R * Gamma / Q), paired_gain=str(gain), odd_multiple_paired_gain=str(oddgain), paired_forms=forms, odd_multiple_forms=oddforms, construction=search)
    (OUT / f'contact_{kind}_{N}_{D}.json').write_text(json.dumps(row, indent=2) + '\n')
    print(kind, N, D, 'certified dual minimum', float(Gamma), 'paired gain', float(gain), 'odd gain', float(oddgain), flush=True)
    return {k: row[k] for k in ('kind', 'N', 'D', 'H', 'exact_dual_minimum', 'paired_gain', 'odd_multiple_paired_gain')}

def rational_root_exception():
    w = [1, 0] + [1] * 300
    rows = []
    for N in (12, 24, 48, 96):
        H = N + 2
        Q, rho = (1 << H, source(w[:H]))
        require((3 * rho + 5) % Q == 0, '(3 * rho + 5) % Q == 0')
        cs = coefficients(w, N)
        require(cs[:2] == [0, 1] and (not any(cs[2:])), 'cs[:2] == [0, 1] and (not any(cs[2:]))')
        alpha, beta = (F(1), F(5, 3))
        J, pin, cert = endpoint_minimum(rho, Q, alpha, beta)
        require(J == 2, 'J == 2')
        a, b = (3, 5)
        cost = (abs(b - alpha * a) + abs(beta * a - b)) / (beta - alpha)
        require(cost == 3 and gcd(a, b) == 1 and (a % 6 == 3) and b % 3, 'cost == 3 and gcd(a, b) == 1 and (a % 6 == 3) and b % 3')
        require(a * F(-5, 3) + b == 0, 'a * F(-5, 3) + b == 0')
        require(a * rho + b != 0 and (a * rho + b) % Q == 0, 'a * rho + b != 0 and (a * rho + b) % Q == 0')
        require(F(Q) / cost > J, 'F(Q) / cost > J')
        rows.append(dict(N=N, H=H, rho=str(rho), paired_dual_minimum=str(J), pin=list(map(str, pin)), single_form=[a, b], single_cost=str(cost), single_frontier_gain=str(F(Q) / cost), exact_rational_value='0', dual_minimum_certificate=cert))
    (OUT / 'rational_root_exception.json').write_text(json.dumps(rows, indent=2) + '\n')
    print('source-consistent rational root exception: four exact levels', flush=True)
