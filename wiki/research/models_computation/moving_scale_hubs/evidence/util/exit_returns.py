"""Uniform two-step band lift, checked on the existing exact-source panels."""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

from .exit_partitions import exits, require, step


def band_end(n, q, c, A):
    B = 2 * A
    z = n
    time = 0
    while A <= z < B:
        z = step(z, q, c)
        time += 1
        require(time <= 2, 'two-step band exit for these maps and A>=8')
    return z, time


def lift(q, c, A):
    oldex, atoms, _ = exits(q, c, A)
    # Higher-scale classification is used ONLY as an independent check.
    newex, newatoms, _ = exits(q, c, 2 * A)
    v = {e: len(src) for e, src in atoms.items()}
    edge = {}
    for e in atoms:
        z, t = band_end(e, q, c, A)
        edge[e] = ('out', z) if z >= 2 * A else ('next', oldex[z])
    terminal = {}
    graph_cycles = []
    for e in atoms:
        if e in terminal:
            continue
        path = []
        index = {}
        x = e
        while x and x not in terminal and x not in index:
            index[x] = len(path)
            path.append(x)
            kind, y = edge[x]
            if kind == 'out':
                terminal[x] = y
                break
            x = y
        if x in index and x not in terminal:
            graph_cycles.append(path[index[x] :])
            dest = 0
        else:
            dest = terminal.get(x, 0)
        for a in path:
            terminal[a] = dest
    raw_low = Counter()
    direct = Counter()
    for n in range(A, 2 * A):
        z, t = band_end(n, q, c, A)
        if z < A:
            raw_low[z] += 1
        else:
            direct[z] += 1
    expected = Counter()
    for u in range(1, A):
        value = int(2 * u >= A)
        if q == 3:
            value += int(4 * u >= 3 * A + c and u % 3 == c % 3)
        expected[u] = value
    expected = +expected
    require(raw_low == expected, 'uniform literal birth coefficient')
    direct_limit = 2 if q == 3 else 1
    require(
        max(direct.values(), default=0) <= direct_limit,
        'bounded direct birth multiplicity',
    )
    reinforcement = Counter()
    low_absorbed = 0
    for u, mass in raw_low.items():
        if oldex[u]:
            reinforcement[oldex[u]] += mass
        else:
            low_absorbed += mass
    heavy = Counter()
    absorbed = 0
    for e, mass in v.items():
        require(
            terminal[e] == (e if e >= 2 * A else newex[e]),
            'return graph exact exit map',
        )
        w = mass + reinforcement[e]
        if terminal[e]:
            heavy[terminal[e]] += w
        else:
            absorbed += w
    require(
        heavy + direct == Counter({e: len(src) for e, src in newatoms.items()}),
        'complete two-scale analytic lift',
    )
    require(
        sum(v.values()) + A
        == sum(heavy.values()) + sum(direct.values()) + absorbed + low_absorbed,
        'all old and newborn sources',
    )
    E = sum(len(src) ** 2 for src in newatoms.values())
    EH = sum(x * x for x in heavy.values())
    addition = E - EH
    require(
        addition == sum(2 * heavy[f] * d + d * d for f, d in direct.items()),
        'direct birth cross identity',
    )
    require(addition < 2 * direct_limit * 2 * A, 'uniform linear direct-birth price')
    worst = max(v, key=lambda e: 2 * reinforcement[e] - v[e])
    profile = Counter()
    for e, mass in v.items():
        src = atoms[e]
        odd = sum(n % 2 for n in src)
        fertile = sum(n % 3 == (2 * c) % 3 for n in src) if q == 3 else None
        if q == 3:
            require(odd == 1 + fertile, 'single-boundary-edge atom flux')
        profile[e % (q * q)] += mass
    return dict(
        q=q,
        c=c,
        A=A,
        B=2 * A,
        old_atoms=len(v),
        return_edges=sum(k == 'next' and bool(x) for k, x in edge.values()),
        graph_cycles=graph_cycles,
        low_birth_total=sum(raw_low.values()),
        low_birth_absorbed=low_absorbed,
        direct_birth_mass=sum(direct.values()),
        direct_max=max(direct.values(), default=0),
        reinforced_absorbed=absorbed,
        heavy_energy=EH,
        new_energy=E,
        direct_energy_addition=addition,
        half_reinforcement_failure=dict(
            exit=worst,
            mass=v[worst],
            reinforcement=reinforcement[worst],
            twice_excess=2 * reinforcement[worst] - v[worst],
        ),
        largest_heavy=max(heavy.values(), default=0),
        cell_alias_1024=dict(first_root=1025, other_root=1079)
        if (q, c, A) == (3, 1, 1024)
        else None,
    )


