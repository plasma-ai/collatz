"""Exact finite consecutive-pd relay panels.

Every trace must reach 1 within the declared cap. The complete future
envelope is then reconstructed from the 1,2 cycle, retaining shallow
intervening runs. Comparisons use rational ratios, not floating logs."""

from fractions import Fraction
from util.source_payment import step, v2


def trace(M):
    xs = [M]
    while xs[-1] != 1:
        if len(xs) > 20000:
            raise RuntimeError(('unresolved orbit', M))
        xs.append(step(xs[-1]))
    ds = [v2(x + 1) for x in xs]
    E = [0] * len(xs)
    E[-1] = 3
    for i in range(len(xs) - 2, -1, -1):
        E[i] = max(3 * ds[i], E[i + 1] - 2)
    heads = [
        i
        for i, x in enumerate(xs)
        if x & 1 and E[i] == 3 * ds[i] and (i == 0 or not xs[i - 1] & 1)
    ]
    return (xs, ds, heads)


def run(limit=2**17):
    seen = set()
    saturated_seen = 0
    actual_q_positive = 0
    high_rho_count = 0
    deepening = []
    by_rho = {}
    max_depth = 0
    for M in range(1, limit, 2):
        xs, ds, heads = trace(M)
        for n, np in zip(heads, heads[1:]):
            x = xs[n]
            if x in seen:
                continue
            seen.add(x)
            d, dp = (ds[n], ds[np])
            u = (x + 1) // 2**d
            a = np - n - d
            gap = [z & 1 for z in xs[n + d : np]]
            q = sum(gap)
            rho = sum((b and (k == 0 or not gap[k - 1]) for k, b in enumerate(gap)))
            actual_q_positive += q > 0
            if d < 3 or u**5 > 2 ** (4 * d):
                continue
            saturated_seen += 1
            max_depth = max(max_depth, d)
            row = dict(
                source=M,
                clock=n,
                next_clock=np,
                state=x,
                next_state=xs[np],
                d=d,
                dp=dp,
                u=u,
                gap_length=a,
                q=q,
                rho=rho,
                gap=''.join(map(str, gap)),
            )
            if d >= 5 and dp > d and (u**17 * 2 ** (10 * q) >= 2 ** (17 * d)):
                deepening.append(row)
            if rho < 3:
                continue
            high_rho_count += 1
            e = 4 * q + 4 * dp - d
            ratio = Fraction(2 ** max(e, 0), 2 ** max(-e, 0) * u**5)
            if rho not in by_rho or ratio > by_rho[rho][0]:
                row['excess_ratio'] = str(ratio)
                by_rho[rho] = (ratio, row)
    return dict(
        odd_sources_below=limit,
        unique_pd_head_relays=len(seen),
        positive_q_relays=actual_q_positive,
        saturated_d_ge3=saturated_seen,
        largest_saturated_depth=max_depth,
        saturated_rho_ge3=high_rho_count,
        saturated_deepening_large_q=deepening,
        largest_excess_by_rho={str(k): v[1] for k, v in sorted(by_rho.items())},
    )


def direct_panel(last_d=20):
    tested, eligible = (0, 0)
    by_rho = {}
    counts = {}
    for d in range(3, last_d + 1):
        for u in range(1, 2 ** ((4 * d + 4) // 5) + 1, 2):
            if u**5 > 2 ** (4 * d):
                break
            M = 2**d * u - 1
            tested += 1
            xs, ds, heads = trace(M)
            if len(heads) < 2 or heads[0] != 0:
                continue
            eligible += 1
            np = heads[1]
            dp = ds[np]
            gap = [z & 1 for z in xs[d:np]]
            q = sum(gap)
            rho = sum((b and (k == 0 or not gap[k - 1]) for k, b in enumerate(gap)))
            counts[rho] = counts.get(rho, 0) + 1
            e = 4 * q + 4 * dp - d
            ratio = Fraction(2 ** max(e, 0), 2 ** max(-e, 0) * u**5)
            if rho not in by_rho or ratio > by_rho[rho][0]:
                row = dict(
                    source=M,
                    d=d,
                    u=u,
                    dp=dp,
                    next_clock=np,
                    next_state=xs[np],
                    q=q,
                    rho=rho,
                    gap=''.join(map(str, gap)),
                    excess_ratio=str(ratio),
                )
                by_rho[rho] = (ratio, row)
    return dict(
        depth_range=[3, last_d],
        saturation='u^5 <= 2^(4d)',
        sources_tested=tested,
        pd_initial_heads=eligible,
        counts_by_rho=counts,
        largest_excess_by_rho={str(k): v[1] for k, v in sorted(by_rho.items())},
    )
