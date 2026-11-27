"""Targeted tests of residue-balance, CRT moments, and generation repair.

All orbit arithmetic is exact. Moment and residue summaries are diagnostics.
This is not an infinite-source or infinite-horizon certificate.
"""

from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import log2

S = 0.25
PHI = lambda r: (0.5**r + 1.5**r) / 2
R = 3 - 3**0.5
RC = 2 / 3 * R ** log2(3)
C = 1 + R * RC / (1 - RC)


def source(n):
    d, a = (n + 1, 1)
    while d % 3 == 0:
        a *= 2
        d //= 3
    return (a, a / (n + 1) ** 1.25)


def path(n, length, sign=1):
    y, o = (n, 0)
    for _ in range(length):
        if y & 1:
            y = (3 * y + sign) // 2
            o += 1
        else:
            y //= 2
    return (y, Fraction(3**o, 2**length))


def out(name, **values):
    print(json.dumps(dict(test=name, **values)), flush=True)


def crt_tests():
    if not 3**5 < 2**8:
        raise RuntimeError("Failed obligation: 3**5 < 2**8")
    if not 9**8 * 32 < 243 * 7**8:
        raise RuntimeError("Failed obligation: 9**8 * 32 < 243 * 7**8")
    if not 3 * 7**2 > 12**2:
        raise RuntimeError("Failed obligation: 3 * 7**2 > 12**2")
    for k in range(1, 13):
        n0 = 2**k
        j, modulus = (1, 3)
        while modulus <= 2 * n0:
            d = (modulus - 1).bit_length()
            t = max(k - d, 0)
            counts = Counter(
                (n % 2**t for n in range(n0, 2 * n0) if (n + 1) % modulus == 0)
            )
            if not max(counts.values(), default=0) <= 2:
                raise RuntimeError(
                    "Failed obligation: max(counts.values(), default=0) <= 2"
                )
            j += 1
            modulus *= 3
        means = defaultdict(float)
        for n in range(n0, 2 * n0):
            a, _ = source(n)
            y, lam = path(n, k)
            if not n0 * lam <= y < 2 * n0 * lam:
                raise RuntimeError("Failed obligation: n0 * lam <= y < 2 * n0 * lam")
            for beta in [0.25, 0.375, 0.5]:
                means[str(beta)] += a * float(lam) ** beta / n0 / PHI(beta) ** k
            y = n
            prod, haar = (1.0, 1.0)
            for t in range(k):
                beta = (0.5, 0.25, 0.0)[t % 3]
                c = 1.5 if y & 1 else 0.5
                prod *= c**beta
                haar *= PHI(beta)
                y = (3 * y + 1) // 2 if y & 1 else y // 2
            means["variable"] += a * prod / haar / n0
        if not max(means.values()) < C:
            raise RuntimeError("Failed obligation: max(means.values()) < C")
        if k in [4, 8, 12]:
            out("crt_moments", k=k, ratios=dict(means), universal_bound=C)
    out(
        "crt_certificate",
        checked_k_max=12,
        R=R,
        r=RC,
        C=C,
        beta_quarter_resolution_threshold=1 + 4 * log2(PHI(0.5) / PHI(0.25)),
        small_beta_resolution_threshold=log2(3) * 3**0.25 / (1 + 3**0.25),
    )
    if not 3**109 * 50**200 < 91**200:
        raise RuntimeError("Failed obligation: 3**109 * 50**200 < 91**200")
    if not 182000 < 1291 * 141:
        raise RuntimeError("Failed obligation: 182000 < 1291 * 141")
    if not 3**41 < 2**65:
        raise RuntimeError("Failed obligation: 3**41 < 2**65")
    if not 1291**65 * 2**41 < 1000**65 * 3**41:
        raise RuntimeError("Failed obligation: 1291**65 * 2**41 < 1000**65 * 3**41")
    if not 141**2 < 8 * 50**2:
        raise RuntimeError("Failed obligation: 141**2 < 8 * 50**2")
    if not 3**100 < 2**159:
        raise RuntimeError("Failed obligation: 3**100 < 2**159")
    if not 3**11 * 1000**20 > 1829**20:
        raise RuntimeError("Failed obligation: 3**11 * 1000**20 > 1829**20")
    if not 2829**2 > 8 * 1000**2:
        raise RuntimeError("Failed obligation: 2829**2 > 8 * 1000**2")
    gamma = 109 / 200
    rgamma = 2 * 3**gamma / (1 + 3**gamma)
    out(
        "enhanced_moment_certificate",
        beta=59 / 200,
        gamma=gamma,
        divisor_ratio=2 / 3 * rgamma ** log2(3),
        source_band_ratio=(1 + 3**gamma) / (2 * 2**0.5),
        two_window_exponent=log2(1.5) / 2,
    )


