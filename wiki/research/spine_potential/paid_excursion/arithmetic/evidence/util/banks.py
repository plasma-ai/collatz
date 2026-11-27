"""Exact first tests for the MHI normal form and infinite valuation banks.

Author exploration only. It checks the displayed identities and counterexamples,
not MHI, the universal rank price, or L529. All comparisons use integers or
Fractions. Runtime: seconds, standard library only.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

def vp(x, p):
    x = F(x)
    if not x:
        raise ValueError('valuation at zero')
    n, d, value = (abs(x.numerator), x.denominator, 0)
    while n % p == 0:
        n //= p
        value += 1
    while d % p == 0:
        d //= p
        value -= 1
    return value

def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def branch(t):
    if t % 2 == 0:
        return ('1', 3 * t // 2)
    if t % 8 == 7:
        return ('110', (9 * t + 1) // 8)
    return None

def literal(n, word):
    for b in word:
        if n % 2 != int(b):
            raise AssertionError((n, word))
        n = T(n)
    return n

def geometric_bank(t, ratio=F(1, 2)):
    """Exact infinite sum over centers -(2/3)^j and weights ratio^j."""
    a = vp(t, 2)
    u = t >> a
    return sum((ratio ** j * j for j in range(a)), F(0)) + ratio ** a * (a + vp(3 ** a * u + 1, 2)) + a * ratio ** (a + 1) / (1 - ratio)

def renormalized(t):
    a = vp(t, 2)
    u = t >> a
    return vp(3 ** a * u + 1, 2) - a * (a + 1) // 2

def normal_form():
    accepted = 0
    for t in range(1, 1 << 15):
        n = 4 * t - 1
        candidates = []
        for word in ('1', '110'):
            try:
                end = literal(n, word)
            except AssertionError:
                continue
            if end % 4 == 3:
                candidates.append((word, (end + 1) // 4))
        expected = branch(t)
        if not candidates == ([] if expected is None else [expected]):
            raise AssertionError('Failed exact check: candidates == ([] if expected is None else [expected])')
        if expected:
            accepted += 1
            word, out = expected
            if not out > t:
                raise AssertionError('Failed exact check: out > t')
            if word == '1':
                if not (out % 3 == 0 and 2 * out // 3 == t):
                    raise AssertionError('Failed exact check: out % 3 == 0 and 2 * out // 3 == t')
            elif not (out % 9 == 8 and (8 * out - 1) // 9 == t):
                raise AssertionError('Failed exact check: out % 9 == 8 and (8 * out - 1) // 9 == t')
    if not (branch(0) == ('1', 0) and branch(-1) == ('110', -1)):
        raise AssertionError("Failed exact check: branch(0) == ('1', 0) and branch(-1) == ('110', -1)")
    return {'sources': (1 << 15) - 1, 'accepted_edges': accepted, 'negative_controls_t': [0, -1]}

def infinite_banks():
    for t in range(1, 2049):
        a = vp(t, 2)
        cut = a + 5
        direct = sum((F(1, 2) ** j * vp(F(t) + F(2, 3) ** j, 2) for j in range(cut)), F(0))
        direct += a * F(1, 2) ** cut / (1 - F(1, 2))
        if not direct == geometric_bank(t):
            raise AssertionError('Failed exact check: direct == geometric_bank(t)')
        ren = sum((vp(F(t) + F(2, 3) ** j, 2) - a for j in range(cut)))
        if not ren == renormalized(t):
            raise AssertionError('Failed exact check: ren == renormalized(t)')
        if not t % 2:
            if not renormalized(3 * t // 2) - renormalized(t) == a:
                raise AssertionError('Failed exact check: renormalized(3 * t // 2) - renormalized(t) == a')
    rows = []
    for s in (2, 3, 4, 8, 16, 32, 64, 128):
        t = 2 * (4 ** s - 1) // 3
        z = 4 ** s - 1
        if not branch(t) == ('1', z):
            raise AssertionError("Failed exact check: branch(t) == ('1', z)")
        n, end = (4 * t - 1, 4 * z - 1)
        if not literal(n, '1') == end:
            raise AssertionError("Failed exact check: literal(n, '1') == end")
        for r in (F(1, 4), F(1, 2), F(3, 4)):
            expected = r * (2 * s + 1) + r * r / (1 - r) - 2 * s
            if not geometric_bank(t, r) - geometric_bank(z, r) == expected:
                raise AssertionError('Failed exact check: geometric_bank(t, r) - geometric_bank(z, r) == expected')
        if not (geometric_bank(t) == s + 1 and geometric_bank(z) == 2 * s):
            raise AssertionError('Failed exact check: geometric_bank(t) == s + 1 and geometric_bank(z) == 2 * s')
        if not geometric_bank(t) - geometric_bank(z) == 1 - s:
            raise AssertionError('Failed exact check: geometric_bank(t) - geometric_bank(z) == 1 - s')
        if not 5 * (end + 1) < 8 * (n + 1):
            raise AssertionError('Failed exact check: 5 * (end + 1) < 8 * (n + 1)')
        cur = z
        for _ in range(2 * s // 3):
            b, cur = branch(cur)
            if not b == '110':
                raise AssertionError("Failed exact check: b == '110'")
        rows.append({'s': s, 't': str(t), 't_next': str(z), 'source': str(n), 'endpoint': str(end), 'infinite_bank_increment': 1 - s, 'additional_B_steps': 2 * s // 3})
    quadratic = []
    for a in (2, 4, 8, 16, 32, 64, 128):
        t = 2 ** a
        if not renormalized(t) == 1 - a * (a + 1) // 2:
            raise AssertionError('Failed exact check: renormalized(t) == 1 - a * (a + 1) // 2')
        quadratic.append({'a': a, 't': str(t), 'R': renormalized(t)})
    if not branch(10) == ('1', 15):
        raise AssertionError("Failed exact check: branch(10) == ('1', 15)")
    if not renormalized(15) - renormalized(10) == 1:
        raise AssertionError('Failed exact check: renormalized(15) - renormalized(10) == 1')
    if not branch(63) == ('110', 71):
        raise AssertionError("Failed exact check: branch(63) == ('110', 71)")
    if not renormalized(71) - renormalized(63) == -3:
        raise AssertionError('Failed exact check: renormalized(71) - renormalized(63) == -3')
    if not F(71, 63) < F(3, 2):
        raise AssertionError('Failed exact check: F(71, 63) < F(3, 2)')
    return {'independent_infinite_sum_tests': 2048, 'geometric_failures': rows, 'renormalized_source_cost': quadratic, 'incompatible_edges_t': [[10, 15], [63, 71]]}

def height_and_atom_limits():
    centers = [F(-r, s) for r in range(17) for s in range(1, 18)]
    checks = 0
    for p in (2, 3):
        for a in set(centers):
            if a.denominator % p == 0:
                continue
            h = abs(a.numerator) + a.denominator
            for n in range(1, 100):
                v = vp(F(n) - a, p)
                if not (v >= 0 and p ** v <= h * (n + 1)):
                    raise AssertionError('Failed exact check: v >= 0 and p ** v <= h * (n + 1)')
                checks += 1
    atom_rows = []
    a = F(-2, 5)
    for k in (16, 32, 64, 128):
        ell = int(k ** 0.5)
        modulus = 3 ** k
        ar = a.numerator * pow(a.denominator, -1, modulus) % modulus
        delta = (1 - ar) * pow(modulus, -1, 2 ** ell) % 2 ** ell
        n = ar + modulus * delta
        if n == 0:
            n = modulus * 2 ** ell
        if not (n > 0 and n % 2 ** ell == 1):
            raise AssertionError('Failed exact check: n > 0 and n % 2 ** ell == 1')
        z = literal(n, '1')
        if not vp(F(n) - a, 3) >= k:
            raise AssertionError('Failed exact check: vp(F(n) - a, 3) >= k')
        if not vp(F(z) - (3 * a + 1) / 2, 3) == vp(F(n) - a, 3) + 1:
            raise AssertionError('Failed exact check: vp(F(z) - (3 * a + 1) / 2, 3) == vp(F(n) - a, 3) + 1')
        if not n <= modulus * 2 ** ell:
            raise AssertionError('Failed exact check: n <= modulus * 2 ** ell')
        atom_rows.append({'k': k, 'source': str(n), 'ternary_precision': vp(F(n) - a, 3), 'binary_precision': ell})
    return {'height_estimates': checks, 'isolated_atom_tests': atom_rows}

def future_and_base_controls():

    def E(t, H):
        out = 0
        for _ in range(H):
            nxt = branch(t)
            if nxt is None:
                break
            _, t = nxt
            out += 1
        return out
    recurrence_checks = 0
    for t in range(1, 257):
        nxt = branch(t)
        if nxt is None:
            continue
        for H in range(1, 17):
            if not E(t, H) == 1 + E(nxt[1], H - 1):
                raise AssertionError('Failed exact check: E(t, H) == 1 + E(nxt[1], H - 1)')
            recurrence_checks += 1
    if not [E(7, H) for H in (1, 2, 3, 4, 8, 16)] == [1, 2, 3, 4, 4, 4]:
        raise AssertionError('Failed exact check: [E(7, H) for H in (1, 2, 3, 4, 8, 16)] == [1, 2, 3, 4, 4, 4]')
    for H in (4, 8, 16, 32, 64):
        if not E(2 ** H, H) == H:
            raise AssertionError('Failed exact check: E(2 ** H, H) == H')
    n, prefix = (1, [1])
    for _ in range(256):
        num = 3 * n + n % 2
        if not num % 2 == 0:
            raise AssertionError('Failed exact check: num % 2 == 0')
        z = num // 2
        if not z > n:
            raise AssertionError('Failed exact check: z > n')
        n = z
        if len(prefix) < 12:
            prefix.append(n)
    return {'escape_recurrences': recurrence_checks, 'fixed_t_7_costs': [E(7, H) for H in (1, 2, 3, 4, 8, 16)], 'expanding_rational_base_prefix': prefix, 'rational_base_steps': 256}

def controls():
    root = Path(__file__).resolve().parents[7]
    util = root / 'wiki/research/spine_potential/paid_excursion/evidence'
    sys.path.insert(0, str(util))
    from util import records, finite_phase
    import contextlib
    import io
    data = json.loads((util / 'assets/inputs.json').read_text())
    results = [records.signed_records(r['m'], r['H']) for r in data['finite_optima']]
    bank_failures = []
    if not F(3, 2) ** 16 < F(8, 5) ** 15:
        raise AssertionError('Failed exact check: F(3, 2) ** 16 < F(8, 5) ** 15')

    def original_bank(x):
        a = vp(F(x + 1, 4), 2)
        return F(2 * a) if a < 0 else geometric_bank((x + 1) // 4)
    for got, expected in zip(results, data['finite_optima']):
        if not got['optimum'] == expected['optimum']:
            raise AssertionError("Failed exact check: got['optimum'] == expected['optimum']")
        if not got['peak_u'] == expected['peak_u']:
            raise AssertionError("Failed exact check: got['peak_u'] == expected['peak_u']")
        source = expected['m']
        xs, ls, live = records.orbit(source, 4)
        if not all(live):
            raise AssertionError('Failed exact check: all(live)')
        cuts = [0]
        while cuts[-1] < 4:
            cuts.append(min(range(cuts[-1] + 1, 5), key=lambda i: ls[i]))
        failed = []
        for lo, hi in zip(cuts, cuts[1:]):
            left, right = (xs[lo], xs[hi])
            delta = original_bank(right) - original_bank(left)
            ratio = F(right + 1, left + 1)
            if ratio <= F(3, 2) and delta >= F(-1, 16):
                failed.append({'lo': lo, 'hi': hi, 'left': str(left), 'right': str(right), 'shifted_ratio': str(ratio), 'U_increment': str(delta)})
        if not failed:
            raise AssertionError('Failed exact check: failed')
        bank_failures.append({'original': str(source), 'H': expected['H'], 'aligned_endpoint': 4, 'failed_edges': failed})
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        finite_phase.run()
    phase = [json.loads(row) for row in buf.getvalue().splitlines()]
    if not sum((row['test'] == 'paid' for row in phase)) == 11:
        raise AssertionError("Failed exact check: sum((row['test'] == 'paid' for row in phase)) == 11")
    if not sum((row['test'] == 'cuts' for row in phase)) == 4:
        raise AssertionError("Failed exact check: sum((row['test'] == 'cuts' for row in phase)) == 4")
    xs, _, _ = records.orbit(27, 27)
    core = lambda x: x + 1 >> records.v2(x + 1)
    if not (core(xs[1]), core(xs[26])) == (21, 21):
        raise AssertionError('Failed exact check: (core(xs[1]), core(xs[26])) == (21, 21)')
    if not (core(xs[2]), core(xs[27])) == (63, 63):
        raise AssertionError('Failed exact check: (core(xs[2]), core(xs[27])) == (63, 63)')
    if not literal(59, '110') == 67:
        raise AssertionError("Failed exact check: literal(59, '110') == 67")
    if not (vp(60, 2) == 2 and vp(2 * 68 - 1, 3) == 3):
        raise AssertionError('Failed exact check: vp(60, 2) == 2 and vp(2 * 68 - 1, 3) == 3')
    return {'finite_optima': results, 'phase': phase, 'geometric_bank_original_failures': bank_failures, 'initial_backward_exception': {'x': 59, 'y': 60, 'next_y': 68, 'actual_a': 2, 'backward_valuation': 3}, 'repeated_original_core': {'m': 27, 'times': [1, 26, 2, 27], 'cores': [21, 21, 63, 63]}}
