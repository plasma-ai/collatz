"""Exact finite-precision inverse-spine contraction cover, no random branches.

A cylinder U=r mod 3^k carries W=w+g*z, U=r+3^k*z, and the
leading real multiplier 2^a*3^s.  All valuations before the first
contraction are resolved on that cylinder.  The last valuation need only
exceed its exact contraction threshold.  Precision K means k<=K at all
steps.  Any successful path then has 2^a<3^K, so a is bounded exactly.
This computes a finite cover, not membership in the infinite exceptional set.
"""


def v3(x):
    if x == 0:
        return 1000000000
    n = 0
    while x % 3 == 0:
        n += 1
        x //= 3
    return n


def cover(D, K):
    modulus = 3**K
    amax = modulus.bit_length() - 1
    ceil3 = []
    for a in range(amax + 1):
        j, p = (0, 1)
        while p <= 2**a:
            j, p = (j + 1, p * 3)
        ceil3.append(j)
    covered = bytearray(modulus)
    witnesses = []
    visited = 0
    stack = [(r, 1, r, 3, 0, 0, D, ()) for r in (1, 2)]

    def mark(r, k, path):
        M = 3**k
        count = (modulus - 1 - r) // M + 1
        covered[r::M] = b"\x01" * count
        witnesses.append((r, k, path))

    while stack:
        r, k, w, g, a, s, E, path = stack.pop()
        visited += 1
        if not (w % 3 and g % 3 == 0):
            raise RuntimeError("w % 3 and g % 3 == 0")
        if not g == 2**a * 3 ** (s + k):
            raise RuntimeError("g == 2 ** a * 3 ** (s + k)")
        if E == 0 and w % 3 == 1:
            continue
        M = 3**k
        if all(covered[r::M]):
            continue
        if a >= amax:
            continue
        for h in range(1, E + 1):
            da = E - h + 1
            if a + da <= amax:
                f = 2**da * 3**h
                stack.append(
                    (r, k, f * w - 1, f * g, a + da, s + h, 0, path + ((h, 0),))
                )
        da = E + 1
        aa = a + da
        if aa > amax:
            continue
        f = 2**da
        R, G = (f * w - 1, f * g)
        e, v = (v3(G), v3(R))
        bpay = s + ceil3[aa]
        if not bpay >= 1:
            raise RuntimeError("bpay >= 1")
        if v < e:
            if v >= bpay:
                mark(r, k, path + ((0, f">={bpay}"),))
            else:
                stack.append(
                    (r, k, R // 3**v, G // 3**v, aa, s - v, v, path + ((0, v),))
                )
            continue
        RR, GG = (R // 3**e, G // 3**e)
        if bpay <= e:
            mark(r, k, path + ((0, f">={bpay}"),))
            continue
        t = bpay - e
        if k + t <= K:
            m = 3**t
            z = -RR * pow(GG, -1, m) % m
            mark(r + M * z, k + t, path + ((0, f">={bpay}"),))
        for b in range(e, bpay):
            t = b - e + 1
            if k + t > K:
                break
            m = 3**t
            inv = pow(GG, -1, m)
            for digit in (1, 2):
                z = (digit * 3 ** (b - e) - RR) * inv % m
                ww, gg = ((R + G * z) // 3**b, G * m // 3**b)
                stack.append((r + M * z, k + t, ww, gg, aa, s - b, b, path + ((0, b),)))
    if covered[1]:
        raise RuntimeError("Core one cannot have a strict-leading inverse contraction")
    checked = 0
    for r, k, path in witnesses:
        m = 3**k
        U = r if r % 2 else r + m
        if U <= 1:
            U += 2 * m
        for u in (U, U + 2 * m):
            W, E = (u, D)
            for h, b in path:
                R = 2 ** (E - h + 1) * 3**h * W - 1
                vv = v3(R)
                if isinstance(b, int):
                    if not vv == b:
                        raise RuntimeError("vv == b")
                elif not vv >= int(b[2:]):
                    raise RuntimeError("vv >= int(b[2:])")
                W, E = (R // 3**vv, vv)
            if not 0 < W < u:
                raise RuntimeError("0 < W < u")
            checked += 1
    return {
        "D": D,
        "K": K,
        "amax": amax,
        "covered": sum(covered),
        "units": 2 * 3 ** (K - 1),
        "survivor_units": 2 * 3 ** (K - 1) - sum(covered),
        "nodes": visited,
        "cylinders": len(witnesses),
        "replays": checked,
        "witnesses": witnesses,
    }
