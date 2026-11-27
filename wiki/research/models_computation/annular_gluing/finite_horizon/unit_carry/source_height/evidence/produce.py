"""Bounded discovery probe for the two open endpoint-profile comparisons.

From the repository root:
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/produce.py

Default: width 128, depth 800, ordinary inverse valuations at most 8;
the three reference paths are retained even when they need a larger letter.
Exact arithmetic, below 4 GiB, typically under five minutes. This deliberately
biased beam is not an exhaustive tree or evidence of universal coverage.
The --calibrate-only mode replays the three required paths without searching.
Generated observations go to ignored output/; retain any decisive witness
separately and check it through main.py before using it as evidence.
"""

import json
from pathlib import Path
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from util.inverse_profiles import Node, anchor_node, less
from util.deep_sources import analyse, require, step


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    parser.add_argument('--calibrate-only', action='store_true')
    args = parser.parse_args()
    checker = Checker()
    out = dict(
        width=128,
        depth=800,
        max_a=8,
        visited=0,
        nonimmediate=0,
        failures=[],
        bad_exit_rank=[],
        bad_exit_height=[],
        bad_support_rank=[],
        bad_support_height=[],
        bad_support_profile=[],
        max_delay=0,
        anchors=[],
        replayed=[],
        examples=[],
    )
    seen = set()
    for source, anchor in (
        (1224961663, 4607),
        (7219136416377236271195, 23956240843471),
        (51173735510107, 54194779318049),
    ):
        path = []
        n = source
        for _ in range(10000):
            if n == anchor:
                break
            new, a = step(n)
            path.append((n, a))
            n = new
        require(n == anchor, 'reference anchor reached')
        refs = list(reversed(path))
        root = anchor_node(anchor)
        if args.calibrate_only:
            node = root
            for reference, a in refs:
                node = Node(reference, a, node)
            direct = analyse(source, detail=True)
            require(
                node.mu == direct['mus'][0]
                and node.first_less(node.to.J + 1) == direct['first_rank_drop'],
                'reference path exact rank and drop',
            )
            checker.check(str(source), True)
            continue
        front = [(root, 0, 0)]
        count = 0
        reference_found = False
        for depth in range(1, out['depth'] + 1):
            cand = {}
            ref_n = refs[depth - 1][0] if depth <= len(refs) else None
            for old, Ap, Dp in front:
                rem = old.n % 3
                if not rem:
                    continue
                letters = list(range(1 if rem == 2 else 2, out['max_a'] + 1, 2))
                if ref_n and 3 * ref_n + 1 >= old.n:
                    val = 3 * ref_n + 1
                    a = (val & -val).bit_length() - 1
                    if val >> a == old.n and a not in letters:
                        letters.append(a)
                for a in letters:
                    m = ((old.n << a) - 1) // 3
                    if m <= 1 or m in cand:
                        continue
                    require((3 * m + 1) == old.n << a, 'literal inverse')
                    node = Node(m, a, old)
                    A = Ap + a
                    D = max(Dp, 10 * A - 19 * depth)
                    cand[m] = (node, A, D)
                    out['visited'] += 1
                    count += 1
                    if m == source:
                        reference_found = True
                    if less(old, node) or m in seen:
                        continue
                    seen.add(m)
                    out['nonimmediate'] += 1
                    T = old.J + 1
                    p = node.J + 1
                    require(p <= T and p <= node.depth, 'bad-first exit allowed')
                    y = node.after(p)
                    s = old.support + 1
                    z = node.after(s)
                    first = node.first_less(T)
                    row = dict(
                        m=str(m),
                        anchor=str(anchor),
                        depth=depth,
                        A_anchor=A,
                        deficit=A - node.H,
                        drawdown=D,
                        p=p,
                        T=T,
                        y=str(y.n),
                        s=s,
                        z=str(z.n),
                        first=first,
                        R_bits=node.bits,
                        R_y_bits=y.bits,
                        R_z_bits=z.bits,
                        source_lambda=node.mu,
                        support_lambda=z.mu,
                    )
                    if len(out['examples']) < 12:
                        out['examples'].append(row)
                    if len(out['replayed']) < 5:
                        d = analyse(m, detail=True)
                        require(
                            d['mus'][0] == node.mu
                            and d['T'] == T
                            and d['first_rank_drop'] == first,
                            'independent direct replay',
                        )
                        out['replayed'].append(str(m))
                    if first is None:
                        out['failures'].append(row)
                    else:
                        out['max_delay'] = max(out['max_delay'], first)
                    for key, predicate in (
                        ('bad_exit_rank', not less(y, node)),
                        ('bad_exit_height', y.n >= m),
                        ('bad_support_rank', not less(z, node)),
                        ('bad_support_height', z.n >= m),
                        ('bad_support_profile', z.mu > node.mu),
                    ):
                        if predicate and len(out[key]) < 10:
                            out[key].append(row)
            chosen = []
            used = set()
            if ref_n:
                require(ref_n in cand, ('reference path retained', source, depth))
                chosen.append(cand[ref_n])
                used.add(ref_n)
            live = [v for v in cand.values() if v[0].n % 3]
            for v in sorted(
                live, key=lambda v: (v[2] >= root.mu - 4, abs(v[1] - v[0].H), v[0].n)
            ):
                if v[0].n not in used:
                    chosen.append(v)
                    used.add(v[0].n)
                if len(chosen) >= out['width']:
                    break
            front = chosen
            if depth % 100 == 0 or out['failures']:
                print(
                    'anchor',
                    anchor,
                    'depth',
                    depth,
                    'front',
                    len(front),
                    'visited',
                    out['visited'],
                    'bad-first',
                    out['nonimmediate'],
                    'exitR',
                    len(out['bad_exit_rank']),
                    'supportR',
                    len(out['bad_support_rank']),
                    'exitheight',
                    len(out['bad_exit_height']),
                    'supportheight',
                    len(out['bad_support_height']),
                    'supportprofile',
                    len(out['bad_support_profile']),
                    'max_deficit',
                    max((v[1] - v[0].H for v in front), default=None),
                    flush=True,
                )
            if not front or out['failures']:
                break
        require(reference_found, 'calibration source found')
        out['anchors'].append(
            dict(
                source=str(source),
                anchor=str(anchor),
                visited=count,
                depth=depth,
                calibrated=reference_found,
            )
        )
        if out['failures']:
            break
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'inverse_probe.json').write_text(json.dumps(out, indent=2) + '\n')
    if not args.calibrate_only:
        for key in (
            'bad_exit_rank',
            'bad_support_rank',
            'bad_exit_height',
            'bad_support_height',
            'bad_support_profile',
        ):
            print(key, json.dumps(out[key][:2]), flush=True)
    if not args.calibrate_only:
        checker.check('reference sources retained', len(out['anchors']) == 3)
        checker.check('hard-case calibration', out['nonimmediate'] > 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
