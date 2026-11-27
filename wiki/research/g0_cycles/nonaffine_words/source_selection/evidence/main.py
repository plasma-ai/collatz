# evidence: full
"""Replay the finite source-selection obstructions and surviving repairs.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/main.py

Full coverage: prescribed-word windows; finite strip counts and the certified
3072-step arc bound; complete clock-one and selected all-clock increment
scans; brute comparisons; exact repair witnesses and adaptive cells; global
Schur absence; residue projections; the variable-forcing countermodel; controls.
Uses Python integers/rationals and C++17 with 128-bit extensions. Expected
runtime several minutes on one thread; use a 4 GiB memory ceiling. Requires repository Python
and c++; no network or private inputs. All checks survive python -O. This
does not verify an external logarithmic theorem, universal selection, or L526.
"""

from __future__ import annotations

import json
import random
import shutil
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from exact import (
    arc_maximum,
    factors,
    need,
    next_odd,
    numerators,
    pools,
    project,
    strip,
    strip_count,
)

BASE = HERE.parents[1] / 'phase_certificates/evidence/assets'
OUTPUT = HERE / 'output'
MOD = 3**39
CONTROLS = [
    (3, 1, [1]),
    (3, -1, [5, 7]),
    (3, -1, [17, 25, 37, 55, 41, 61, 91]),
    (5, 1, [13, 33, 83]),
    (5, 1, [17, 43, 27]),
]


