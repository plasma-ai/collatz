"""Exact finite source-stage tests; universal assertions use the proof."""

from collections import Counter
from fractions import Fraction as F
import importlib.util
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'wiki').is_dir() and (p / 'pyproject.toml').is_file())
MODULE = ROOT / 'wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/util/core.py'
spec = importlib.util.spec_from_file_location('source_elimination_sparse_core', MODULE)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

from .common import check


def rho(x):
    return 2**x[0] * x[1]


def atom(x):
    return {} if x in (None, c.ABSORBER) else {x: F(1)}


def identity(x, p, h):
    check(c.add(atom(x), c.scale(atom(p), -1)) == c.add(h, c.scale(c.push(h), -1)),
          ('cochain', x, p, h))


def inverse_core(x):
    j, v = x
    n = 2**(j+1)*v - 1
    J = c.valuation(n, 3)
    if J < 2:
        return None
    p = J, n // 3**J
    check(c.region(p) == 'D' and c.quotient(p) == x, ('inverse', x, p))
    return p


def induced(x):
    target = c.quotient(x)
    h = atom(x)
    count = 1
    while target not in (None, c.ABSORBER) and c.region(target) != 'D':
        p, g = c.parent_and_cochain(target)
        h = c.add(h, g)
        target = p
        count += 1
        check(count < 10000, ('induced_cap', x))
    if target == c.ABSORBER:
        target = None
    identity(x, target, h)
    return target, h


def rule(x, lookahead=1):
    if c.region(x) != 'D':
        p, h = c.parent_and_cochain(x)
        return p, h, c.region(x)
    p = inverse_core(x)
    if p is not None:
        return p, c.scale(atom(p), -1), 'inverse_D'
    j, v = x
    if j == 3 and v % 32 == 1:
        p = c.quotient(c.quotient(x))
        return p, c.add(atom(x), atom(c.quotient(x))), 'two_burst'
    p, h = x, {}
    for depth in range(1, lookahead+1):
        p, g = induced(p)
        h = c.add(h, g)
        if p is None or 9*rho(p) <= 8*rho(x):
            return p, h, 'return_' + str(depth)
    return x, {}, 'stuck'


def forest(x, lookahead=1):
    start, h, labels = x, {}, []
    while x is not None:
        p, g, label = rule(x, lookahead)
        if p == x:
            break
        identity(x, p, g)
        check(p is None or 9*rho(p) <= 8*rho(x), ('rho_drop', x, p, label))
        h = c.add(h, g)
        labels.append(label)
        x = p
        check(len(labels) < 1000, ('forest_cap', start))
    identity(start, x, h)
    return x, h, labels


def cycles(multiplier, sign, start):
    n, seq = start, []
    while n not in seq:
        seq.append(n)
        n = c.step(n, multiplier, sign)
        check(len(seq) < 1000, ('control_cap', multiplier, sign, start))
    return seq[seq.index(n):]


