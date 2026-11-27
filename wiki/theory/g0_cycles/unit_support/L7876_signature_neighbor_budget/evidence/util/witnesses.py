"""Cross-check retained witnesses and the joint-orientation consumer.

No new mathematical premise is used for the literal identities. Counts called
complete continue to depend on L7856's finite Pell reduction, under review.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import comb, prod
from pathlib import Path

from .checks import factor, literal, need, rank, signature_classes, step

ROOT = Path(__file__).resolve().parents[1] / 'output'


def main():
    out = {}
    for name in ('M5', 'M17', 'F13', 'F17', 'P7', 'P7_four', 'P7_full', 'P31', 'P143'):
        data = json.loads((ROOT / (name + '.json')).read_text())
        rs = list(map(Fraction, data['ratios']))
        classes = signature_classes(rs)
        r = rank(list(classes))
        b = len(classes)
        bound = sum(
            comb(b - 2, d) * 2 ** (r - d - 1) for d in range(min(r - 1, b - 2) + 1)
        )
        labels = {}
        accepted = data['accepted']['1'] + data['accepted']['-1']
        for row in accepted:
            h = row['h']
            z = prod((rr**hh for rr, hh in zip(rs, h)), start=Fraction(1))
            need(abs(z.numerator - z.denominator) == 1, 'unit gap')
            need(
                z.denominator == data['multiplier'] * row['n'],
                'fixed denominator orientation',
            )
            label = []
            for p, e in sorted(factor(4 * z.numerator * z.denominator).items()):
                label.append((p, 1 if e % 2 else 2))
            key = tuple(label)
            need(
                key not in labels or labels[key] == z,
                'no cross-orientation label duplication',
            )
            labels[key] = z
        need(len(accepted) <= bound, 'joint conditional consumer, finite test')
        fn = ROOT / (name + '_both.json')
        if fn.exists():
            closure = json.loads(fn.read_text())
            need(closure['complete'], 'triple closure exhausted')
            need(
                {(row['sign'], row['n']) for row in closure['all_rows']}
                == {
                    (row['sign'] if 'sign' in row else sign, row['n'])
                    for sign in (1, -1)
                    for row in data['accepted'][str(sign)]
                },
                'conditional equality with all-product coset',
            )
        out[name] = dict(
            rank=r,
            signature_classes=b,
            joint_bound=bound,
            positive=len(data['accepted']['1']),
            negative=len(data['accepted']['-1']),
        )
    data = json.loads((ROOT / 'orientation_height.json').read_text())
    witnesses = data['positive_path_search']['witnesses']
    for name in ('opposite_sign', 'below_max', 'new_to_path_below_path_min'):
        w = witnesses[name]
        ns, aa = w['states'], w['exponents']
        need(
            all(
                step(n) == (ns[i + 1] if i + 1 < len(ns) else w['endpoint'], aa[i])
                for i, n in enumerate(ns)
            ),
            'all literal source rows',
        )
        rs = [Fraction(3 * n + 1, 3 * n) for n in ns]
        z = prod((rs[i] for i in w['plus']), start=Fraction(1)) / prod(
            (rs[i] for i in w['minus']), start=Fraction(1)
        )
        row = w['output']
        need(
            z == Fraction(3 * row['n'] + row['sign'], 3 * row['n']),
            'exact witness product',
        )
        S = set().union(
            *(set(factor(r.numerator)) | set(factor(r.denominator)) for r in rs)
        )
        need(
            set(factor(z.numerator)) | set(factor(z.denominator)) <= S,
            'original support',
        )
        following, e = step(row['next'])
        out[name] = dict(
            source_states=ns,
            source_exponents=aa,
            endpoint=w['endpoint'],
            support=sorted(S),
            parents=w['parents'],
            plus=w['plus'],
            minus=w['minus'],
            output=row,
            ratio=str(z),
            following_row=[row['next'], e, following],
            following_new_primes=sorted(set(factor(following)) - S),
        )
    # Backward-period positive-tail witness is genuinely in the basin of 1.
    ns, aa, end = literal(121, length=1000)
    need(end == 1 and ns[-1] == 1, 'finite positive tail reaches trivial period')
    out['tail_121'] = dict(states=ns, exponents=aa, endpoint=end)
    (ROOT / 'witnesses.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        json.dumps(
            {name: row for name, row in out.items() if 'joint_bound' in row}, indent=2
        )
    )
    print('strong descending witness', out['new_to_path_below_path_min'])


if __name__ == '__main__':
    main()
