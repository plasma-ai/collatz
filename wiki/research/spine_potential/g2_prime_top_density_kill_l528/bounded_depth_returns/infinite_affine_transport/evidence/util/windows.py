"""Exact paid common-window certificates and their failed repair controls.

Named integers and words are the retained inputs. Full depth envelopes come
from complete ordinary cycles using carry.orbit; no finite-tail truncation
is accepted. Large lifted pairs are replayed only for their stated prefix.
"""

from __future__ import annotations

from fractions import Fraction as F

from .carry import pair_rows, require, step, v2
from .shadows import MACROS, R, lift


def ratio(row):
    return F(3) ** row['k'] * F(row['y'] + 1, row['x'] + 1)


def window(rows, t, s, bound, original):
    row = rows[t]
    require(row['x'] != row['y'], 'window must be nonmerged')
    length = v2(row['x'] - row['y'])
    require(0 <= s < length, 'terminal clock lies inside the common window')
    require(
        all(rows[t + j]['x'] % 2 == rows[t + j]['y'] % 2 for j in range(length)),
        'all literal common parities',
    )
    require(
        rows[t + length]['x'] % 2 != rows[t + length]['y'] % 2,
        'first unmatched parity is at the exact valuation',
    )
    terminal = rows[t + s]['y']
    require(terminal % 2 == 0, 'the endpoint closes actual odd runs')
    require(
        (terminal + 1) ** 3 <= 2 ** (bound + 2 * s), 'terminal height pays the tail'
    )
    require(row['Dx'] <= bound and row['Dy'] <= bound, 'complete full envelopes')
    require(
        min(r['x'] for r in rows[: t + s + 1]) >= original,
        'the entire certificate retains its own original floor',
    )
    require(ratio(row) <= 2, 'the selected amplitude budget')
    return dict(
        clock=t,
        offset=s,
        x=row['x'],
        y=row['y'],
        k=row['k'],
        R=str(row['R']),
        agreement=length,
        terminal=terminal,
        Dx=row['Dx'],
        Dy=row['Dy'],
        ratio=str(ratio(row)),
    )


def paid_windows(checker):
    rows = pair_rows(37531, 37530)
    first = window(rows, 17, 11, 9, 37531)
    checker.check(
        'renewed twelve-bit paid window beyond the original sixteen bits',
        (
            first['x'],
            first['y'],
            first['k'],
            first['R'],
            first['agreement'],
            first['terminal'],
            first['Dx'],
            first['Dy'],
            first['ratio'],
        )
        == (456536, 1880, 5, '547', 12, 674, 0, 0, '152361/152179')
        and (37531).bit_length() == 16
        and next(r['t'] for r in rows if r['x'] < 37531) == 31,
    )
    second_rows = pair_rows(559, 558)
    second = window(second_rows, 11, 4, 9, 559)
    checker.check(
        'smaller same-payment window beyond ten original bits',
        (
            second['x'],
            second['y'],
            second['k'],
            second['R'],
            second['agreement'],
            second['terminal'],
            second['ratio'],
        )
        == (1795, 67, 3, '41', 6, 38, '459/449')
        and next(r['t'] for r in second_rows if r['x'] < 559) == 16,
    )
    counter = pair_rows(703, 702)
    early = window(counter, 48, 1, 9, 703)
    last = window(counter, 53, 0, 9, 703)
    checker.check(
        'successful fixed budget leaves before recurrence or descent',
        early['ratio'] == '5103/4639'
        and last['ratio'] == '19683/11743'
        and ratio(counter[54]) == F(39366, 17615)
        and counter[54]['x'] == 17614
        and all(ratio(counter[t]) > 2 for t in range(54, 81))
        and next(r['t'] for r in counter if r['x'] < 703) == 81,
    )
    poles = []
    for n, m, t, k, length, bound in [
        (2**29 - 5, 2**29 - 6, 41, -7, 4, 9),
        (2**29 - 5, 2**29 - 7, 30, 2, 5, 6),
    ]:
        full = pair_rows(n, m)
        row = full[t]
        require(row['k'] == k and row['R'] == 1, 'the exact paid unit carry')
        require(row['Dx'] == row['Dy'] == bound, 'actual pole envelopes')
        require(v2(row['x'] - row['y']) == length, 'actual pole agreement')
        expected = v2(row['y'] + 1) + (1 if k % 2 else 2 + v2(k))
        require(expected == length, 'unit-pole valuation formula')
        trials = []
        for s in range(length):
            require(
                full[t + s]['x'] % 2 == full[t + s]['y'] % 2,
                'pole window literal parity',
            )
            yy = full[t + s]['y']
            if yy % 2 == 0:
                success = (yy + 1) ** 3 <= 2 ** (bound + 2 * s)
                require(
                    not success, 'unit carry alone must fail the proposed certificate'
                )
                trials.append((s, yy))
        require(trials, 'the failure includes actual even endpoints')
        poles.append(
            dict(
                n=n,
                m=m,
                clock=t,
                level=k,
                agreement=length,
                bound=bound,
                even_endpoints=trials,
            )
        )
    checker.check(
        'adjacent unit-pole failed endpoint is retained exactly',
        poles[0]['even_endpoints'] == [(3, 4580524758860)],
    )
    return dict(
        primary=first, smaller=second, noninvariant=[early, last], failed_poles=poles
    )


