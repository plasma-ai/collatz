"""Exact retained plateau and compressed-height witnesses."""

from pathlib import Path
import json


def run_checks(checker):
    assets = Path(__file__).resolve().parents[1] / 'assets'

    def require(condition, label):
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    def v2(n):
        require(n > 0, 'finite witness valuation input is positive')
        return (n & -n).bit_length() - 1

    rows = json.loads((assets / 'literal_plateaus.json').read_text())
    require(
        set(rows) == {'one_return', 'two_returns'}, 'both plateau witnesses retained'
    )
    for label, row in rows.items():
        n = original = int(row['source'])
        A, C, t = 1, 0, 0
        states, sources = [n], []
        for h in row['word']:
            require(h in (3, 4), 'plateau word uses the bounded alphabet')
            for bit in [1, 1, 0] + [1] * h + [0]:
                require(n % 2 == bit, 'plateau follows the literal positive parity')
                n = (3 * n + 1) // 2 if bit else n // 2
                require(n >= original, 'plateau stays above its original source')
            require(
                n % 8 == 3 and ((n + 1) // 4) % 3 != 0,
                'plateau boundary has stated layer and unit',
            )
            C = 3 ** (h + 2) * C + (13 * 3**h - 2 ** (h + 3)) * 2**t
            A *= 3 ** (h + 2)
            t += h + 4
            M = 2 ** (t + 3)
            r = ((3 * 2**t - C) * pow(A, -1, M)) % M
            if r % 3 == 2:
                r += M
            require(0 < r <= original, 'least source belongs to nested prefix cylinder')
            sources.append(r)
            states.append(n)
        require(
            sources == [int(x) for x in row['least_sources']],
            f'{label}: all least sources reproduce',
        )
        require(
            states == [int(x) for x in row['actual_return_states']],
            f'{label}: complete return states reproduce',
        )
        required_streak = 1 if label == 'one_return' else 2
        require(
            row['streak'] == required_streak, f'{label}: exact tested plateau length'
        )
        require(
            len(set(sources[-required_streak - 1 :])) == 1,
            f'{label}: required extensions are unpaid',
        )

    data = json.loads((assets / 'height_witness.json').read_text())
    ell, h, q = int(data['ell']), int(data['h']), int(data['q'])
    require(
        h == 3 + 36 * ell and ell >= 0,
        'compressed source has the required exponent class',
    )
    require(q == 220, 'counterexample tests the declared odd-run length')
    require(
        (680 * pow(2, h, 27) - 13) % 27 == 0,
        'huge source is integral and divisible by three',
    )
    require((85 * pow(3, h, 16) - 1) % 16 == 6, 'huge source returns to layer two')
    require(
        (5 * pow(3, h + 2, 2 ** (q + 5)) + 1) % 2 ** (q + 5) == 2 ** (q + 4),
        'huge source has exactly q subsequent odd steps',
    )
    require(
        9 * 2 ** (q + 4) > 680 * (h + q + 5),
        'strict cancelled integer inequality refutes the rebate',
    )

    for h in (3, 39, 75, 111):
        source = n = (680 * 2**h - 13) // 9
        require(
            n % 8 == 3 and n % 3 == 0, 'calibration source passes original constraints'
        )
        q = v2(5 * 3 ** (h + 2) + 1) - 4
        odd_count = 0
        for bit in [1, 1, 0] + [1] * h + [0] + [1, 1, 0] + [1] * q:
            require(n % 2 == bit, 'calibration follows every literal step')
            n = (3 * n + 1) // 2 if bit else n // 2
            odd_count += bit
            require(n >= source, 'calibration never descends below its source')
        require(odd_count == h + q + 4, 'calibration has the asserted odd count')
    return {'plateau_witnesses': len(rows), 'height_witness_q': int(data['q'])}
