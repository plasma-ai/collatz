"""Exact finite tests for root-transfer corrections and the cap repair.

All graphs are complete finite exit-or-cycle graphs.  Floating numbers in
JSON are diagnostics; every tested inequality uses integers or Fractions.
"""

from __future__ import annotations

import importlib.util
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from .annulus import integer_log
from .graph import boundary_graph, direct_label, step

ROOT = Path(__file__).resolve().parents[6]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cap_test(A, q, c, selected=True):
    D, H = A // 2, 2 * A
    N = 3 * A // 4
    k = integer_log(N, q)
    M = Fraction(2**k * (N + q**k), q**k)
    ann, _ = boundary_graph(D, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    sources = [
        n
        for n in range(A + 1 if selected else D + 1, H, 2)
        if not selected or ((q * n + c) % 4 == 0 and q * n + c < 4 * A)
    ]
    weights = Counter(ann[n] for n in sources if ann[n] > 0)
    routed = Counter()
    groups = Counter()
    low_groups = Counter()
    capped = Counter()
    residual = Counter()
    residual_mass = sum(max(w - k, 0) for w in weights.values())
    for b, w in weights.items():
        label = b if b >= H else full[b]
        if label >= H:
            routed[label] += w
            groups[label] += 1
            capped[label] += min(w, k)
            residual[label] += max(w - k, 0)
            if b < D:
                require(b >= A // 4, (A, q, c, 'lower band', b))
                low_groups[label] += 1
    U = sum(v * v for v in routed.values())
    W = sum(v * v for v in groups.values())
    Wlow = sum(v * v for v in low_groups.values())
    direct_count = sum(b >= H for b in weights)
    low_count = sum(low_groups.values())
    require(
        Counter(full[n] for n in sources if full[n] >= H) == routed,
        (A, q, c, 'source partition'),
    )
    require(residual_mass <= M, (A, q, c, 'core residual', residual_mass, str(M)))
    require(W <= U, (A, q, c, 'unit support lower bound'))
    require(Wlow + 2 * low_count + direct_count >= W, (A, q, c, 'direct removal'))
    C2 = sum(v * v for v in capped.values())
    R2 = sum(v * v for v in residual.values())
    require(k * k * W >= C2 and residual_mass**2 >= R2, (A, q, c, 'cap norm'))
    require(2 * k * k * W + 2 * M * M >= U, (A, q, c, 'combined cap bound'))
    jtail = max(
        (
            j * sum(g for g in low_groups.values() if g >= j)
            for j in set(low_groups.values())
        ),
        default=0,
    )
    # Stress the cap at shallow depths too: the eventual proof uses k,
    # but h=1,2,3 exercise a substantial nonzero discarded population.
    cap_stress = []
    for h in sorted({1, 2, 3, k}):
        mh = Fraction(2**h * (N + q**h), q**h)
        excess = sum(max(w - h, 0) for w in weights.values())
        require(excess <= mh, (A, q, c, 'general cap', h))
        require(2 * h * h * W + 2 * excess**2 >= U, (A, q, c, 'excess transport', h))
        cap_stress.append([h, excess])
    all_low = Counter(full[b] for b in range(A // 4, A // 2) if full[b] >= H)
    fertile_low = Counter(
        full[b] for b in range(A // 4, A // 2) if b % q and full[b] >= H
    )
    full_band_W = sum(g * g for g in all_low.values())
    fertile_band_W = sum(g * g for g in fertile_low.values())
    require(Wlow <= full_band_W, (A, q, c, 'full band comparison'))
    if selected and (q, c) == (3, 1):
        require(Wlow**64 <= A**81, (A, q, c, 'finite unit-pair power probe'))
    row = dict(
        map=[q, c],
        A=A,
        mode='selected' if selected else 'annulus_odd',
        sources=len(sources),
        k=k,
        U=U,
        W=W,
        Wlow=Wlow,
        low_count=low_count,
        direct_count=direct_count,
        max_low_group=max(low_groups.values(), default=0),
        residual_mass=residual_mass,
        cap_core_bound=str(M),
        weak_unit_tail=jtail,
        unresolved=0,
        cap_stress=cap_stress,
        full_band_W=full_band_W,
        fertile_band_W=fertile_band_W,
    )
    # A next first-dip decomposition of the *unit* endpoints.  It retains
    # exact post-dip returns and distinguishes bounded-strip mergers from
    # mergers carried by a deeper exit label.
    support = [b for b in weights if b < D]
    bands = []
    for depth in [3, 4, 5]:
        cutoff = A // 2**depth
        strip, _ = boundary_graph(cutoff, H, q, c)
        split = defaultdict(Counter)
        local_diag = 0
        after_mass = 0
        for b in support:
            if full[b] < H:
                continue
            a = full[b]
            first = strip[b]
            require(first > 0, (A, q, c, 'strip survival'))
            split[a][first] += 1
            after_mass += first < cutoff
        local_diag = sum(v * v for parts in split.values() for v in parts.values())
        require(
            sum(sum(parts.values()) ** 2 for parts in split.values()) == Wlow,
            (A, q, c, 'unit recursive partition'),
        )
        bands.append(
            dict(
                depth=depth,
                cutoff=cutoff,
                diagonal=local_diag,
                cross=Wlow - local_diag,
                post_dip_mass=after_mass,
            )
        )
    row['unit_first_dip'] = bands
    if A == 128 and (q, c) == (3, 1) and selected:
        row['groups'] = {
            str(a): [
                [b, weights[b]]
                for b in sorted(weights)
                if (b if b >= H else full[b]) == a
            ]
            for a in groups
        }
    return row


def perturb_floor():
    path = ROOT / 'wiki/theory/g2_divergence/b1/L149_kl_ladder_rung4/evidence/main.py'
    spec = importlib.util.spec_from_file_location('held_l149', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    tables = mod.derive_tables()
    require(tables == mod.TABLES and len(tables) == 54, 'L149 table derivation')
    require(min(mod.CLASS_VECTOR.values()) == 1, 'positive min-normalized vector')
    require(
        max(s for terms in tables.values() for s, _ in terms) == 54,
        'maximum retardation shift',
    )
    shifts = sorted({s for terms in tables.values() for s, _ in terms})
    weights = {s: mod.derive_weight(s, 41, 64) for s in shifts}
    require(
        all(mod.weight_sound(s, w, 41, 64) for s, w in weights.items()),
        'old certificate weights',
    )
    old = mod.cert_margins(mod.CLASS_VECTOR, tables, weights)
    # A conservative finite perturbation: r**512 < 1/2 follows
    # algebraically from Bernoulli; r**32768 < 2**(-64).
    r = Fraction(511, 512)
    new = mod.cert_margins(
        mod.CLASS_VECTOR, tables, {s: r * w for s, w in weights.items()}
    )
    require(min(new.values()) > 0, 'perturbed certificate row margins')
    require(2 * 511**512 < 512**512, 'perturbation factor integer check')
    require(54 < 64 and 60 < 32768, 'retardation and constant ranges')
    require(
        Fraction(41, 64) + Fraction(1, 32768) == Fraction(20993, 32768), 'new exponent'
    )
    return dict(
        theta_prime='20993/32768',
        weight_multiplier=str(r),
        rows=len(tables),
        weights=len(weights),
        old_min_relative_margin=float(min(old[m] / mod.CLASS_VECTOR[m] for m in old)),
        new_min_relative_margin=float(min(new[m] / mod.CLASS_VECTOR[m] for m in new)),
        Q_implied_CPR_exponent=20993,
        exact_guards=True,
    )


def root_checks():
    require(3**2665 < 2**4224 and 2**4288 < 3**2706, '66 < gamma < 67')
    require(2**64 < 3**41, 'alpha < 41/32')
    require(2**128 < 3**81, 'alpha < 81/64 < 82/64')
    # Independently classify all small orbits for the two ternary maps.
    # The quinary map is checked only to its explicit finite cutoff.
    examples = {}
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        counts = Counter()
        for m in range(1, 257):
            u = m
            while u % 2 == 0:
                require(u <= m, 'initial halving')
                u //= 2
            b = step(u, q, c)
            require(b <= (q * m + abs(c)) // 2, 'post-odd size')
            x = m
            seen = set()
            for t in range(10000):
                if x in seen:
                    counts['cycle'] += 1
                    break
                if x.bit_length() > 512:
                    counts['unresolved_bit_cap'] += 1
                    break
                seen.add(x)
                x = step(x, q, c)
            else:
                counts['unresolved_step_cap'] += 1
        if q == 3:
            require(counts['cycle'] == 256, 'complete ternary control')
        examples[str((q, c))] = dict(counts)
    # The maximum-inheritance rule and its non-example for minimum events.
    require(step(1, 3, 1) == 2 and step(2, 3, 1) == 1, 'cycles allowed')
    cycle = [13, 33, 83, 208, 104, 52, 26, 13]
    require(
        step(5, 5, 1) == 13 and min(cycle) == 13, '5x+1 predecessor minimum control'
    )
    require(
        all(step(a, 5, 1) == b for a, b in zip(cycle, cycle[1:])), '5x+1 exact cycle'
    )
    # Thus min orbit(13)>5 but min orbit(5)<=5 on the quinary control;
    # minimum-above-K is not structurally predecessor-inherited.
    return dict(integer_comparisons=True, small_orbit_scope=examples)


def repair_witnesses():
    ann, _ = boundary_graph(64, 256, 3, 1)
    full, _ = boundary_graph(1, 256, 3, 1)
    require(ann[145] == 41 and ann[129] == 55, 'actual selected entrance support')
    paths = [[41, 62, 31, 47], [55, 83, 125, 188, 94, 47]]
    require(
        all(step(a, 3, 1) == b for p in paths for a, b in zip(p, p[1:])),
        'actual first-meeting witness',
    )
    require(set(paths[0]) & set(paths[1]) == {47}, 'first meeting')
    require(full[41] == full[55] == 350, 'common upper label')
    require(
        direct_label(55, 41, 256, 3, 1)[0] == 350,
        'larger point exits before dipping below the smaller',
    )
    fibre = [n for n in range(1, 256) if full[n] == 350]
    require(min(fibre) == 27 and 97 in fibre, 'least point of exiting component')
    path = []
    v = 97
    while v < 256:
        path.append(v)
        v = step(v, 3, 1)
    require(v == 350 and 27 not in path, 'component is not the least-point in-tree')
    from .annulus import mersenne_checks

    require(mersenne_checks() == (48, 20), 'supported-entrance construction checks')
    return dict(
        branch_meeting=47,
        odd_predecessors=[31, 125],
        unit_entrances=[41, 55],
        terminal_label=350,
        component_minimum=27,
        bypassing_start=97,
        supported_path_checks=48,
        distinct_sample_entrances=20,
    )
