"""Exact primitive-ray reconstruction and complete path inequalities."""
from itertools import product
from math import gcd
from pathlib import Path
import json
from . import source_contexts as core
from .checks import require
A, B = (3 ** 266, 2 ** 422)
C = core.C

def convergents(num, den):
    p0, p1, q0, q1 = (0, 1, 1, 0)
    while den:
        a, rem = divmod(num, den)
        p = a * p1 + p0
        q = a * q1 + q0
        yield (p, q)
        p0, p1, q0, q1 = (p1, p, q1, q)
        num, den = (den, rem)

def primitive_ray(R, L, M, cap):
    """Every odd offset <=cap in 0<dR-Lh<M, provided L>2*cap*M."""
    require(L > 2 * cap * M, 'L > 2 * cap * M')
    found = []
    for h, d in convergents(R, L):
        if d > cap:
            break
        z = d * R - L * h
        if d % 2 and 0 < z < M:
            gmax = min(cap // d, (M - 1) // z)
            require(gmax >= 1, 'gmax >= 1')
            found.append((d, z, h, gmax))
    require(len(found) <= 1, 'len(found) <= 1')
    return found[0] if found else None

def floor_sum(n, m, a, b):
    answer = 0
    while True:
        qa, a = divmod(a, m)
        qb, b = divmod(b, m)
        answer += qa * n * (n - 1) // 2 + qb * n
        y = a * n + b
        if y < m:
            return answer
        n, b = divmod(y, m)
        a, m = (m, a)

def hits(cap, R, L, M):
    n = (cap + 1) // 2
    return n - floor_sum(n, L, 2 * R, R + L - M) + floor_sum(n, L, 2 * R, R)

def complete_multipliers(w, j, t, cap, ray):
    if ray is None:
        return (0, 0, None)
    d, z, h, gmax = ray
    start = z
    if gcd(d, 6) == 1:
        require(gcd(d, z) == 1, 'gcd(d, z) == 1')
    core.C = d
    R, L = core.rho(w, j)
    require(R == z, 'R == z')
    carries = []
    for ell in range(t + 1):
        rho, M = core.rho(w[ell:ell + 2 * j + 1], j)
        carry, rem = divmod(z - rho, M)
        require(rem == 0 and carry >= 0, 'rem == 0 and carry >= 0')
        carries.append(carry)
        gmax = min(gmax, (M - 1) // z)
        x = w[j + ell]
        require((z & -z).bit_length() - 1 == 422 + x, '(z & -z).bit_length() - 1 == 422 + x')
        z = A * 3 ** x * (z // (B * 2 ** x)) + d
        if gcd(d, 6) == 1:
            require(gcd(z, d) == 1, 'gcd(z, d) == 1')
    for ell in range(t + 1, t + j + 1):
        x = w[j + ell]
        require((z & -z).bit_length() - 1 == 422 + x, '(z & -z).bit_length() - 1 == 422 + x')
        z = A * 3 ** x * (z // (B * 2 ** x)) + d
    return ((gmax + 1) // 2, (min(gmax, (cap - 1) // d) + 1) // 2, {'word': ''.join(map(str, w)), 'd': str(d), 'z': str(start), 'h': str(h), 'gmax': gmax, 'carries': carries})

def closure(w):
    p, q, s = (1, 1, 0)
    for x in w:
        aa, bb = (A * 3 ** x, B * 2 ** x)
        p, q, s = (aa * p, bb * q, aa * s + bb * q)
    D = q - p
    require(D > 0, 'D > 0')
    g = gcd(D, s)
    return (D // g, s // g)

def cyclic_context(w, i, j, t):
    return tuple((w[k % len(w)] for k in range(i - j, i + j + t + 1)))

def future_chain(w, z0, d, j, count):
    """One fixed source and offset under successively appended futures."""
    core.C = 1
    last_R = last_L = last_h = None
    rows = []
    for t in range(count + 1):
        context = cyclic_context(w, 0, j, t)
        R, L = core.rho(context, j)
        h, rem = divmod(d * R - z0, L)
        require(rem == 0 and 0 <= h < d, 'rem == 0 and 0 <= h < d')
        require(gcd(h, d) == gcd(z0, d), 'gcd(h, d) == gcd(z0, d)')
        if t:
            digit, rem = divmod(R - last_R, last_L)
            power, rem2 = divmod(L, last_L)
            require(rem == rem2 == 0, 'rem == rem2 == 0')
            require(power == 2 ** (422 + context[-1]), 'power == 2 ** (422 + context[-1])')
            require(0 <= digit < power, '0 <= digit < power')
            require(power * h == last_h + d * digit, 'power * h == last_h + d * digit')
            require(h == pow(power, -1, d) * last_h % d if d > 1 else h == 0, 'h == pow(power, -1, d) * last_h % d if d > 1 else h == 0')
        if L > 2 * d * core.rho(context[:2 * j + 1], j)[1]:
            candidates = list(convergents(R, L))
            g = gcd(h, d)
            require((h // g, d // g) in candidates, '(h // g, d // g) in candidates')
            index = candidates.index((h // g, d // g))
        else:
            index = None
        rows.append({'t': t, 'h': str(h), 'denominator': str(d // gcd(h, d)), 'convergent_index': index})
        last_R, last_L, last_h = (R, L, h)
    return rows

def check_all():
    small = 0
    for L in range(2, 85):
        for M in range(1, 10):
            for cap in range(1, 12):
                if L <= 2 * cap * M:
                    continue
                for R in range(1, L):
                    ray = primitive_ray(R, L, M, cap)
                    want = [(d, d * R % L) for d in range(1, cap + 1, 2) if 0 < d * R % L < M]
                    got = [] if ray is None else [(g * ray[0], g * ray[1]) for g in range(1, ray[3] + 1, 2)]
                    require(got == want, 'got == want')
                    small += 1
    rows = []
    old = json.loads((Path(__file__).parents[1] / 'assets/source_path_witnesses.json').read_text())['complete_path_counts']
    for oldrow in old:
        j, t = (oldrow['radius'], oldrow['edges'])
        pairs = zero = below = ray_count = 0
        examples = []
        for w in product((0, 1), repeat=2 * j + t + 1):
            core.C = 1
            R, L = core.rho(w, j)
            _, M = core.rho(w[:2 * j + 1], j)
            require(primitive_ray(R, L, M, C) is None, 'primitive_ray(R, L, M, C) is None')
            ray = primitive_ray(R, L, M, B - A)
            nr = 0 if ray is None else (ray[3] + 1) // 2
            require(nr == hits(B - A, R, L, M), 'nr == hits(B - A, R, L, M)')
            pairs += nr
            ray_count += ray is not None
            nz, nb, example = complete_multipliers(w, j, t, B - A, ray)
            zero += nz
            below += nb
            if example is not None and len(examples) < 8:
                examples.append(example)
        require(pairs == oldrow['initial_zero_source_pairs_up_to_b_minus_a'], "pairs == oldrow['initial_zero_source_pairs_up_to_b_minus_a']")
        require(zero == oldrow['all_intermediate_zero_pairs'], "zero == oldrow['all_intermediate_zero_pairs']")
        require(below == oldrow['all_zero_with_d_strictly_below_b_minus_a'], "below == oldrow['all_zero_with_d_strictly_below_b_minus_a']")
        row = {'radius': j, 'edges': t, 'primitive_rays': ray_count, 'pairs': pairs, 'zero_pairs': zero, 'strict_below_pairs': below, 'examples': examples}
        rows.append(row)
    chains = []
    for w in [(0,), (0, 1), (0, 0, 1, 0, 1), (0, 0, 1, 0, 1, 1)]:
        d, z = closure(w)
        j = len(w) - 1
        core.C = d
        phases = []
        xz = z
        for i, x in enumerate(w):
            rho, M = core.rho(cyclic_context(w, i, j, 0), j)
            require(rho == xz and 5 * xz < M, 'rho == xz and 5 * xz < M')
            phases.append(str(xz))
            require((xz & -xz).bit_length() - 1 == 422 + x, '(xz & -xz).bit_length() - 1 == 422 + x')
            xz = A * 3 ** x * (xz // (B * 2 ** x)) + d
        require(xz == z, 'xz == z')
        chain = future_chain(w, z, d, j, 2 * len(w) + 4)
        phase_checks = []
        t = d.bit_length() // 422 + 1
        core.C = 1
        for i, phase in enumerate(phases):
            R, L = core.rho(cyclic_context(w, i, j, t), j)
            Rn, Ln = core.rho(cyclic_context(w, i + 1, j, t), j)
            hi, rem = divmod(d * R - int(phase), L)
            hn, remn = divmod(d * Rn - int(phases[(i + 1) % len(w)]), Ln)
            aa, bb = (A * 3 ** w[(i - j) % len(w)], B * 2 ** w[(i + j + t + 1) % len(w)])
            TR = A * 3 ** w[i] * (R // (B * 2 ** w[i])) + 1
            ci, remc = divmod(bb * (TR - Rn), Ln)
            require(rem == remn == remc == 0, 'rem == remn == remc == 0')
            require(bb * hn == aa * hi - d * ci, 'bb * hn == aa * hi - d * ci')
            require(gcd(hi, d) == gcd(hn, d) == 1, 'gcd(hi, d) == gcd(hn, d) == 1')
            require(hn == aa * pow(bb, -1, d) * hi % d, 'hn == aa * pow(bb, -1, d) * hi % d')
            phase_checks.append({'phase': i, 'h': str(hi), 'next_h': str(hn), 'offset_one_intercept': str(ci)})
        chains.append({'word': ''.join(map(str, w)), 'offset': str(d), 'offset_exceeds_C': d > C, 'phases': phases, 'chain': chain, 'adjacent_full_context_checks': phase_checks})
    result = {'small_direct_checks': small, 'full_context_rows': rows, 'fixed_source_continuations': chains}
    require(small == 188213, 'complete reconstruction grid')
    require(sum((len(row['adjacent_full_context_checks']) for row in chains)) == 14, 'adjacent primitive controls')
    return result
