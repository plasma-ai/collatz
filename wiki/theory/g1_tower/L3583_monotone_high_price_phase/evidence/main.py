"""Verify L3583's exact pd witnesses and exhaustive high-price maxima.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3583_monotone_high_price_phase/evidence/main.py

Python integer and Fraction arithmetic; depends only on the repository's
Checker and the local arithmetic helper. Full mode checks both retained
witnesses and the rejected non-pd control. --quick omits the large-loss
witness but retains the monotonicity refutation. Neither mode proves
low-price finiteness, an asymptotic family, or any H1 exclusion. Runtime is
documented on the evidence page. No output files are written.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util.arithmetic import construct, energy, high_exact, pd_certificate, step, v2

from tools import Checker, evidence_parser


def main() -> int:
    """Replay every retained certificate in the selected coverage mode."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    data_path = Path(__file__).resolve().parent / 'assets' / 'witnesses.json'
    data = json.loads(data_path.read_text())
    checker.check(
        'complete retained input set',
        set(data) == {'renewal', 'large_loss', 'non_pd_control'},
    )
    checker.check('pd growth certificate', 3**5 < 2**8)
    checker.check('high-price tail certificate', 3**200 < 2**317)
    checker.check(
        'window convention agrees with direct runs: z<4096, s=1,2,4,8',
        all(
            energy(z, s) == sum(max(0, len(run) - s) for run in bin(z)[2:].split('0'))
            for z in range(4096)
            for s in (1, 2, 4, 8)
        ),
    )
    checker.check(
        'subtraction bound: 0<=b<=z<128, s=1,2,4,8',
        all(
            energy(z - b, s) >= energy(z, s) - b.bit_length() - 1
            for z in range(128)
            for b in range(z + 1)
            for s in (1, 2, 4, 8)
        ),
    )
    names = ('renewal',) if args.quick else ('renewal', 'large_loss')
    for name in names:
        spec = data[name]
        h, length = spec['h'], spec['length']
        d, d0 = spec['depth'], spec['incoming_depth']
        banks = construct(h, length, d, d0)
        gap = banks['gap']
        m, x, n = banks['m'], banks['x'], banks['n']
        source, target = banks['source'], banks['target']
        checker.check(
            f'{name}: gap and exact endpoint depths',
            gap == spec['gap'] and v2(n + 1) == d0 and v2(x + 1) == d,
        )
        checker.check(
            f'{name}: largest odd CRT representative',
            m <= banks['q'] < m + 2 * banks['modulus']
            and m % banks['modulus'] == banks['residue'],
        )
        offset = (1 << length) - 3**h * m
        checker.check(
            f'{name}: bounded positive pole offset', 0 < offset < 2 * 3 ** (h + d0)
        )
        checker.check(
            f'{name}: exact positive stretch law',
            (m << (gap + d)) == source + (1 << gap) - 1,
        )
        state = n
        prefix_depths = []
        prefix_parities = []
        for _ in range(d0 + gap):
            prefix_depths.append(v2(state + 1))
            prefix_parities.append(state % 2)
            state = step(state)
        prefix_depths.append(v2(state + 1))
        checker.check(
            f'{name}: original integer prefix is exact',
            state == x and prefix_parities == [1] * d0 + [0] * gap,
        )
        state = x
        run_parities = []
        for _ in range(d):
            run_parities.append(state % 2)
            state = step(state)
        checker.check(
            f'{name}: next exit is exact',
            state == target - 1 and run_parities == [1] * d and state % 2 == 0,
        )
        certificate = pd_certificate(x)
        checker.check(f'{name}: target is globally pd', certificate['pd'] is True)
        checker.check(
            f'{name}: exact tail and maximum score',
            certificate.get('steps') == spec['pd_steps']
            and certificate.get('max_later_score') == spec['max_later_score']
            and certificate.get('method') == 'exact prefix and 1,2 tail',
        )
        # The certified future maximum at x permits an exact backwards scan
        # of all pd points in the reconstructed original prefix.
        future_max = 3 * d - 2 * (d0 + gap)
        pd_positions = []
        for time in range(len(prefix_depths) - 1, -1, -1):
            score = 3 * prefix_depths[time] - 2 * time
            if score >= future_max:
                pd_positions.append(time)
            future_max = max(future_max, score)
        minimum = min(prefix_depths[t] for t in pd_positions)
        checker.check(
            f'{name}: both anchors and no intervening even pd point',
            0 in pd_positions
            and d0 + gap in pd_positions
            and all(t < d0 or t == d0 + gap for t in pd_positions),
        )
        checker.check(
            f'{name}: every pd depth through target exceeds eight',
            minimum == spec['minimum_pd_depth'] and minimum > 8,
        )
        checker.check(f'{name}: exit mass exceeds two fifths', 5 * d > 2 * (gap + d))
        values = {}
        for bank_name in ('m', 'source', 'target'):
            bank = banks[bank_name]
            exact = high_exact(bank, 8)
            values[bank_name] = exact
            checker.check(
                f'{name}: {bank_name} exhaustive maximum, least phase, and tail',
                list(exact) == spec['high'][bank_name],
            )
        a = spec['low_candidate']
        low_candidate = 100 * energy(3**a * target - 1, 8) - a
        residual = Fraction(low_candidate - d - values['m'][0], 100)
        source_phase, target_phase = values['source'][1], values['target'][1]
        linear = residual + Fraction(8 * (target_phase - source_phase), 5)
        checker.check(
            f'{name}: signed residual lower bound',
            residual == Fraction(spec['residual_lower']),
        )
        checker.check(
            f'{name}: linear phase residual lower bound',
            linear == Fraction(spec['linear_residual_lower']),
        )
        if name == 'renewal':
            triangular = residual + Fraction(
                4
                * (
                    target_phase * (target_phase + 1)
                    - source_phase * (source_phase + 1)
                ),
                5,
            )
            checker.check(
                'renewal: monotonicity is false',
                source_phase == 0 and target_phase == 128,
            )
            checker.check(
                'renewal: triangular correction lower bound',
                triangular == Fraction(spec['triangular_residual_lower']),
            )
            checker.check(
                'renewal: both tested local correction bounds fail',
                linear > 10 and triangular > 10,
            )
        else:
            checker.check(
                'large loss: local R<=N/25 fails', residual > Fraction(gap + d, 25)
            )
        print(
            json.dumps(
                {
                    'witness': name,
                    'pd_certificate': certificate,
                    'minimum_pd_depth': minimum,
                    'high': values,
                    'residual_lower': str(residual),
                    'linear_residual_lower': str(linear),
                },
                sort_keys=True,
            )
        )

    spec = data['non_pd_control']
    control = construct(
        spec['h'], spec['length'], spec['depth'], spec['incoming_depth']
    )
    certificate = pd_certificate(control['x'])
    checker.check(
        'negative control is rejected with exact later depth',
        certificate['pd'] is False
        and certificate.get('witness_t') == spec['witness_t']
        and certificate.get('witness_depth') == spec['witness_depth'],
    )
    print(
        'Coverage: monotonicity witness and non-pd control'
        + ('' if args.quick else ', plus large-loss witness')
        + '; no low-price supremum certified.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
