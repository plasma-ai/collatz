"""Exact native calibration, binary-language and positive-control checks.

Called by the owning evidence/main.py; all inputs are retained in this tree.
All checking predicates remain active with python -O.
"""
from .common import ASSETS, ROOT, need


import json
from fractions import Fraction as F
from itertools import product
from math import gcd

from .core import source_bits, step

N0, DN = 181549864782, 188286357654
DA = 2 * DN // 3
WORDS = ("1101110", "1110110")
CONSTANTS = (287, 251)
RESIDUES = (91, 39)
CALIBRATIONS = json.loads((ASSETS / "calibrations.json").read_text())
EOE_J = int(CALIBRATIONS["EOE"]["j"])
R75_J = int(CALIBRATIONS["r75"]["j"])


def T(x, a=3, b=1):
    return (a * x + b) // 2 if x % 2 else x // 2


def affine(word, start=0):
    o, c = 0, start
    for t, b in enumerate(word):
        if int(b):
            o += 1
            c = 3 * c + (1 << t)
    return o, c


def rank(n):
    while n % 2 == 0:
        n //= 2
    z, r = n + 1, 1
    while z % 3 == 0:
        z //= 3
        r *= 2
    return z * r


def orbit(n):
    seen, out = set(), []
    while n not in seen:
        seen.add(n)
        out.append(n)
        n = T(n)
    return out


def power_word(A, offset, length):
    return source_bits((pow(3, A, 1 << (length + 64)) + offset)
                       % (1 << (length + 64)), length)


