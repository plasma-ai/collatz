"""Test L3598's local selector against exact source guards and prefix costs.

The finite positive trajectories are controls, not H1 realizations. The
Thue word realizes the structural conclusions only, not the integer premise.
"""

from checks import require
from math import gcd, log2
from source import kernel, conv, orbit_source, pair_record, v2, source_rule


def vp3(x):
    require(x, 'x')
    e = 0
    while x % 3 == 0:
        x //= 3
        e += 1
    return e


def trajectory(seed):
    xs = [seed]
    while xs[-1] != 1:
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
    xs.extend([2, 1])
    return xs


def selector_rows(seed):
    xs = trajectory(seed)
    depths = [v2(x + 1) for x in xs]
    score = [3 * d - 2 * t for t, d in enumerate(depths)]
    pd = [False] * len(xs)
    best = -(10**9)
    for t in range(len(xs) - 1, -1, -1):
        best = max(best, score[t])
        pd[t] = score[t] == best
    anchors = []
    t = 0
    while t < len(xs) - 2:
        if pd[t] and xs[t] % 2:
            anchors.append(t)
            t += depths[t]
        else:
            t += 1
    o = e = 0
    prefix = []
    for x in xs:
        prefix.append((o, e))
        if x % 2:
            o += 1
        else:
            e += 1
    out = []
    for i in range(len(anchors) - 1):
        s, t = (anchors[i], anchors[i + 1])
        d, dn = (depths[s], depths[t])
        G = t - s - d
        A = 0
        oGap = 0
        for k, x in enumerate(xs[s + d : t]):
            if x % 2:
                A *= 3
                oGap += 1
            else:
                A += 2**k
        require(A > 0 and A % 2, 'A > 0 and A % 2')
        Di = d + oGap
        Ki = G + dn
        local = (xs[s] + 1) // 2**d
        nxt = (xs[t] + 1) // 2**dn
        require(
            3**Di * local + A == 2**Ki * nxt, '3 ** Di * local + A == 2 ** Ki * nxt'
        )
        N = t + dn - anchors[0] - depths[anchors[0]]
        length = d + Ki
        good = 32 * (Di - vp3(A)) > d
        if not (good and d >= 3 and (length < N // 2)):
            continue
        o, e = prefix[s]
        for D in [4, 8, 12]:
            L = 19 * D // 10 + 1
            count = L + 2 * D + 120
            phi = orbit_source(xs[s], count + d)[d:]
            source_rule(phi)
            whole = orbit_source(seed, count + o + d)
            Fpre = whole[: o + 1]
            for k in range(o + d + min(count, 60)):
                require(
                    whole[k]
                    == (Fpre[k] if k < len(Fpre) else 0)
                    + (2**e * phi[k - o - d] if k >= o + d else 0),
                    'whole[k] == (Fpre[k] if k < len(Fpre) else 0) + (2 ** e * phi[k - o - d] if k >= o + d else 0)',
                )
            rows, w = kernel(phi, D, L)
            chars = []
            images = []
            for B in rows:
                Ap = conv(B, phi, D + 1)
                a = sum((x * y for x, y in zip(Ap, w)))
                b = sum((x * y for x, y in zip(B, w)))
                images.append((a, b))
                if Ap[D] % 3 == 0:
                    continue
                loc = pair_record(B, phi, D, L, d)
                full = pair_record(B, phi, D, L, d, (o, e, d, Fpre, seed + 1))
                g0 = gcd(a, b)
                guv = int(full['gcd'])
                require(
                    g0 >> v2(g0) == guv >> v2(guv),
                    'no new odd content in the original prefix',
                )
                require(full['original_value'] != '0', "full['original_value'] != '0'")
                require(
                    full['paid_margin'] <= log2(seed + 1) + 1e-07,
                    "full['paid_margin'] <= log2(seed + 1) + 1e-07",
                )
                chars.append(
                    dict(
                        local_margin=loc['paid_margin'],
                        original_margin=full['paid_margin'],
                        plain_local_margin=loc['paid_margin'] - loc['V'] + L - v2(g0),
                        plain_original_margin=full['paid_margin']
                        - full['V']
                        + L
                        + o
                        + e
                        + d
                        - v2(guv),
                        loss=loc['paid_margin'] - full['paid_margin'],
                        original_value=full['original_value'],
                        odd_content_unchanged=True,
                    )
                )
            rank = 0
            nz = [x for x in images if x != (0, 0)]
            if nz:
                rank = 1 + int(any((nz[0][0] * b - nz[0][1] * a for a, b in nz)))
            out.append(
                dict(
                    seed=seed,
                    time=s,
                    state=xs[s],
                    depth=d,
                    next_depth=dn,
                    G=G,
                    Di=Di,
                    Ki=Ki,
                    phase_drop=Di - vp3(A),
                    local_length=length,
                    terminal_clock=N,
                    short_ratio=length / N,
                    D=D,
                    L=L,
                    contact_within_selected_row=L <= oGap + dn,
                    image_rank=rank,
                    source_rank=len(rows),
                    character_rows=chars,
                    prefix_odd=o,
                    prefix_even=e,
                )
            )
    return out


def thue():
    n = 256
    ds = [1 + j + j.bit_count() % 2 for j in range(n + 1)]
    N = 0
    out = []
    for j in range(n):
        N += 1 + ds[j + 1]
        require(ds[j] > ds[j] / 32, 'ds[j] > ds[j] / 32')
        if j >= 4:
            require(
                any((ds[k + 1] - ds[k] == 2 for k in range(j - 4, j))),
                'no long exact fixed-phase ramp',
            )
        if j in [31, 63, 127, 255]:
            out.append(
                dict(
                    index=j,
                    depth=ds[j],
                    local_length=ds[j] + 1 + ds[j + 1],
                    N=N,
                    short_ratio=(ds[j] + 1 + ds[j + 1]) / N,
                    good=True,
                )
            )
    return out
