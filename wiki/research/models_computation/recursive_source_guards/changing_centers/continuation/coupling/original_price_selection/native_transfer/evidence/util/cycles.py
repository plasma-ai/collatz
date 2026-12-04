"""Transport through every center cycle reached in a specified finite panel."""

from . import quotient as qs
from .transport import power_trace
from .common import need


def trace(num, k, p3, horizon=20000):
    a = num
    w = k + 23
    t = 0
    b = 0
    seen = {}
    tail = []
    while t <= horizon:
        if w == 0:
            if a in seen:
                pos = seen[a]
                start, odds, _ = tail[pos]
                return dict(
                    status="cycle",
                    clock=start,
                    odds=odds,
                    cycle=[x[2] for x in tail[pos:]],
                    cycle_odds=b - odds,
                )
            seen[a] = len(tail)
            tail.append((t, b, a))
        if a & 1:
            if w:
                a = (a + p3[w - 1]) // 2
                w -= 1
            else:
                a = (3 * a + 1) // 2
            b += 1
        else:
            a //= 2
        t += 1
    return dict(status="incomplete", clock=t, odds=b, denominator=w, num=a)


def scan(j, maxk=32, offsets=range(-16, 2), horizon=512):
    A = 121033243190 + 125524238436 * j
    N = 3 * (A - 2) // 2
    p3 = [3**i for i in range(maxk + 24)]
    nres = (qs.Rmod(j, maxk) - 1) % p3[maxk]
    classes = {}
    witnesses = {}
    incomplete = []
    for k in range(1, maxk + 1):
        for u in range(p3[k].bit_length()):
            rem = 2**u * nres % p3[k]
            for v in offsets:
                num = 2**u * qs.CNUM + (v * p3[k] - rem) * qs.D
                got = trace(num, k, p3)
                if got["status"] != "cycle":
                    incomplete.append(dict(k=k, u=u, v=v, trace=got))
                    continue
                cyc = got["cycle"]
                ell = len(cyc)
                o = got["cycle_odds"]
                key = ",".join(map(str, sorted(cyc)))
                classes[key] = classes.get(key, 0) + 1
                M = N + 36 + u
                need("cycles.py: M >= got['clock']", M >= got["clock"])
                q, r = divmod(M - got["clock"], ell)
                b = got["odds"] + q * o + sum((x & 1 for x in cyc[:r]))
                B = b - k - 23
                constant = cyc[r]
                need(
                    "cycles.py: B >= 0 and N - 1 > ((abs(v) + 3) * 3 ** k).bit_length() + 2",
                    B >= 0 and N - 1 > ((abs(v) + 3) * 3**k).bit_length() + 2,
                )
                row = dict(
                    k=k,
                    u=u,
                    v=v,
                    rem=rem,
                    num=num,
                    landing=got,
                    B=B,
                    constant=constant,
                    drain_clock=M,
                    exponent_difference=B - A,
                )
                if key not in witnesses:
                    witnesses[key] = row
                if 3 * o != 2 * ell:
                    need("cycles.py: abs(A - B) > horizon", abs(A - B) > horizon)
                    if B > 0:
                        need(
                            "cycles.py: min(A, B) > 4 * horizon + abs(constant).bit_length() + 10",
                            min(A, B) > 4 * horizon + abs(constant).bit_length() + 10,
                        )
                    else:
                        need("cycles.py: constant == 0", constant == 0)
                elif abs(A - B) <= horizon:
                    donor = power_trace(B, -constant, horizon)
                    source = power_trace(A, 10, horizon)
                    meeting = next(
                        (
                            t
                            for t in range(horizon + 1)
                            if A + source[t][0] == B + donor[t][0]
                            and source[t][1] == donor[t][1]
                        ),
                        None,
                    )
                    if meeting is not None and "paid_witness" not in row:
                        row["paid_witness"] = meeting
                        if "paid_witness" not in witnesses[key]:
                            witnesses[key] = row
    return dict(
        j=j,
        A=A,
        N=N,
        maxk=maxk,
        offset_min=min(offsets),
        offset_max=max(offsets),
        horizon=horizon,
        classes=classes,
        witnesses=witnesses,
        incomplete=incomplete,
    )