def run():
    result = {'scope': 'Exact finite regression tests, with symbolic proofs required separately.'}
    inverse = []
    for v in (35+36*k for k in range(200)):
        x = 2, v
        p = inverse_core(x)
        check(p is not None, ('inverse_family_missing', x))
        check(81*c.rank(p) < 64*c.rank(x), ('beta_calibration', x, p))
        check(9*rho(p) < 8*rho(x), ('rho_calibration', x, p))
        identity(x, p, c.scale(atom(p), -1))
        if len(inverse) < 4:
            inverse.append({'x': x, 'p': p, 'beta_ratio': str(F(c.rank(p), c.rank(x)))})
    result['inverse_calibration'] = {'tested': 200, 'examples': inverse}

    forward = []
    forward_count = 0
    for z in range(300):
        if z % 3 == 1:
            continue
        n, x = 7+256*z, (3, 1+32*z)
        check(c.pi(n) == x, ('source_address', z))
        check(c.burst(n) == 13+432*z, ('burst_one', z))
        check(c.burst(c.burst(n)) == 5+162*z, ('burst_two', z))
        p = c.pi(5+162*z)
        check(c.quotient(c.quotient(x)) == p, ('quotient_two', z))
        check(c.rank(p) < c.rank(x) and 2*rho(p) <= rho(x), ('forward_drop', z, p))
        identity(x, p, c.add(atom(x), atom(c.quotient(x))))
        forward_count += 1
        if len(forward) < 4:
            forward.append({'z': z, 'x': x, 'p': p, 'rho_ratio': str(F(rho(p), rho(x)))})
    result['forward_calibration'] = {'tested': forward_count, 'examples': forward}

    spikes = []
    for r in (5, 37, 69, 101, 133, 165, 197):
        x = r, 1
        p, h = induced(x)
        expected = 2, (3**(r+1)+7)//32
        check(p == expected, ('spike_formula', r, p))
        check(inverse_core(p) is None, ('spike_destination_has_inverse', r))
        root, correction, labels = forest(x)
        spikes.append({'r': r, 'return_rho_ratio': str(F(rho(p), rho(x))),
                       'inverse_at_source': inverse_core(x), 'forest_root': root,
                       'rules': labels, 'cochain_norm': str(sum(map(abs, correction.values())))})
    result['spikes'] = spikes
    for r in (37+96*k for k in range(12)):
        root, h, labels = forest((r, 1))
        check(root == (r, 1) and not h and not labels, ('infinite_trap_regression', r))
    result['symbolic_trap_regressions'] = 12

    # A deliberately small panel checks bookkeeping, not coverage.
    sources = {x: F(1, c.rank(x)) for _, x in c.states_below(2**15) if x != c.ABSORBER}
    stage_summaries = []
    b, H = dict(sources), {}
    for k in (1, 2, 4, 8):
        next_b, stage_h, labels = {}, {}, Counter()
        for x, mass in b.items():
            p, h, used = forest(x, k)
            next_b = c.add(next_b, c.scale(atom(p), mass))
            stage_h = c.add(stage_h, c.scale(h, mass))
            labels.update(used)
        H = c.add(H, stage_h)
        check(c.add(sources, c.scale(next_b, -1)) == c.add(H, c.scale(c.push(H), -1)),
              ('batch_identity', k))
        flux = sum((mass for x, mass in H.items() if c.quotient(x) in (None, c.ABSORBER)), F())
        check(sum(sources.values()) - sum(next_b.values()) == flux, ('flux', k))
        check(sum(next_b.values()) <= sum(b.values()), ('mass_increase', k))
        check(all(value > 0 for value in next_b.values()), ('nonpositive', k))
        stage_summaries.append({'lookahead': k, 'remaining_states': len(next_b),
                                'remaining_mass': str(sum(next_b.values())),
                                'terminal_flux': str(flux),
                                'correction_norm': str(sum(map(abs, H.values()))),
                                'rules_used': dict(labels),
                                'roots': sorted(next_b, key=rho)[:12]})
        b = next_b
    result['finite_panel'] = {'states': len(sources), 'beta_bound': 2**15,
                              'stages': stage_summaries}

    controls = []
    for multiplier, sign, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        cycle = cycles(multiplier, sign, start)
        check(1 not in cycle, ('control_absorbed', cycle))
        check(c.step(cycle[-1], multiplier, sign) == cycle[0], ('control_not_closed', cycle))
        # On this closed component the invariant functional is total mass.
        h = {n: F((-1)**i * (i+1), 7) for i, n in enumerate(cycle)}
        pushed = {c.step(n, multiplier, sign): value for n, value in h.items()}
        check(sum(h.values()) == sum(pushed.values()), ('control_flux', cycle))
        controls.append({'map': [multiplier, sign], 'cycle': cycle,
                         'signed_coboundary_mass': str(sum(h.values())-sum(pushed.values()))})
    result['native_controls'] = controls
    result['literal_merger_controls'] = [
        {'map': [m, s], 'P63': c.burst(63, m, s), 'P2_31': c.burst(c.burst(31, m, s), m, s)}
        for m, s in ((3, 1), (3, -1), (5, 1))]
    return result
