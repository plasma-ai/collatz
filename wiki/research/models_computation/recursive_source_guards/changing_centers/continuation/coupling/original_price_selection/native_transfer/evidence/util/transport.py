"""Exact actual-carry updates and transport of nonzero cycle defects."""

import time
from . import quotient as qs
from .common import need


def native(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def power_trace(A, c, horizon):
    x = (pow(3, A, 2**horizon) - c) % 2**horizon
    carry = -c
    odds = 0
    out = []
    for t in range(horizon + 1):
        out.append((odds, carry))
        if t == horizon:
            break
        bit = x & 1
        if bit:
            carry = 3 * carry + 2**t
            odds += 1
        x = native(x) % 2 ** (horizon - t - 1)
    return out


def carry_walk(j, maxk=128):
    p3 = [3**i for i in range(maxk + 24)]
    nres = (qs.Rmod(j, maxk) - 1) % p3[maxk]
    previous = None
    rows = []
    jumps = []
    for k in range(1, maxk + 1):
        u = p3[k].bit_length() - 1
        need("transport.py: 2 ** u < p3[k] < 2 ** (u + 1)", 2**u < p3[k] < 2 ** (u + 1))
        rem = 2**u * nres % p3[k]
        num = 2**u * qs.CNUM - rem * qs.D
        row = dict(k=k, u=u, remainder=rem, **qs.center(num, k, p3))
        if row["status"] == "cycle5":
            row["error"] = row["defect"] - (3 * k - 2 * u)
        if previous is not None:
            h = u - previous["u"]
            cnum = rem - 2**h * previous["remainder"]
            need("transport.py: cnum % p3[k - 1] == 0", cnum % p3[k - 1] == 0)
            d = cnum // p3[k - 1]
            need(
                "transport.py: h in (1, 2) and -(2 ** h - 1) <= d <= 2",
                h in (1, 2) and -(2**h - 1) <= d <= 2,
            )
            row.update(h=h, carry=d)
            oldq = (2 ** previous["u"] * nres - previous["remainder"]) // p3[k - 1]
            newq = (2**u * nres - rem) // p3[k]
            need(
                "transport.py: 3 * newq == 2 ** h * oldq - d",
                3 * newq == 2**h * oldq - d,
            )
            if "error" in previous and "error" in row:
                jumps.append(
                    dict(
                        k=k,
                        h=h,
                        carry=d,
                        old_error=previous["error"],
                        error=row["error"],
                    )
                )
                if h == 1 and d == 1:
                    need(
                        "transport.py: row['error'] == previous['error']",
                        row["error"] == previous["error"],
                    )
        rows.append(row)
        previous = row
    return dict(rows=rows, jumps=jumps)


def scan_bank(j, maxk=128, offsets=range(-256, 2), horizon=512):
    begin = time.monotonic()
    A = 121033243190 + 125524238436 * j
    N = 3 * (A - 2) // 2
    p3 = [3**i for i in range(maxk + 24)]
    nres = (qs.Rmod(j, maxk) - 1) % p3[maxk]
    bank = {}
    counts = {}
    for k in range(1, maxk + 1):
        for u in range(p3[k].bit_length()):
            need("transport.py: 2 ** u < p3[k]", 2**u < p3[k])
            rem = 2**u * nres % p3[k]
            for v in offsets:
                num = 2**u * qs.CNUM + (v * p3[k] - rem) * qs.D
                hit = qs.center(num, k, p3)
                counts[hit["status"]] = counts.get(hit["status"], 0) + 1
                if hit["status"] != "cycle5":
                    continue
                error = hit["defect"] - 3 * k + 2 * u
                if error not in bank:
                    bank[error] = dict(
                        error=error,
                        k=k,
                        u=u,
                        v=v,
                        remainder=rem,
                        num=num,
                        landing=hit,
                        count=0,
                    )
                bank[error]["count"] += 1
    source = power_trace(A, 10, horizon)
    paid = []
    for error, row in sorted(bank.items()):
        d, r = divmod(error, 3)
        c = (10, 7, 5)[r]
        need("transport.py: A + d > 0", A + d > 0)
        landing = row["landing"]
        s0 = landing["clock"]
        b0 = landing["odds"]
        z0 = landing["value"]
        target = N + 36 + row["u"]
        need("transport.py: target >= s0", target >= s0)
        q, rphase = divmod(target - s0, 3)
        z = z0
        b = b0 + 2 * q
        for _ in range(rphase):
            b += z & 1
            z = native(z)
        need(
            "transport.py: z == -c and b - row['k'] - 23 == A + d",
            z == -c and b - row["k"] - 23 == A + d,
        )
        need(
            "transport.py: 2 ** row['u'] < 3 ** row['k']", 2 ** row["u"] < 3 ** row["k"]
        )
        need(
            "transport.py: N - 1 > ((abs(row['v']) + 3) * 3 ** row['k']).bit_length() + 2",
            N - 1 > ((abs(row["v"]) + 3) * 3 ** row["k"]).bit_length() + 2,
        )
        donor = power_trace(A + d, c, horizon)
        meet = next(
            (
                t
                for t in range(horizon + 1)
                if source[t][0] == d + donor[t][0] and source[t][1] == donor[t][1]
            ),
            None,
        )
        row.update(
            d=d, c=c, raw_entrance_clock=target, terminal_exponent=A + d, meet=meet
        )
        if meet is not None:
            qcanon, rcanon = qs.canonical(
                j, row["k"], row["u"], row["v"], row["remainder"], row["num"]
            )
            row.update(
                q=qcanon,
                r=rcanon,
                source_clock=N + 36 + meet,
                head_clock=target + meet - qcanon + rcanon,
            )
            paid.append(row)
    return dict(
        j=j,
        A=A,
        N=N,
        maxk=maxk,
        offset_min=min(offsets),
        offset_max=max(offsets),
        horizon=horizon,
        counts=counts,
        bank=list(bank.values()),
        paid=paid,
        carry_walk=carry_walk(j, maxk),
        seconds=time.monotonic() - begin,
    )