def load_words():
    paths = {
        p.stem: p for p in (HERE / 'assets').glob('*.json') if p.stem != 'certificates'
    }
    paths['strong'] = BASE / 'binary_small_weight_obstruction.json'
    paths['local_unit'] = BASE / 'binary_pair_floor_obstruction.json'
    result = {}
    for name, path in paths.items():
        word = json.loads(path.read_text())
        need(
            set(word) == {1, 2} and (len(word), sum(word)) == (15601, 24727),
            'binary counts',
        )
        need(
            gcd(len(word), sum(word)) == 1 and len(word) % 2 == 1,
            'primitive and no half',
        )
        D, cs = numerators(word)
        need(D > 0 and min(cs) // D >= 330750, 'positive full divisor and floor')
        result[name] = word, D, cs
    spec = json.loads((HERE / 'assets/certificates.json').read_text())
    for source, target, key in [
        ('strong', 'coupled_obstruction', 'coupled_swaps'),
        ('strong', 'joint_edited', 'joint_swaps'),
        ('coupled_obstruction', 'increment_edited', 'increment_swaps'),
    ]:
        changed = result[source][0].copy()
        for i, j in spec[key]:
            need(
                j == i + 1 and changed[i] != changed[j], 'adjacent unequal-letter swap'
            )
            changed[i], changed[j] = changed[j], changed[i]
        need(changed == result[target][0], 'literal edited input')
    for name, floor, g in [
        ('strong', 346801, 1),
        ('coupled_obstruction', 345119, 1),
        ('joint_edited', 445256, 5),
        ('increment_edited', 353485, 5),
    ]:
        w, D, cs = result[name]
        need(min(cs) // D == floor and gcd(D, cs[0]) == g, 'native input invariants')
        need(
            factors(w, 28) == len(w) and max(cs) > 2 * 3**28 * D,
            'window-injective domain',
        )
    w, D, _ = result['coupled_obstruction']
    K, A, P = len(w), sum(w), 0
    heights = []
    for i, a in enumerate(w):
        heights.append(K * P - A * i)
        P += a
    need(
        (max(heights) - min(heights)) * 3**K + 4 * K * D < 54 * K * 3**K,
        'counterexample Omega below 54',
    )
    need(2 * 3**100 * 3 * D > K * 2 ** (A + 108), 'paid threshold at most 100')
    for name, width, minimum in [
        ('strip_narrow', Fraction(5, 2), 128900010),
        ('strip_medium', Fraction(4), 84139458),
        ('strip_wide', Fraction(8), 32891954),
        ('strip_wide_edited', Fraction(8), 32826320),
    ]:
        w, D, cs = result[name]
        P, heights = 0, []
        for i, a in enumerate(w):
            heights.append(K * P - A * i)
            P += a
        need(
            Fraction(max(heights) - min(heights), K) <= width
            and min(cs) // D == minimum
            and gcd(D, cs[0]) == 1,
            'exact rational strip and native minimum',
        )
        low = sorted(cs)[:64]
        need(3 * min(low) > 2 * max(low), 'separated real-sum ranges for low pools')
    need(
        factors(result['strip_wide'][0], 28) == K,
        'wide strip has distinct short factors',
    )
    return result, spec


def compile_scanners():
    compiler = shutil.which('c++')
    need(compiler is not None, 'C++17 compiler required')
    for name in ('coupled', 'increments', 'schur'):
        subprocess.run(
            [
                compiler,
                '-std=c++17',
                '-O2',
                str(HERE / 'util' / (name + '.cpp')),
                '-o',
                str(OUTPUT / name),
            ],
            check=True,
            timeout=120,
        )


def scan(word, D, cs, kind, label):
    bs = [cs[(i + 1) % len(cs)] - c for i, c in enumerate(cs)]
    values = [c // D for c in cs] + [b // D for b in bs]
    need(max(map(abs, values)) < 2**120, 'safe signed 128-bit floor arithmetic')
    if kind == 'coupled':
        data = f'{len(word)} {2 * D % MOD}\n' + ''.join(
            f'{c // D} {c % MOD} {int(a == 1)}\n' for a, c in zip(word, cs)
        )
    else:
        data = f'{len(word)}\n' + ''.join(
            f'{c // D} {c % MOD} {b // D} {b % MOD}\n' for c, b in zip(cs, bs)
        )
    path = OUTPUT / (label + '.in')
    path.write_text(data)
    run = subprocess.run(
        [str(OUTPUT / kind), str(path), '10000000'],
        capture_output=True,
        text=True,
        check=True,
        timeout=300,
    )
    need('complete 1 ' in run.stderr, 'complete candidate scan')
    hits = set()
    boundary = 0
    for line in run.stdout.splitlines():
        i, j, k, sign, p = map(int, line.split())
        N = bs[i] + bs[j] + sign * cs[k]
        need(N % 2 == 1, 'odd nonzero literal numerator')
        if kind == 'coupled':
            need(word[i] == word[j] == 1, 'actual clock-one eligibility')
            L = cs[i] + cs[j] + 2 * D + 2 * sign * cs[k]
            need(
                L == 2 * N and L % 4 == 2,
                'exact successor identity and binary valuation',
            )
        core, vals = strip(N)
        need(
            vals[1] == p or (p == 39 and vals[1] >= 39), 'untruncated ternary valuation'
        )
        boundary += core == D
        if core < D:
            hits.add((i, j, k, sign))
    return hits, boundary


def small_scans():
    rng = random.Random(3325)
    rows = []
    for K in (7, 13, 23, 41):
        for trial in range(3):
            A = 1585 * K // 1000 + 1
            w = [1] * K
            for _ in range(A - K):
                w[rng.randrange(K)] += 1
            D, cs = numerators(w)
            need(D > 0, 'positive small test divisor')
            bs = [cs[(i + 1) % K] - cs[i] for i in range(K)]
            for kind in ('coupled', 'increments'):
                expected = set()
                for i in range(K):
                    for j in range(i, K):
                        if kind == 'coupled' and (w[i] != 1 or w[j] != 1):
                            continue
                        for k in range(K):
                            for sign in (-1, 1):
                                if strip(bs[i] + bs[j] + sign * cs[k])[0] < D:
                                    expected.add((i, j, k, sign))
                actual, _ = scan(w, D, cs, kind, 'small_' + kind)
                need(actual == expected, 'candidate reduction equals full brute force')
            rows.append(dict(K=K, trial=trial, maximum_clock=max(w)))
    return rows


def large_scans(words):
    rows = []
    for name, kind, expected in [
        ('strong', 'coupled', 2),
        ('coupled_obstruction', 'coupled', 0),
        ('strong', 'increments', 10),
        ('coupled_obstruction', 'increments', 10),
        ('increment_edited', 'increments', 4),
    ]:
        w, D, cs = words[name]
        hits, boundary = scan(w, D, cs, kind, name + '_' + kind)
        need(
            len(hits) == expected and boundary == 6475,
            'complete strict and boundary counts',
        )
        rows.append(
            dict(
                word=name,
                kind=kind,
                strict=len(hits),
                boundary=boundary,
                witnesses=[list(h) for h in sorted(hits)],
            )
        )
    return rows


def witnesses_and_cells(words, spec):
    checked = 0
    for name, rows in spec['strip_witnesses'].items():
        _, D, cs = words[name]
        for row in rows:
            N = sum(c * cs[i] for c, i in zip(row['weights'], row['phases']))
            core, vals = strip(N)
            need(core < D and vals == row['valuations'], 'retained strip repair')
            checked += 1
    for name, key in [
        ('strong', 'weight_four_witnesses'),
        ('joint_edited', 'joint_weight_witnesses'),
    ]:
        _, D, cs = words[name]
        for row in spec[key]:
            core, vals = strip(
                sum(c * cs[i] for c, i in zip(row['signs'], row['phases']))
            )
            need(core < D and vals == row['valuations'], 'retained weighted repair')
            checked += 1
    _, D, cs = words['local_unit']
    core, vals = strip(cs[3589] + cs[3626] - cs[3546])
    need(
        core < D and vals == [0, 10],
        'local unit repair at the global-modulus obstruction',
    )
    _, D, cs = words['strip_wide']
    core, vals = strip(cs[5071] - cs[3811])
    need(core < D and vals == [35, 6], 'pair certificate beyond distinct short factors')
    _, D, cs = words['strip_wide_edited']
    N = cs[2207] + cs[7816] + cs[12340] - cs[7829] - cs[2217]
    core, vals = strip(N)
    need(core < D and vals == [0, 9], 'displayed adaptive five-term witness')
    counts = {}
    expected = {
        'strip_narrow': [209, 514, 475],
        'strip_medium': [93, 326, 307],
        'strip_wide': [50, 120, 175],
        'strip_wide_edited': [56, 110, 177],
    }
    for name, target in expected.items():
        _, D, cs = words[name]
        for p in (0, 1, 3, 8, 12):
            need(pools(cs, D, p, False)['count'] == 0, 'chosen low pools fail')
        rows = [pools(cs, D, p, True) for p in (0, 3, 8)]
        need([r['count'] for r in rows] == target, 'height-matched cell repair')
        counts[name] = rows
    for name, target in [
        ('joint_edited', [39, 35, 42, 105]),
        ('increment_edited', [39, 38, 49, 51]),
    ]:
        _, D, cs = words[name]
        rows = [pools(cs, D, p, True) for p in (0, 3, 8, 12)]
        need([r['count'] for r in rows] == target, 'simultaneous adaptive repair')
        counts[name] = rows
    _, D, cs = words['strong']
    low, adaptive = pools(cs, D, 0, False), pools(cs, D, 0, True)
    need(
        (low['pair_cells'], low['triple_cells'], low['containing_cells'])
        == (2078, 45455, 12582949),
        'actual low-pool occupancy',
    )
    need(
        (adaptive['pair_cells'], adaptive['triple_cells'], adaptive['containing_cells'])
        == (32880, 45455, 126372899),
        'actual adaptive occupancy',
    )
    return dict(
        weighted_witnesses=checked, cells=counts, original_occupancies=[low, adaptive]
    )


def schur_counts(words):
    rows = []
    for name, beta, expected in [
        ('strong', 46, (0, 0)),
        ('local_unit', 46, (0, 0)),
        ('strip_narrow', 20, (1453, 752)),
        ('strip_medium', 20, (651, 374)),
        ('strip_wide', 22, (73, 26)),
        ('strip_wide_edited', 22, (46, 28)),
    ]:
        _, D, cs = words[name]
        q = 3**beta
        need(q < 2**126 and q * D > 2 * max(cs), 'paid global modulus')
        inv = pow(D, -1, q)
        residues = [c % q * inv % q for c in cs]
        path = OUTPUT / 'schur.in'
        path.write_text(f'{len(cs)} {q}\n' + '\n'.join(map(str, residues)) + '\n')
        run = subprocess.run(
            [str(OUTPUT / 'schur'), str(path)],
            capture_output=True,
            text=True,
            check=True,
            timeout=120,
        )
        fields = run.stderr.split()
        actual = int(fields[1]), int(fields[3])
        need(actual == expected, 'complete global Schur count')
        for line in run.stdout.splitlines():
            i, j, k = map(int, line.split())
            N = cs[i] + cs[j] - cs[k]
            need(
                N % q == 0 and abs(N) < q * D and strip(N)[0] < D,
                'global Schur witness',
            )
        rows.append(
            dict(word=name, beta=beta, ordered=actual[0], distinct_phase=actual[1])
        )
    return rows


def window_and_entropy():
    path = HERE.parents[1] / 'phase_admission/evidence/util/core.py'
    spec = spec_from_file_location('paired_word_core', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    params = module.christoffel(617, 396)
    params[506] = (4, 0, params[506][2])
    _, _, U, V = module.source(params)
    w = list(U + V)
    K, A = len(w), sum(w)
    need((K, A) == (31202, 49454), 'prescribed original counts')
    D, _ = numerators(w)
    P, heights = 0, []
    for i, a in enumerate(w):
        heights.append(K * P - A * i)
        P += a
    need(
        (max(heights) - min(heights)) * 3**K + 4 * K * D < 9 * K * 3**K,
        'seam-paid Omega below nine',
    )
    need(2**46 * 3 * D > K * 2 ** (A + 9), 'strict original height comparison')
    need(
        factors(w, 28) == 193 and w[3:31] == w[18:46] and sum(w[3:31]) == 45,
        'exact repeated prescribed window',
    )
    K, A = 15601, 24727
    D = 2**A - 3**K
    need(3**20 * 3 * D > 2 * K * 2 ** (A + 2), 'length-twenty window height')
    widths = [(11, 10), (3, 2), (17, 10), (9, 5), (19, 10), (97, 50)]
    counts = [strip_count(20, n, d) for n, d in widths]
    need(
        counts == [94, 23552, 140544, 279936, 613008, 1096416],
        'finite raw-strip counts',
    )
    eligible = arc_maximum(3072, Fraction(1, 10))
    need(eligible == 312 and 6146 * 2**312 < 2**325, 'finite-block entropy bound')
    need(232375 * 7672 + 79112150 < 242688 * 7672, 'conditional-tail threshold')
    return dict(
        prescribed_factors=193,
        finite_strip_counts=counts,
        arc_maximum=eligible,
        conditional_log2_period=7672,
    )


def projection_and_forcing(words):
    w, D, cs = words['strong']
    projected = project(cs, D, 3)
    need(
        [r['vertices'] for r in projected] == [2**p for p in range(1, 10)],
        'projection vertices',
    )
    need(all(r['cycles'] == [[1]] for r in projected), 'no nonconstant rewired target')
    u = [2 * (c // (2 * D)) + 1 for c in cs]

    def forcing(values):
        return [
            (values[(i + 1) % len(w)] << a) - 3 * values[i] for i, a in enumerate(w)
        ]

    before = forcing(u)
    delta = sum(before) - len(w)
    need(delta % 2 == 0 and abs(delta) < len(w), 'rounded mean discrepancy')
    adjustments = abs(delta) // 2
    direction = 1 if delta > 0 else -1
    for j in range(adjustments):
        t = 2 ** w[(j - 1) % len(w)] - 3
        need(t in (-1, 1), 'binary mean correction')
        u[j] -= 2 * direction * t
    after = forcing(u)
    histogram = dict(Counter(after))
    need(
        histogram
        == {
            -11: 2,
            -5: 377,
            -3: 1672,
            -1: 3569,
            1: 4395,
            3: 3491,
            5: 1722,
            7: 372,
            11: 1,
        },
        'literal nonconstant forcing histogram',
    )
    need(sum(after) == len(w) and adjustments == 7, 'exact mean forcing one')
    need(
        min(u) == 346801 and max(u) == 2958088502827127187081 and len(set(u)) == len(w),
        'distinct high positive integer record',
    )
    need(
        all(v % 2 for v in u) and max(abs(D * v - c) for v, c in zip(u, cs)) < 3 * D,
        'odd integers within the paid error',
    )
    need(
        all(abs(s - 1) < 3 * (2**a + 3) for a, s in zip(w, after)),
        'pointwise defect bound',
    )
    return dict(
        projections=projected, forcing_histogram=histogram, adjusted_phases=adjustments
    )


def controls():
    rows = []
    for m, forcing, xs in CONTROLS:
        clocks = []
        for i, x in enumerate(xs):
            y, a = next_odd(x, m, forcing)
            need(y == xs[(i + 1) % len(xs)], 'literal control closure')
            clocks.append(a)
        D = abs(2 ** sum(clocks) - m ** len(xs))
        cs = [D * x for x in xs]
        bs = [cs[(i + 1) % len(cs)] - c for i, c in enumerate(cs)]
        checks = 0
        for i in range(len(cs)):
            for j in range(i, len(cs)):
                for k in range(len(cs)):
                    for sign in (-1, 1):
                        need(
                            strip(bs[i] + bs[j] + sign * cs[k], (2, m))[0] >= D,
                            'increment control retains full divisor',
                        )
                        if clocks[i] == clocks[j] == 1:
                            L = cs[i] + cs[j] + 2 * forcing * D + 2 * sign * cs[k]
                            literal = cs[(i + 1) % len(cs)] + cs[(j + 1) % len(cs)]
                            literal -= (m - 1) // 2 * (cs[i] + cs[j])
                            literal += sign * cs[k]
                            need(
                                2 * literal == L and L % 4 == 2,
                                'sign/multiplier successor identity',
                            )
                            need(
                                strip(literal, (2, m))[0] >= D,
                                'coupled control retains full divisor',
                            )
                        checks += 1
        for row in project(xs, 1, m, m, forcing):
            if 2 * row['q'] > max(xs):
                need(xs in row['cycles'], 'projection retains literal control')
        rows.append(dict(multiplier=m, forcing=forcing, D=D, increment_checks=checks))
    word = [1, 2, 2, 3, 2, 3, 1, 2, 2, 3, 2, 3, 2, 1, 2, 3, 2, 3, 2, 3]
    D, cs = numerators(word)
    need(
        (D, cs[0], gcd(D, cs[0])) == (17588699260015, 5735576165285, 5),
        'native G=5 input',
    )
    bs = [cs[(i + 1) % len(cs)] - c for i, c in enumerate(cs)]
    strict = checks = 0
    for i in range(len(cs)):
        for j in range(i, len(cs)):
            for k in range(len(cs)):
                for sign in (-1, 1):
                    N = bs[i] + bs[j] + sign * cs[k]
                    core, _ = strip(N)
                    need(
                        N % 2 == 1 and core % 5 == 0 and core >= 5,
                        'native factor survives stripping',
                    )
                    strict += core < D
                    checks += 1
    need(
        (checks, strict, D // 5) == (8400, 6477, 3517739852003),
        'native forcing is retained',
    )
    for prime in (3, 5):
        for p in range(1, 9):
            q, order = prime**p, (prime - 1) * prime ** (p - 1)
            need(pow(2, order, q) == 1, 'order upper bound')
            for divisor in (2, prime):
                if order % divisor == 0:
                    need(pow(2, order // divisor, q) != 1, 'order exactness')
    need((3 * 330750 + 1) ** 5 < 256 * 330750**5, 'clock-one density constant')
    return rows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    report = {}

    def run(name, function):
        try:
            report[name] = function()
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, repr(exc))
            raise

    words, spec = load_words()
    compile_scanners()
    run('candidate reductions against brute force', small_scans)
    run('complete successor scans', lambda: large_scans(words))
    run('strict repairs and actual cells', lambda: witnesses_and_cells(words, spec))
    run('complete global Schur tests', lambda: schur_counts(words))
    run('windows and certified strip constants', window_and_entropy)
    run(
        'literal projection and forcing countermodel',
        lambda: projection_and_forcing(words),
    )
    run('sign multiplier and native controls', controls)
    (OUTPUT / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