def image_test(k, sign):
    n0 = 2**k
    images, mass = (defaultdict(float), 0.0)
    for n in range(n0, 2 * n0):
        _, v = source(n)
        y, lam = path(n, k, sign)
        w = v * float(lam) ** S
        images[y] += w
        mass += w
    result = []
    for bits in sorted(set([2, 4, 8, k])):
        residues = defaultdict(float)
        moment = 0.0
        for y, w in images.items():
            residues[y % 2**bits] += w / mass
            _, lam = path(y, bits, sign)
            moment += w / mass * float(lam) ** S
        tv = sum((abs(residues[a] - 2.0 ** (-bits)) for a in range(2**bits))) / 2
        result.append(dict(bits=bits, tv=tv, moment=moment, haar=PHI(S) ** bits))
    out("initial_image", k=k, sign=sign, results=result)


def lifted_uniform_failure(j=2, length=8):
    """One exact finite positive family; not the fixed original v measure."""
    total_bits = j + length
    sources = []
    for r in range(2**total_bits):
        y = r
        for _ in range(j):
            y = (3 * y + 1) // 2 if y & 1 else y // 2
        if y % 2**length == 2**length - 1:
            sources.append(r + 2**total_bits)
    if not len(sources) == 2**j:
        raise RuntimeError("Failed obligation: len(sources)==2**j")
    if not sorted((n % 2**j for n in sources)) == list(range(2**j)):
        raise RuntimeError(
            "Failed obligation: sorted(n % 2**j for n in sources)==list(range(2**j))"
        )
    if sources != [1705, 2044, 2046, 2047]:
        raise RuntimeError("The retained four-source witness changed")
    endpoints = []
    for n in sources:
        y, q = path(n, j)
        z, r = path(y, length)
        if not y % 2**length == 2**length - 1:
            raise RuntimeError("Failed obligation: y % 2**length == 2**length-1")
        if not r == Fraction(3**length, 2**length):
            raise RuntimeError("Failed obligation: r==Fraction(3**length,2**length)")
        endpoints.append([n, y, str(q), z])
    out(
        "uniform_generation_failure",
        j=j,
        following_length=length,
        sources=endpoints,
        common_next_coefficient=str(Fraction(3**length, 2**length)),
    )
    if not ("1101110" + "1110110")[3:10].count("1") == 6:
        raise RuntimeError(
            "Failed obligation: ('1101110'+'1110110')[3:10].count('1')==6"
        )
    if not ("1110110" + "1101110")[3:10].count("1") == 4:
        raise RuntimeError(
            "Failed obligation: ('1110110'+'1101110')[3:10].count('1')==4"
        )
    out(
        "GE_bin_sliding",
        cross_forward="1110111",
        cross_reverse="0110110",
        coefficients=["729/128", "81/128"],
    )
    surviving = []
    for n in range(16, 32):
        if all((2 * path(n, t)[0] > n for t in range(1, 13))):
            surviving.append(n)
    if not surviving == [27, 31]:
        raise RuntimeError("Failed obligation: surviving==[27,31]")
    for n in surviving:
        y, _ = path(n, 12)
        _, q = path(y, 8)
        if not q == Fraction(729, 256) > 1:
            raise RuntimeError("Failed obligation: q==Fraction(729,256)>1")
    out(
        "exact_open_head_failure",
        band=[16, 32],
        time=12,
        sources=surviving,
        endpoints=[137, 155],
        next_steps=8,
        common_coefficient="729/256",
    )


def two_seed_moments(k):
    """Fixed bands; two actual information-window images, all prices kept."""
    sums = defaultdict(float)
    n0 = 2**k
    for n in range(n0, 2 * n0):
        _, v = source(n)
        y = n
        weight = v
        for depth in [1, 2]:
            h = y.bit_length() - 1
            y, q = path(y, h)
            weight *= float(q) ** S
            for beta in [0.295, 0.44, 0.5]:
                sums[f"{depth}:{beta}"] += weight * y**beta
    out("two_seed_moments", k=k, sums=dict(sums))


def transported_boundary_test(n, horizon):
    """Compare independent direct and reset-segment inventories, exactly."""
    direct = []
    y = n
    q = Fraction(1)
    for t in range(horizon + 1):
        direct.append((t, y, q))
        q *= Fraction(3, 2) if y & 1 else Fraction(1, 2)
        y = (3 * y + 1) // 2 if y & 1 else y // 2
    h = n.bit_length() - 1
    assembled = []
    for t in range(min(h, horizon + 1)):
        y, q = path(n, t)
        assembled.append((t, y, q))
    paid = late = core = 0
    if h <= horizon:
        start, initial_q = path(n, h)
        clock = h
        while clock <= horizon:
            segment = []
            y = start
            local_q = Fraction(1)
            ell = 0
            limit = 2 * (start.bit_length() - 1)
            while clock + ell <= horizon:
                segment.append((clock + ell, y, initial_q * local_q))
                if start == 1:
                    core += 1
                elif ell < limit:
                    paid += 1
                else:
                    late += 1
                local_q *= Fraction(3, 2) if y & 1 else Fraction(1, 2)
                y = (3 * y + 1) // 2 if y & 1 else y // 2
                ell += 1
                if 2 * y <= start:
                    break
            assembled.extend(segment)
            clock += ell
            start = y
            initial_q *= local_q
    if not direct == assembled:
        raise RuntimeError("Failed obligation: direct==assembled")
    if not len({t for t, _, _ in assembled}) == horizon + 1:
        raise RuntimeError(
            "Failed obligation: len({t for t,_,_ in assembled})==horizon+1"
        )
    return dict(n=n, H=horizon, paid=paid, late=late, core=core)


