"""Integer-support, scalar-error, transfer, and coupled-grid controls.

Exact rational checks are distinguished from numerical first tests.
L4401 construction helpers are resolved from their repository paths.
"""

from collections import Counter
from fractions import Fraction as F
import math
from pathlib import Path
import runpy

import mpmath as mp

from .analytic_controls import CQ, scale_kernel

REPOSITORY = next(p for p in Path(__file__).resolve().parents
                  if (p / "pyproject.toml").is_file())
LIFT_CHECKER = REPOSITORY / "wiki/theory/g2_divergence/L4401_sparse_integer_resolvent_errors/evidence/main.py"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def shortcut(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a*x+c)//2


def valuation2(x):
    require(x != 0, "finite valuation required")
    x = abs(x)
    return (x & -x).bit_length()-1


def injective_image_prefix(n, a, c, limit=200):
    values, images, seen = [], set(), set()
    x = n
    while len(values) < limit and x not in seen:
        y = shortcut(x, a, c)
        if y in images:
            break
        values.append(x)
        seen.add(x)
        images.add(y)
        x = y
    return values


def polynomial_difference(coefficients, a):
    out = dict(coefficients)
    for exponent, coefficient in coefficients.items():
        out[a*exponent] = out.get(a*exponent, CQ()) - coefficient
    return out


def dilation_tests():
    rows = []
    for n, a, c in [(1, 3, 1), (3, 3, 1), (27, 3, 1),
                    (85, 3, 1), (341, 3, 1),
                    (5, 3, -1), (17, 3, -1), (1, 5, 1), (7, 5, 1)]:
        xs = injective_image_prefix(n, a, c)
        support = {(a-1)*x+c for x in xs}
        require(all(m > 0 for m in support), "positive gauged exponents")
        require(not any(a*m in support and a*a*m in support for m in support),
                "no three consecutive dilation vertices")
        for trial in range(5):
            coeff = {(a-1)*x+c: CQ(F((t+2*trial)%7-3), F((3*t+trial)%5-2))
                     for t, x in enumerate(xs)}
            diff = polynomial_difference(coeff, a)
            h = sum(z.norm2() for z in coeff.values())
            d = sum(z.norm2() for z in diff.values())
            require(d >= h, "exact unit-circle spectral gap")
            for r in [mp.mpf('.4'), mp.mpf('.8'), mp.mpf('.98'), mp.mpf('.999')]:
                h_r = sum(mp.mpf(z.norm2().numerator)/z.norm2().denominator*r**(2*m)
                          for m, z in coeff.items())
                d_r = sum(mp.mpf(z.norm2().numerator)/z.norm2().denominator*r**(2*m)
                          for m, z in diff.items())
                require(8*d_r >= 3*h_r, "radial 3/8 spectral gap")
            rows.append({'n': n, 'a': a, 'c': c, 'states': len(xs),
                         'edges': sum(a*m in support for m in support),
                         'unit_gap_ratio': float(d/h) if h else None})
    # A support containing a forbidden sibling is deliberately rejected.
    require(shortcut(1) == shortcut(4), 'sibling negative control')
    require({3, 9, 27} == {2*x+1 for x in [1, 4, 13]}, 'three-chain witness')
    return {'exact_checks': len(rows), 'radial_checks': 4*len(rows),
            'rows': rows, 'forbidden_three_chain': [1, 4, 13]}


def endpoint_test(length):
    xs = [16**j+offset for j in range(1, length+1) for offset in (0, 1)]
    support = set(xs)
    require(all(3*x+1 not in support for x in xs), 'dilation-disjoint polynomial')
    require(all(valuation2(x+1) <= 1 for x in xs), 'uniformly shallow support')
    exponents = [mp.mpf(x)+mp.mpf('.5') for x in xs]
    energies = {}
    for a in (2, 3):
        energy = sum(scale_kernel(x, y, a) for x in exponents for y in exponents)/length**2
        energies[str(a)] = float(energy)
    return {'L': length, 'f_at_1': 0, 'f_at_minus1': 2,
            'circle_H2_squared': 2/length, 'circle_dilation_squared': 4/length,
            'scale_energies': energies,
            'L_times_combined_scale_energy': length*sum(energies.values())}


