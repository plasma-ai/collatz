"""Actual fixed-seed continuations and complete recurrent-lag envelopes.

The tail 1 <-> 2 is reached and checked before a complete envelope is used.
The prescribed finite tapes are not treated as infinite ordinary orbits.
"""

from .readout import step, depth, order


def full_depth_envelope(values):
    if not values[-1] in (1, 2):
        raise ValueError('exact evidence obligation failed')
    envelope = [0] * len(values)
    envelope[-1] = 3 if values[-1] == 1 else 1
    for t in range(len(values) - 2, -1, -1):
        envelope[t] = max(3 * depth(values[t]), envelope[t + 1] - 2)
    return envelope


def examine(n, tape, bursts):
    X, Y, a, evens = (step(n), (n - 1) // 2, 1, 0)
    xs, ys, lags, es = ([], [], [], [])
    cycle_start = None
    for t in range(100000):
        xs.append(X)
        ys.append(Y)
        lags.append(a)
        es.append(evens)
        if X in (1, 2) and Y in (1, 2) and (cycle_start is None):
            cycle_start = t
        if cycle_start is not None and t >= cycle_start + 12:
            break
        a += (X & 1) - (Y & 1)
        evens += 1 - (Y & 1)
        X, Y = (step(X), step(Y))
    if not cycle_start is not None:
        raise ValueError('Finite cap reached; no complete-tail claim allowed.')
    if not [n & 1] + [x & 1 for x in xs[: len(tape) - 1]] == tape:
        raise ValueError('exact evidence obligation failed')
    if not all((depth(ys[b['t']]) >= b['D'] for b in bursts)):
        raise ValueError('exact evidence obligation failed')
    DY = full_depth_envelope(ys)
    tail_lags = sorted(set(lags[cycle_start:]))
    returns = []
    for A in tail_lags:
        visits = [t for t, a in enumerate(lags) if a == A]
        selected = [visits[0]]
        for t in visits[1:]:
            if es[t] > es[selected[-1]]:
                selected.append(t)
        if not selected[-1] >= cycle_start:
            raise ValueError('exact evidence obligation failed')
        EE = [0] * len(selected)
        EE[-1] = 14
        for i in range(len(selected) - 2, -1, -1):
            ell = selected[i + 1] - selected[i]
            EE[i] = max(7 * ell, EE[i + 1] - 2 * ell)
        if not all((49 * DY[t] <= 48 * E for t, E in zip(selected, EE))):
            raise ValueError('exact evidence obligation failed')
        returns.append(
            dict(
                lag=A,
                first_visit=visits[0],
                last_recorded_visit=visits[-1],
                max_raw_gap=max((q - p for p, q in zip(visits, visits[1:])), default=0),
                max_selected_gap=max((q - p for p, q in zip(selected, selected[1:]))),
                first_complete_E=EE[0],
            )
        )
    initial_order = order(n)
    first_floor = next(
        (t + 1 for t, x in enumerate(xs) if order(x) < initial_order), None
    )
    early_A = [
        dict(
            lag=A,
            visits=sum((a == A for a in lags)),
            last_visit=max((t for t, a in enumerate(lags) if a == A), default=None),
            cofinal=A in tail_lags,
        )
        for A in (0, 1)
    ]
    return dict(
        bits=n.bit_length(),
        checked_forced_bursts=len(bursts),
        cycle_start=cycle_start,
        first_forward_floor=first_floor,
        lag_range=[min(lags), max(lags)],
        lag_at_first_floor=lags[first_floor - 1],
        depth_max=[max(map(depth, xs)), max(map(depth, ys))],
        early_lags=early_A,
        recurrent_lags=returns,
    )


def native_return_checks(q, c):
    count = 0
    for n in range(3, 501, 2):
        X = (q * n + c) // 2
        Y = (n - 1) // 2
        a, odds, evens = (1, 0, 0)
        last = {}
        for t in range(120):
            difference = abs(Y - X)
            if a in last:
                p, old_diff, old_o, old_e = last[a]
                if old_diff:
                    s, e = (odds - old_o, evens - old_e)
                    lhs, rhs = (2**s * difference, q**s * old_diff)
                    if not (lhs < rhs if e else lhs == rhs):
                        raise ValueError('exact evidence obligation failed')
                    count += 1
            last[a] = (t, difference, odds, evens)
            a += (X & 1) - (Y & 1)
            odds += Y & 1
            evens += 1 - (Y & 1)
            X = (q * X + c) // 2 if X & 1 else X // 2
            Y = (q * Y + c) // 2 if Y & 1 else Y // 2
    return dict(q=q, c=c, equal_lag_return_checks=count)