def generation_test(k, block=8, max_time=160):
    """Same sources and same weights, all horizons and separate open heads."""
    n0 = 2**k
    rows = []
    for n in range(n0, 2 * n0):
        _, v = source(n)
        rows.append([n, n, v, True])
    witnesses = []
    cumulative_mass = 0.0
    cumulative_numerator = 0.0
    for t in range(max_time):
        mass = numerator = head_mass = head_num = 0.0
        alive = []
        for n, y, w, active in rows:
            _, lam = path(y, block)
            future = float(lam) ** S
            mass += w
            numerator += w * future
            if active:
                head_mass += w
                head_num += w * future
                alive.append((n, y))
        cumulative_mass += mass
        cumulative_numerator += numerator
        if t >= k and head_mass and (head_num / head_mass > 1):
            if len(witnesses) < 5 or t % 8 == 0:
                witnesses.append(
                    dict(
                        time=t,
                        head_ratio=head_num / head_mass,
                        full_ratio=numerator / mass,
                        count=len(alive),
                        sources=alive[:8],
                    )
                )
        if t + 1 in [1, 2, 4, 8, 16, 32, 64, 128]:
            out(
                "finite_RB",
                k=k,
                H=t + 1,
                block=block,
                ratio=cumulative_numerator / cumulative_mass,
            )
        for row in rows:
            n, y, w, active = row
            c = 1.5 if y & 1 else 0.5
            y = (3 * y + 1) // 2 if y & 1 else y // 2
            row[1], row[2], row[3] = (y, w * c**S, active and 2 * y > n)
    out("open_head_failures", k=k, block=block, witnesses=witnesses)


def exact_controls():
    for n in [13, 20, 27, 31, 703, 63728127]:
        h = n.bit_length() - 1
        z, q = path(n, h)
        z2, q2 = path(n, 2 * h)
        y, lam, t = (n, Fraction(1), 0)
        while t < 2000:
            c = Fraction(3, 2) if y & 1 else Fraction(1, 2)
            y = (3 * y + 1) // 2 if y & 1 else y // 2
            lam *= c
            t += 1
            if 2 * y <= n:
                break
        if not 2 * y <= n:
            raise RuntimeError("Failed obligation: 2*y<=n")
        out(
            "labelled_control",
            n=n,
            h=h,
            z=z,
            q=str(q),
            z2=z2,
            q2=str(q2),
            sigma=t,
            D=y,
            half_coefficient=str(lam),
            expanded=z >= n,
            original_price_fourth=str(Fraction(source(n)[0] ** 4, (n + 1) ** 5)),
        )
    for block in ["1101110", "1110110"]:
        residues = []
        for n in range(128):
            y = n
            bits = ""
            for _ in range(7):
                bits += str(y & 1)
                y = (3 * y + 1) // 2 if y & 1 else y // 2
            if bits == block:
                residues.append(n)
        if not len(residues) == 1:
            raise RuntimeError("Failed obligation: len(residues)==1")
        n = residues[0] + 128
        y, q = path(n, 7)
        if not q == Fraction(243, 128):
            raise RuntimeError("Failed obligation: q==Fraction(243,128)")
        out(
            "GE_bin_block",
            block=block,
            residue=residues[0],
            n=n,
            endpoint=y,
            multiplier=str(q),
        )
    if not path(5, 3, -1) == (5, Fraction(9, 8)):
        raise RuntimeError("Failed obligation: path(5,3,-1)==(5,Fraction(9,8))")
    out(
        "native_controls",
        minus_cycle_coefficient="9/8",
        five_haar=(0.5**S + 2.5**S) / 2,
    )


def run():
    crt_tests()
    for k in [8, 12]:
        for sign in [1, -1]:
            image_test(k, sign)
    generation_test(4)
    generation_test(6)
    lifted_uniform_failure()
    for k in [8, 12, 16]:
        two_seed_moments(k)
    exact_controls()
    boundary = []
    for n in [1, 2, 13, 20, 27, 31, 703, 63728127, 193750432677795965819]:
        for horizon in sorted(
            set([0, 1, n.bit_length() - 1, 2 * (n.bit_length() - 1), 64, 128, 400])
        ):
            boundary.append(transported_boundary_test(n, horizon))
    for j in [3, 35, 67, 99, 129, 131]:
        for n in [2**j - 1, 3**j - 1]:
            boundary.append(transported_boundary_test(n, 256))
    out(
        "transported_boundary_inventory",
        cases=len(boundary),
        totals={
            key: sum((row[key] for row in boundary)) for key in ["paid", "late", "core"]
        },
    )