def calibrations():
    out = {}
    for name, j, clock, gate in (
        ("r75", R75_J, 902, (-1, -1, 0)),
        ("EOE", EOE_J, 13955, (1, 1, 1)),
    ):
        N = N0 + DN * j
        A = 2 * N // 3 + 2
        need(N % 3 == 0, "integer exponent")
        need((pow(2, N + 6, 3**23) + 17) % 3**23 == 0, "integer K")
        km = ((pow(2, N + 6, 3**24) + 17) % 3**24) // 3**23
        need((km - 1) % 3 != 0, "unchanged rank n+1")
        need(A + 3 < N - 3, "donor below original R")
        xs = power_word(A, -10, clock + 1)
        zs = power_word(A + 3, -1, clock + 1)
        e, c = 3, 269
        records = {}
        o, p, cx, cz = 0, 0, -10, -1
        first = None
        for t in range(clock):
            if t in (770, 1192, 1200, 1203):
                records[t] = (e, c)
            need((xs[t] + c) % 2 == zs[t], "native companion at each clock")
            need((e, c) != (0, 0), "no earlier formal absorption")
            if t == clock - 1:
                need((e, c, xs[t]) == gate, "literal gate")
            if xs[t]:
                o += 1
                cx = 3 * cx + (1 << t)
            if zs[t]:
                p += 1
                cz = 3 * cz + (1 << t)
            e, c = step(e, c, xs[t])
            if first is None and o == p + 3 and cx == cz:
                first = t + 1
        need((e, c) == (0, 0), "formal absorption")
        need((o == p + 3 and cx == cz and first == clock), "independent word identity")
        if name == "EOE":
            need(records == {770: (3, 92), 1192: (-4, 1),
                             1200: (-4, 1), 1203: (-4, 10)}, "all EOE input states")
            need(xs[1192:1203] == bytes(map(int, "00000011001")), "actual EOE return and exit")
        guard = 1 << (clock - 4)
        for mult in (1, 3):
            need(power_word(A + DA * guard * mult, -10, clock) == xs[:clock], "whole word guard")
            half = power_word(A + DA * (guard // 2) * mult, -10, clock)
            need(half[:-1] == xs[:clock - 1] and half[-1] != xs[clock - 1], "sharp word guard")
            eh, ch = 3, 269
            for bit in half:
                eh, ch = step(eh, ch, bit)
            need((eh, ch) != (0, 0), "half guard fails the meeting")
        out[name] = dict(j=str(j), clock=clock, gate=gate, source_odds=o, donor_odds=p,
                         guard_bits=clock - 4, next_source_bit=xs[clock], records=records,
                         source_word="".join(map(str, xs[:clock])),
                         donor_word="".join(map(str, zs[:clock])),
                         source_head_clock=f"N+{clock+36}",
                         donor_head_clock=f"A+{clock+3}")
    return out


def gebin():
    rows = []
    for w, k, r, vres, digit in zip(WORDS, CONSTANTS, RESIDUES,
                                   (87, 18), (107, 106)):
        need(affine(w) == (5, k), "seven-letter affine map")
        residues = []
        for x in range(128):
            y, native = x, []
            for _ in range(7):
                native.append(str(y % 2))
                y = T(y)
            if "".join(native) == w:
                residues.append(x)
        need(residues == [r], "unique native source residue")
        a, b = F(1), F(0)
        prefix_at_minus3 = []
        for bit in map(int, w):
            a = 3**bit * a / 2
            b = (3**bit * b + bit) / 2
            prefix_at_minus3.append(str(-3 * a + b))
            need(-3 * a + b < -1, "all internal prefixes preserve below-floor margin")
        need(-3 * a + b <= -3, "block preserves the negative cone")
        for m in range(30):
            v = vres + 128 * m
            x = 36 * v + 31
            need(x % 128 == r, "integer conjugacy native residue")
            y = x
            for bit in map(int, w):
                need(y % 2 == bit, "conjugacy preserves each native letter")
                y = T(y)
            vp = (243 * v + 127) // 128
            need(y == 36 * vp + 31, "integer conjugacy endpoint")
            need(128 * vp - 243 * v == digit, "ceil remainder")
            need(vp > v > 0, "positive integer expansion")
        rows.append(dict(word=w, constant=k, residue=r, v_residue=vres,
                         digit=digit, prefix_minus3=prefix_at_minus3))
    bmax = F(65, 81) + F(16 * 287, 81 * 115)
    gamma = 10 - bmax
    need(gamma == F(81083, 9315) > 8, "uniform shadow margin")
    # Exhaustive short language test supplements the all-length cone proof.
    min_c = None
    for code in product(range(2), repeat=6):
        word = "1111" + "".join(WORDS[b] for b in code)
        o, cx = 0, -10
        mus = [F(1)]
        for t, bit in enumerate(map(int, word)):
            if bit:
                o += 1
                cx = 3 * cx + (1 << t)
            mu = F(3**o, 1 << (t + 1))
            need(mu >= 1, "all source multipliers at least one")
            need(F(cx, 1 << (t + 1)) <= -gamma * mu, "uniform affine carry separation")
            mus.append(mu)
        for d in range(-48, 49):
            e, c = (d, 10 * 3**d - 1) if d >= 0 else (d, 10 - 3**(-d))
            for t, bit in enumerate(map(int, word)):
                if e == 0:
                    need(c >= gamma * mus[t] - 1, "all signs of exponent obey shadow margin")
                    min_c = c if min_c is None else min(c, min_c)
                e, c = step(e, c, bit)
                need((e, c) != (0, 0), "no formal merger")
    # A common-denominator exclusion would be false.
    periodic_word = WORDS[0] * 2 + WORDS[1]
    o, k = affine(periodic_word)
    fixed = F(-k, 3**o - 2**len(periodic_word))
    need(fixed == F(-5997259, 2450351), "periodic denominator counterexample")
    need(fixed.denominator % 5 != 0, "factor five cancels")
    z = fixed
    for bit in map(int, periodic_word):
        need(z.denominator % 2 == 1 and z.numerator % 2 == bit, "native rational counterexample")
        z = (3 * z + 1) / 2 if bit else z / 2
    need(z == fixed, "rational period closure")
    return dict(maps=rows, gamma=str(gamma), min_checked_c_at_e0=min_c,
                periodic_denominator_counterexample=str(fixed))


def deadline_and_formal_counterexamples():
    originals = []
    for s in range(1, 5):
        for w in range(1, 28, 2):
            if gcd(w, 6) != 1 or 2**s * w >= 28:
                continue
            for u in range(1, s + 1):
                originals.append(2**u * 3**(s-u) * w - 1)
    originals = sorted(set(originals))
    expected = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 29, 35, 53]
    need(originals == expected, "complete lower-rank odd representatives")
    orbits = {m: orbit(m) for m in originals}
    union = set().union(*map(set, orbits.values()))
    need(all(rank(m) < 28 and 1 in orbits[m] for m in originals), "all donors terminate and are eligible")
    source = orbit(27)
    rows = []
    for m in originals + [27]:
        path = orbit(m)
        tau = path.index(1)
        odd = sum(x % 2 for x in path[:tau])
        rows.append([m, tau, odd, tau - 2 * odd])
    need(rows[-1] == [27, 70, 41, -12], "source stopping imbalance")
    need(min(row[3] for row in rows[:-1]) == 0, "donor stopping imbalances nonnegative")
    deadline = max(row[1] for row in rows[:-1])
    first = next(t for t, x in enumerate(source) if x in union)
    need((deadline, first, source[deadline], source[first]) == (16, 59, 233, 23), "full donor deadline failure")
    first_drop = next(t for t, x in enumerate(source) if rank(x) < 28)
    need((first_drop, source[first_drop], rank(source[first_drop])) == (57, 92, 16),
         "even normalization gives the earlier forward payment")
    need(all(rank(x) >= 28 for x in source[:first_drop]), "no omitted forward payment")
    # Positive numerical diagonal at a nonzero defect.
    x, z, e, c = 5, 1, 0, -4
    for t in range(3):
        e, c = step(e, c, x % 2)
        x, z = T(x), T(z)
    need((x, z, e, c) == (2, 2, 1, -4), "positive numerical merger need not be formal")
    return dict(originals=originals, stopping_data=rows, all_odd_donor_deadline=deadline,
                source_at_deadline=source[deadline], first_odd_donor_orbit_meeting=first,
                odd_donor_meeting_value=source[first], first_rank_drop=first_drop,
                rank_drop_value=source[first_drop], nonformal_merger=[x, z, e, c])


def controls():
    path = ROOT / "wiki/research/models_computation/recursive_source_guards/evidence/assets/control_cycles.json"
    rows = json.loads(path.read_text())
    for row in rows:
        a, b, cyc = row["A"], row["B"], row["cycle"]
        for x, y in zip(cyc, cyc[1:] + cyc[:1]):
            need(T(x, a, b) == y, "complete positive control cycle")
        # A generic coefficient/defect decoder preserves the actual full cycle.
        x, z, e, D = cyc[0], cyc[0], 2, (1-a**2)*F(cyc[0])
        for _ in range(2*len(cyc)):
            bs, bd = x % 2, z % 2
            need(bd == (bs + D.numerator) % 2, "control native companion bit")
            ep = e + bd - bs
            D = (a**bd * D + b*bd - b*bs*F(a)**ep)/2
            e = ep
            x, z = T(x,a,b), T(z,a,b)
            need(D == z-F(a)**e*x and x == z and x > 0, "full control diagonal retained")
    return len(rows)


def long_calibration(length=100000):
    N = N0 + DN * EOE_J
    A = 2 * N // 3 + 2
    need(A - 40 > length + 1, "no power endpoint can yet have reached one")
    sb = power_word(A, -10, length)
    rows = []
    for d in range(-40, 41):
        e, c = (d, 10 * 3**d - 1) if d >= 0 else (d, 10 - 3**(-d))
        hit = None
        for t, bit in enumerate(sb):
            e, c = step(e, c, bit)
            if (e, c) == (0, 0):
                hit = t+1
                break
        rows.append(dict(d=d, first_formal=hit, final_e=e,
                         final_c_bits=abs(c).bit_length()))
    return dict(clock=length, source_odds=sum(sb), offsets=rows,
                warning="A-scale termination is not tested by these finite words")