def fixed_source_blend(horizon=1200):
    helpers = runpy.run_path(str(LIFT_CHECKER))
    fast_stage, prefix_residue = helpers['fast_stage'], helpers['prefix_residue']
    bits, anchors = [], []
    j = 0
    while len(bits) < 3*horizon+100:
        anchors.append(len(bits)+4*(8+j)+10)
        bits.extend(fast_stage(j))
        j += 1
    depths = [0]*len(bits)
    for t in range(len(bits)-2, -1, -1):
        depths[t] = 1+depths[t+1] if bits[t] else 0
    seed = prefix_residue(bits, 0, 10)
    require(seed == 767, 'same original monomial source')
    y, start, ns, seen, resets = F(seed), 0, [], set(), []
    while start < horizon:
        length = max(1, start//100)
        precision = length+max(4, length, 1+max(depths[start:start+length+1]))
        modulus = 1 << precision
        residue = prefix_residue(bits, start, precision)
        quotient = (y-residue)/modulus
        lift = residue+modulus*(-((-quotient.numerator)//quotient.denominator))
        old_image = shortcut(ns[-1]) if ns else None
        while True:
            path = [lift]
            for _ in range(length-1):
                path.append(shortcut(path[-1]))
            if lift != old_image and not seen.intersection(path) and len(set(path)) == length:
                break
            lift += modulus
        if ns:
            resets.append(start)
        ns.extend(path)
        seen.update(path)
        for h in range(length):
            y = (3*y+1)/2 if bits[start+h] else y/2
        start += length
    require(all(valuation2(n+1) == depths[t] for t, n in enumerate(ns)),
            'literal depths of lifted prefix')
    bs = [seed]
    while len(bs) <= len(ns):
        bs.append(shortcut(bs[-1]))
    entry = next(t for t, b in enumerate(bs) if b in (1, 2))
    require(all(b in (1, 2) for b in bs[entry:]), 'bounded actual baseline')
    weights = [F(1, t+2) for t in range(len(ns))]
    rows = []
    for t, (n, b) in enumerate(zip(ns, bs)):
        row = Counter()
        row[n] += weights[t]
        row[b] += 1-weights[t]
        rows.append(row)
    lhs, rhs = Counter(), Counter()
    for t, row in enumerate(rows):
        for x, coefficient in row.items():
            lhs[t, x] += coefficient
            lhs[t+1, shortcut(x)] -= coefficient
    rhs[0, seed] = 1
    for t in range(1, len(ns)):
        yp = shortcut(ns[t-1])
        weight, change = weights[t], weights[t]-weights[t-1]
        rhs[t, ns[t]] += weight
        rhs[t, yp] -= weight
        rhs[t, yp] += change
        rhs[t, bs[t]] -= change
    for x, coefficient in rows[-1].items():
        rhs[len(ns), shortcut(x)] -= coefficient
    clean = lambda c: {key: value for key, value in c.items() if value}
    require(clean(lhs) == clean(rhs), 'blended source/error identity including terminal')
    checked = 0
    for anchor in anchors:
        if entry <= anchor < len(ns):
            for t in range(anchor, len(ns)):
                threshold = 2+2*(t-anchor)//3
                for x, coefficient in rows[t].items():
                    if coefficient:
                        require(valuation2(x+1) <= threshold,
                                'full polynomial projector restriction on finite future')
            checked += 1
    return {'seed': seed, 'states': len(ns), 'resets': len(resets),
            'baseline_cycle_entry': entry, 'baseline_cycle': bs[entry:entry+2],
            'finite_projector_anchors': checked,
            'identity': 'exact Fraction coefficients; terminal retained'}


def radial_atom(log_height, beta):
    # Integrate in v=-log z. The omitted tails are negligible at this
    # precision; these numbers only test the analytic asymptotic proof.
    L = mp.mpf(log_height)
    def integrand(v):
        difference = mp.exp(-mp.exp(L-v))-mp.exp(-mp.exp(-v))
        return (1+abs(v))**beta*difference**2
    value = mp.quad(integrand, [-12, 0, 1, L/2, L, L+1, L+10, L+50])
    ratio = value/L**(beta+1)
    require(mp.mpf('.03') < ratio < 3, 'radial logarithmic growth first test')
    return {'log_height': log_height, 'weight_power': beta,
            'integral': float(value), 'normalized': float(ratio)}


def renormalized_atom_integral(x, y):
    X, Y = mp.mpf(x), mp.mpf(y)
    if X == Y:
        return mp.mpf(0)
    upper = max(mp.log(X), mp.log(Y))
    def integrand(v):
        z = mp.exp(-v)
        return (1+abs(v))**2*(mp.exp(-X*z)-mp.exp(-Y*z))**2
    middle = max(mp.mpf(1), upper/2)
    edges = sorted(set([-12, 0, 1, middle, upper, upper+1, upper+10, upper+50]))
    return mp.quad(integrand, edges)


def transfer_space_tests():
    # Positive-ray norm: adjacent input frequencies are close radially;
    # their opposite branches make the output frequencies macroscopically apart.
    adjacent = []
    for m in (16, 256, 4096, 65536):
        input_radial = renormalized_atom_integral(2*m, 2*m+1)
        output_radial = renormalized_atom_integral(m, 3*m+2)
        require(output_radial > input_radial, 'unbounded single-ray transfer first test')
        # At the parity angle, the corrected input has two equal phases:
        # p(-e^-z)-p(-1)e^-z = e^-2mz+e^-(2m+1)z-2e^-z.
        # Its squared integral is recovered from the real polarization identity.
        parity_input = (2*renormalized_atom_integral(2*m, 1)
                        +2*renormalized_atom_integral(2*m+1, 1)-input_radial)
        require(parity_input > output_radial, 'all-grid repair pays adjacent-mode test')
        adjacent.append({'m': m, 'input_positive_ray': float(input_radial),
                         'output_positive_ray': float(output_radial),
                         'input_corrected_parity_ray': float(parity_input),
                         'output_over_log_m_squared': float(output_radial/mp.log(m)**2)})

    def p_value(coefficients, u):
        return sum(mp.mpf(coefficient)*u**exponent for exponent, coefficient in coefficients.items())
    coefficients = {1: 2, 2: -3, 5: 4, 8: -2, 17: -1}
    require(sum(coefficients.values()) == 0, 'mass-zero transfer test polynomial')
    checks, maximum = 0, mp.mpf(0)
    for a in (3, 5):
        transformed = Counter()
        for m, coefficient in coefficients.items():
            transformed[shortcut(m, a, 1)] += coefficient
        for q in range(5):
            for j in range(1 << q):
                eta = mp.exp(2j*mp.pi*j/(1 << (q+1)))
                zeta = eta**2
                for z in (mp.mpf('.02'), mp.mpf('.4'), mp.mpf('2')):
                    def H(omega, v):
                        return p_value(coefficients, omega*mp.exp(-v))-p_value(coefficients, omega)*mp.exp(-v)
                    even_boundary = (p_value(coefficients, eta)+p_value(coefficients, -eta))/2
                    odd_boundary = eta*(p_value(coefficients, eta**a)-p_value(coefficients, -eta**a))/2
                    rhs = ((H(eta, z/2)+H(-eta, z/2))/2
                           +eta*mp.exp(-z/2)*(H(eta**a, a*z/2)-H(-eta**a, a*z/2))/2
                           +even_boundary*(mp.exp(-z/2)-mp.exp(-z))
                           +odd_boundary*(mp.exp(-(a+1)*z/2)-mp.exp(-z)))
                    lhs = (p_value(transformed, zeta*mp.exp(-z))
                           -p_value(transformed, zeta)*mp.exp(-z))
                    maximum = max(maximum, abs(lhs-rhs))
                    require(abs(lhs-rhs) < mp.mpf('1e-32'), 'all-grid normalized transfer identity')
                    checks += 1
    # These complete basin sources are shallow pd from their start. The
    # bare Hilbert norm commutator is negative on their first monomial.
    commutators = []
    for j in (2, 3, 4, 5):
        n = (4**j-1)//3
        image = shortcut(n)
        value = renormalized_atom_integral(n, 1)-renormalized_atom_integral(image, 1)
        require(valuation2(n+1) == 1 and image == 2**(2*j-1), 'complete shallow basin control')
        require(value < 0, 'bare norm commutator failure on actual shallow source')
        commutators.append({'j': j, 'n': n, 'next': image, 'commutator_divided_by_weight_sum': float(value)})
    return {'single_ray_failure_and_all_grid_repair': adjacent,
            'normalized_transfer_identity_checks': checks,
            'maximum_residual': float(maximum),
            'bare_commutator_failures': commutators}


def coupled_grid_tests():
    def residue_energy(coefficients, q):
        grouped = Counter()
        for m, coefficient in coefficients.items():
            grouped[m % (1 << q)] += coefficient
        return sum(value*value for value in grouped.values())
    checks = 0
    for X, Y in [(1, 2), (7, 15), (16, 20), (256, 272), (4096, 4104)]:
        v = valuation2(X-Y)
        for q in range(7):
            require(residue_energy({X: F(1), Y: F(-1)}, q)
                    == (0 if q <= v else 2), 'exact dyadic difference energy')
            for r in (F(1, 2), F(3, 4)):
                ax, ay = r**X-r, r**Y-r
                observed = residue_energy({X: ax, Y: -ay}, q)
                expected = (ax-ay)**2 if q <= v else ax*ax+ay*ay
                require(observed == expected, 'exact corrected-ray phase coupling')
                checks += 1
    coefficients = {1: F(2), 2: F(-3), 3: F(4), 7: F(-2),
                    8: F(1), 15: F(-2), 17: F(5)}
    projector_checks = 0
    for r in (F(1, 2), F(3, 4)):
        def truncated_norm(p):
            h = {m: c*(r**m-r) for m, c in p.items()}
            return sum(F(1, (q+1)*(q+2))
                       *(residue_energy(p, q)+residue_energy(h, q)) for q in range(7))
        total = truncated_norm(coefficients)
        for q in range(1, 5):
            selected = {m: c for m, c in coefficients.items() if (m+1) % (1 << q) == 0}
            require(truncated_norm(selected) <= (q+1)**2*total,
                    'exact finite-level projector bound')
            projector_checks += 1
    # Dropping the level on which the projection is defined would fail.
    require(residue_energy({1: F(1), 3: F(-1)}, 1) == 0
            and residue_energy({3: F(-1)}, 1) == 1,
            'low-grid-only projector negative control')
    distances = []
    for v in (2, 4, 8, 16):
        Y = 2**(2*v)
        X = Y+2**v
        require(valuation2(X-Y) == v, 'fixed literal valuation for distance test')
        direct = renormalized_atom_integral(X, Y)
        value = ((1-mp.mpf(1)/(v+2))*direct
                 +(2+renormalized_atom_integral(X, 1)+renormalized_atom_integral(Y, 1))/(v+2))
        ratio = value/(1+mp.log(X))**2
        require(ratio > mp.mpf('.1'), 'proper integer separation first test')
        distances.append({'v': v, 'X': X, 'Y': Y, 'distance_squared': float(value),
                          'distance_over_log_squared': float(ratio)})
    return {'exact_phase_checks': checks, 'exact_projector_checks': projector_checks,
            'proper_distance_examples': distances}


def damping_costs(maximum=1000000):
    shift = math.exp(math.e)
    def weight(t):
        return 1/math.log(math.log(t+shift))
    previous = weight(0)
    cost0 = cost2 = 0.0
    out = []
    for t in range(1, maximum+1):
        current = weight(t)
        delta = current-previous
        cost0 += t*delta*delta
        cost2 += t**3*delta*delta
        previous = current
        if t in (1000, 10000, 100000, 1000000):
            out.append({'N': t, 'lambda_N': current,
                        'unweighted_radial_surrogate': cost0,
                        'log_squared_radial_surrogate': cost2})
    require(out[-1]['log_squared_radial_surrogate'] > 100*out[0]['log_squared_radial_surrogate'],
            'failed damping closure exercised')
    return out


def filter_clusters(stages=256):
    helpers = runpy.run_path(str(LIFT_CHECKER))
    bits = []
    for j in range(stages):
        bits.extend(helpers['fast_stage'](j))
    signs = [1-2*bit for bit in bits]
    nonzero = [(t, signs[t]-signs[t-3]) for t in range(3, len(signs))
               if signs[t] != signs[t-3]]
    clusters = []
    for t, coefficient in nonzero:
        if not clusters or t-clusters[-1][-1][0] > 6:
            clusters.append([])
        clusters[-1].append((t, coefficient))
    widths = [c[-1][0]-c[0][0] for c in clusters]
    patterns = {tuple((t-c[0][0], coefficient) for t, coefficient in c) for c in clusters}
    require(max(widths) <= 3, 'uniformly short period-filter clusters')
    # The particular three-coefficient half-step cluster occurs at each
    # deep stage start; distances to the other clusters grow with j.
    expected = {}
    for j in range(stages):
        start, depth = 4*j*j+73*j, 8+j
        patterns_at_offsets = [
            (depth, ((0, 2), (3, -2))),
            (2*depth+2, ((0, 2), (3, -2))),
            (3*depth+5, ((0, 2), (3, -2))),
            (4*depth+9, ((0, 2),)),
            (7*depth+13, ((0, 2), (1, 2))),
        ]
        if j:
            patterns_at_offsets.append((0, ((0, -2), (1, -2), (2, -2))))
        for offset, pattern in patterns_at_offsets:
            expected[start+offset] = pattern
    observed = {c[0][0]: tuple((t-c[0][0], value) for t, value in c)
                for c in clusters}
    require(observed == expected, 'all symbolic stage offsets and filter clusters')
    starts = [4*j*j+73*j for j in range(1, stages)]
    by_start = {c[0][0]: c for c in clusters}
    for t in starts:
        require(tuple((x-t, c) for x, c in by_start[t]) == ((0, -2), (1, -2), (2, -2)),
                'half-step filter cluster')
    return {'stages': stages, 'time_length': len(signs), 'clusters': len(clusters),
            'maximum_cluster_width': max(widths), 'pattern_count': len(patterns),
            'half_step_clusters': len(starts)}


def run_checks():
    mp.mp.dps = 40
    results = {'dilation': dilation_tests(),
               'endpoint_polynomials': [endpoint_test(L) for L in (4, 8, 16, 32, 64)],
               'fixed_source_blend': fixed_source_blend(),
               'radial_atoms': [radial_atom(L, beta) for L in (4, 8, 16, 32, 64)
                                for beta in (0, 2)],
               'transfer_space': transfer_space_tests(),
               'coupled_grid': coupled_grid_tests(),
               'damping_costs': damping_costs(),
               'filter_clusters': filter_clusters(),
               'scope': 'Finite first tests, not independent verification or a proof of L528.'}
    return results