def false_height_lift():
    asset = json.loads(
        (Path(__file__).parents[1] / 'assets/exit_scale_potentials.json').read_text()
    )[0]
    w = {tuple(r['cell']): Fraction(*r['value']) for r in asset['weights']}
    out = []
    for A in [1619, 1620]:
        energies = []
        for B in [A, 2 * A]:
            _, atoms, _ = exits(3, 1, B)
            energies.append(
                sum(
                    (
                        w[(e % 9, 16 * (e - B) // B)] * len(src) ** 2
                        for e, src in atoms.items()
                    ),
                    Fraction(0),
                )
            )
        drift = energies[1] - Fraction(12, 5) * energies[0]
        out.append(
            dict(
                A=A,
                energies=[[x.numerator, x.denominator] for x in energies],
                normalized_drift=[(drift / A).numerator, (drift / A).denominator],
                passes_242=drift <= 242 * A,
            )
        )
    require(
        out[0]['passes_242'] and not out[1]['passes_242'], 'named false height lift'
    )
    return out


def check(checker):
    potentials = json.loads(
        (Path(__file__).parents[1] / 'assets/exit_scale_potentials.json').read_text()
    )
    require(
        {(r['q'], r['c']) for r in potentials} == {(3, 1), (3, -1), (5, 1)},
        'native potential domains',
    )
    mu = Fraction(12, 5)
    require(12**16 < 2**21 * 5**16, 'quadratic exponent below twice the boxed floor')
    for candidate in potentials:
        q, c = candidate['q'], candidate['c']
        weights = {
            tuple(r['cell']): Fraction(*r['value']) for r in candidate['weights']
        }
        require(
            all(1 <= w <= 4 for w in weights.values()),
            'bounded positive proposed potential',
        )
        data = {A: exits(q, c, A) for A in [256, 512, 1024, 2048, 4096]}
        energy = {
            A: sum(
                (
                    weights[(e % (q * q), 16 * (e - A) // A)] * len(src) ** 2
                    for e, src in atoms.items()
                ),
                Fraction(0),
            )
            for A, (_, atoms, _) in data.items()
        }
        drifts = {
            A: (energy[2 * A] - mu * energy[A]) / A for A in [256, 512, 1024, 2048]
        }
        Kfit = max(Fraction(0), drifts[512], drifts[2048])
        Kall = max(Fraction(0), *drifts.values())
        require(
            Kfit == Fraction(*candidate['Kfit'])
            and Kall == Fraction(*candidate['Kall']),
            'exact fitted and held-out drift',
        )
        if (q, c) == (3, 1):
            require(Kall < 242, 'finite rational dyadic candidate')
        else:
            require(
                Kfit == 0 and Kall > 0, 'native control fit fails a held-out transition'
            )
        for A in [256, 512, 1024]:
            require(
                energy[4 * A] <= mu * mu * energy[A] + Kall * (mu + 2) * A,
                'two-level exact quadratic inequality',
            )
        for A in [256, 512, 1024, 2048]:
            row = lift(q, c, A)
            oldex, oldatoms, _ = data[A]
            newex, newatoms, _ = data[2 * A]
            old_mass = Counter()
            old_square = Counter()
            absorbed_square = 0
            for e, src in oldatoms.items():
                f = e if e >= 2 * A else newex[e]
                if f:
                    old_mass[f] += len(src)
                    old_square[f] += len(src) ** 2
                else:
                    absorbed_square += len(src) ** 2
            birth = Counter(newex[n] for n in range(A, 2 * A) if newex[n])
            old_energy = sum(len(s) ** 2 for s in oldatoms.values())
            merges = sum(v * v - old_square[f] for f, v in old_mass.items())
            cross = 2 * sum(v * birth[f] for f, v in old_mass.items())
            birth_square = sum(v * v for v in birth.values())
            require(
                row['new_energy']
                == old_energy - absorbed_square + merges + cross + birth_square,
                'whole-source quadratic identity',
            )
            for e, src in newatoms.items():
                odd = [n for n in src if n % 2]
                require(len(odd) == birth[e], 'one upper-half member per odd ray')
                ray_total = 0
                for n in odd:
                    while n < 2 * A:
                        require(newex[n] == e, 'complete doubling-ray closure')
                        ray_total += 1
                        n *= 2
                require(ray_total == len(src), 'disjoint odd-ray source count')
            if (q, c) == (3, 1):
                expected = {
                    256: (7506, 679),
                    512: (52103, 1217),
                    1024: (237340, 3445),
                    2048: (1085683, 7149),
                }
                require(
                    (row['heavy_energy'], row['direct_energy_addition']) == expected[A],
                    'named heavy and direct energies',
                )
                if A == 256:
                    require(
                        row['half_reinforcement_failure']
                        == dict(exit=350, mass=44, reinforcement=25, twice_excess=6),
                        'half-reinforcement counterexample',
                    )
                if A == 1024:
                    require(
                        1025 % 9 == 1079 % 9
                        and 16 * (1025 - A) // A == 16 * (1079 - A) // A,
                        'same residue-height cell',
                    )
                    require(
                        newex[1025] == 0 and newex[1079] == 2429,
                        'distinct completed futures in one cell',
                    )
                    require(
                        len(oldatoms[1025]) == 5 and len(oldatoms[1079]) == 226,
                        'original alias masses',
                    )
            checker.check(
                f'exact two-scale return and quadratic panel {q}x{c:+} A={A}', True
            )
    false_height_lift()
    checker.check('all-integer extension fails at cutoff 1620', True)