def priced_growth(checker):
    word = tuple(map(int, '001011010011'))
    parameter = lift(word)
    n = (36 * parameter - 251) // R
    require(n == 75124462347309904618683559, 'fixed priced original')
    rows = pair_rows(n, n - 1)
    bits = [bit for digit in word for bit in MACROS[digit]]
    require([row['x'] % 2 for row in rows[:84]] == bits, 'twelve literal macros')
    require(min(row['x'] for row in rows[:85]) >= n, 'macro original floor')
    state = rows[84]
    checker.check(
        'relative-growth witness retains its exact state and parity debt',
        (state['x'], state['y'], state['k'])
        == (164640631895868593233064208955, 799648970894884, 30)
        and ratio(state)
        == F(164640631895868901106049970365, 164640631895868593233064208956)
        and abs(state['x'] - state['y']) % 2 == 1
        and (state['y'] + 1) ** 2 <= 24**2 * abs(state['x'] - state['y'])
        and 3**30 < 2**49,
    )
    descent = next(row['t'] for row in rows if row['x'] < n)
    require(descent == 140, 'first original descent on the unchanged source')
    certs, windows = [], []
    for t, row in enumerate(rows[:descent]):
        require(ratio(row) <= 2, 'entire pre-descent amplitude control')
        if row['x'] == row['y'] or row['Dx'] > 9:
            continue
        length = v2(row['x'] - row['y'])
        if t >= 84:
            windows.append((length, t))
        for s in range(length):
            yy = rows[t + s]['y']
            if yy % 2 == 0 and (yy + 1) ** 3 <= 2 ** (9 + 2 * s):
                certs.append((t, s))
    checker.check(
        'relative growth does not automatically repay dyadic precision',
        not certs
        and max(windows) == (7, 123)
        and max(row['k'] for row in rows[:descent]) == 32,
    )
    t = 123
    row = rows[t]
    qx = sum(row['x'] % 2 for row in rows[:t])
    qy = sum(row['y'] % 2 for row in rows[:t])
    diff, coefficient = row['x'] - row['y'], 3**qx - 3**qy
    debt = v2(coefficient)
    require(
        debt == 3 and v2(diff) == 7 and qx - qy == 30,
        'the fixed-prefix lift has its original level and valuations',
    )
    priced = []
    expected = {
        8: (16, 128, 84),
        12: (16, 128, 84),
        20: (98832, 140, 96),
        40: (128626819600, 160, 117),
        80: (9228762718194016289296, 196, 153),
    }
    for length, expected_row in expected.items():
        modulus = 2 ** (length - debt)
        z = (-diff // 2**debt * pow(coefficient // 2**debt, -1, modulus)) % modulus
        nn = n + 2**t * z
        x, y = nn, nn - 1
        for j in range(t):
            require(
                (x % 2, y % 2) == (rows[j]['x'] % 2, rows[j]['y'] % 2),
                'fixed prefix of both newly paid originals',
            )
            require(x >= nn, 'new original floor through the fixed prefix')
            x, y = step(x), step(y)
        require(
            (x, y) == (row['x'] + 3**qx * z, row['y'] + 3**qy * z),
            'fixed-prefix affine states',
        )
        require((x - y) % 2**length == 0, 'the purchased precision')
        require(
            F(3) ** 30 * F(y + 1, x + 1) <= 2 and x >= nn,
            'amplitude and new original floor at entry',
        )
        require(
            (z, nn.bit_length(), y.bit_length()) == expected_row,
            'the full stated lift price',
        )
        first_loss, valid = None, []
        for s in range(length):
            require(x % 2 == y % 2, 'purchased window literal parity')
            if x < nn and first_loss is None:
                first_loss = s
            if first_loss is None and y % 2 == 0 and (y + 1) ** 3 <= 2 ** (9 + 2 * s):
                valid.append(s)
            x, y = step(x), step(y)
        require(
            first_loss == 6 and not valid, 'new price defeats every purchased window'
        )
        priced.append(
            dict(
                requested=length,
                z=z,
                original_bits=expected_row[1],
                output_bits=expected_row[2],
                first_floor_loss=first_loss,
            )
        )
    checker.check(
        'five precision lifts all lose their own floor before payment',
        len(priced) == 5 and all(r['first_floor_loss'] == 6 for r in priced),
    )
    return dict(
        word=''.join(map(str, word)),
        n=n,
        clock=84,
        x=state['x'],
        y=state['y'],
        k=state['k'],
        ratio=str(ratio(state)),
        first_descent=descent,
        longest_later_window=max(windows),
        precision_lifts=priced,
    )


def controls(checker):
    for length in range(4, 41):
        n, m = 3 * 2**length + 3, 2 * 2**length + 3
        x, y, first_descent = n, m, None
        for t in range(length + 1):
            if x < n and first_descent is None:
                first_descent = t
            require((x % 2 == y % 2) == (t < length), 'vertical exact agreement cost')
            x, y = step(x), step(y)
        require(first_descent == 4, 'vertical payment fails its original floor')
    for a in range(1, 20):
        x, y = 16 * a + 3, 16 * a + 2
        for e, delta in zip((1, 1, 0, 0), (0, 1, 0, 1)):
            require((x % 2, y % 2) == (e, delta), 'gauge-one merger cylinder')
            x, y = step(x), step(y)
        require(x == y, 'the adjacent iid cylinder really merges')
    signed = (5, 7, 10)
    require(tuple(step(x, 3, -1) for x in signed) == (7, 10, 5), 'native signed cycle')
    require(F(2**3, 3**2) == F(8, 9), 'signed amplitude has negative rate')
    require(step(1, 5, 1) == 3 and 3 * v2(4) - 2 > 3, 'quinary height counterexample')
    checker.check('vertical, merger, signed-cycle and quinary controls', True)
    return dict(
        vertical_lengths=[4, 40],
        merger_cylinders=19,
        signed_amplitude_factor='8/9',
        quinary_counterexample=[1, 3],
    )


def check_all(checker):
    return dict(
        windows=paid_windows(checker),
        priced_growth=priced_growth(checker),
        controls=controls(checker),
    )
