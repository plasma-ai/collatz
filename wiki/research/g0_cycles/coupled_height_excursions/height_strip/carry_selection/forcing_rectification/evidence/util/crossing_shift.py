"""Exact first tests for crossing parity, shift closure and low-block repair.

Complete declared finite cells; all checks remain active under -O.
"""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

EV = Path(__file__).resolve().parents[1]
from util.arithmetic import profile, rho, require, primitive_period, compositions


def v2(n):
    require(n != 0, "nonzero valuation")
    n = abs(n)
    return (n & -n).bit_length() - 1


def step(x, forcing=1, multiplier=3):
    r = multiplier * x + forcing
    e = v2(r)
    return r // (1 << e), e


def bound(t, a, d):
    """Largest m with (3m+d)^t >= 2^a*m^t, via integer comparisons."""
    require((1 << a) > 3**t, "positive denominator")
    lo, hi = 0, 1
    while (3 * hi + d)**t >= (1 << a) * hi**t:
        hi *= 2
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if (3 * mid + d)**t >= (1 << a) * mid**t:
            lo = mid
        else:
            hi = mid
    require((3*lo+d)**t >= (1 << a)*lo**t and
            (3*(lo+1)+d)**t < (1 << a)*(lo+1)**t, "adjacent exact minimum bound")
    return lo


def cycles(t, a, d):
    out = []
    B = bound(t, a, d)
    for m in range(1, B + 1, 2):
        x, word, values, total = m, [], [], 0
        for j in range(1, t + 1):
            values.append(x)
            x, e = step(x, d)
            word.append(e)
            total += e
            if x < m:
                break
            if x == m:
                if t % j == 0 and t * total == j * a:
                    require(primitive_period(word) == j, "primitive cycle")
                    out.append(dict(minimum=m, word=word, values=values))
                break
    return B, out


def parity_test(t, a, d):
    B, half = cycles(t, a, d)
    B2, full = cycles(2 * t, 2 * a, d)
    require(B == B2, "same complete minimum bound")
    primitive, crossed, crossings, constant = [], [], 0, []
    for rec in full:
        if len(rec["word"]) != 2 * t:
            continue
        w, xs = rec["word"], rec["values"]
        h = [sum((w + w)[i:i+t]) - a for i in range(2*t)]
        U = [(1 << max(-h[i], 0)) * xs[i]
             - (1 << max(h[i], 0)) * xs[(i+t) % (2*t)] for i in range(2*t)]
        require(all(U), "no zero primitive difference")
        pos = [i for i in range(2*t) if U[i] > 0 > U[(i+1) % (2*t)]]
        require(len(pos) % 2 == 1, "odd positive crossings per primitive cycle")
        item = dict(minimum=rec["minimum"], word=w, H=[abs(x) for x in h],
                    positive_crossings=pos)
        primitive.append(item)
        if len(set(item["H"])) == 1:
            constant.append(item)
        else:
            crossed.append(item)
            crossings += len(pos)
    return dict(t=t, a=a, forcing=d, exact_minimum_bound=B,
                half_cycles=len(half), half_rooted_words=sum(len(x["word"]) for x in half),
                full_primitive_cycles=len(primitive), in_scope_cycles=len(crossed),
                positive_crossings=crossings, constant_height_cycles=len(constant),
                half_minima=[x["minimum"] for x in half], sources=crossed)


def shift_cell(t, a):
    """All word pairs with a positive crossing and integral U at unit scale.

    Hash the low word modulo M. No height, initial value or length cutoff
    beyond the fixed cell.  Full D is tested separately and never inferred.
    """
    c, A = 3**t, 1 << a
    D, M = A - c, A + c
    require(D > 0, "positive cell")
    pairs, small, integral_U, full_D = 0, [], 0, []
    for H in range(3, a-t+1):
        L = 1 << H
        lows = defaultdict(list)
        for wp in compositions(t, a-H):
            rp = rho(wp)
            lows[(L * rp) % M].append((wp, rp))
        upper_count = 0
        for w in compositions(t, a+H):
            r = rho(w)
            upper_count += 1
            for wp, rp in lows.get(r % M, ()):
                integral_U += 1
                u = (L * rp-r) // M
                if not 0 < 3 * u + 1 < L:
                    continue
                z, low = Fraction(r + A * u, D), Fraction(rp - (A // L) * u, D)
                require(z == L * low + u and low > 0, "shift identity and positivity")
                require(v2(3 * u + 1) == w[0] < H, "first crossing letter")
                e = tuple(w) + tuple(wp)
                require(Fraction(rho(e), D * M) == z, "full source equation")
                p = profile(e)
                require(p["U"][0] == u and p["U"][1] < 0, "actual crossing")
                rec = dict(H=H, u=u, omega=w, omega_prime=wp, z=str(z), w=str(low),
                           denominator=z.denominator, first_letter=w[0])
                small.append(rec)
                if z.denominator == 1:
                    require(all(x.denominator == 1 for x in p["xu"]), "all source integers")
                    full_D.append(rec)
        from math import comb
        pairs += upper_count * comb(a-H-1, t-1)
    return dict(t=t, a=a, word_pairs_H_at_least_3=pairs,
                integral_U_pairs=integral_U, positive_crossing_pairs=len(small),
                full_D_count=len(full_D), sources=small, full_D_sources=full_D)


def fixtures():
    fs = json.loads((EV / "assets/fixtures.json").read_text())
    js = json.loads((EV / "assets/joint_sources.json").read_text())
    src = [(c["word"], c["forcing"], "S") for c in js["controls"]]
    src += [(c["word"], c["forcing"], "U") for c in js["mirror_controls"]]
    src += [(fs["interior"]["word"], 5063, "I"), (js["switch_word"], 2617, "I")]
    out = []
    for word, d, kind in src:
        p = profile(word, d)
        t, a, D, M = (p[k] for k in ("t", "a", "D", "M"))
        rows = []
        for i in range(2*t):
            if not (p["U"][i] > 0 > p["U"][(i+1) % (2*t)]):
                continue
            h, H, u = p["h"][i], p["H"][i], p["U"][i]
            require(h > 0, "positive crossing orientation")
            omega, wp = (word + word)[i:i+t], (word + word)[i+t:i+2*t]
            z, w = p["xu"][i], p["xu"][(i+t) % (2*t)]
            require(z == (1 << H) * w + u, "rational shift algebra")
            require(D*z == rho(omega)+(1 << a)*u, "D crossing equation")
            require(M*u == (1 << H)*rho(wp)-rho(omega), "M crossing equation")
            require(D*w == rho(wp)-(1 << (a-H))*u, "D companion equation")
            require(0 < 3*u+1 < (1 << H), "small low block")
            residue = (3*u+1).numerator
            rec = dict(forcing=d, kind=kind, t=t, a=a, i=i, H=H, u=str(u),
                       z=str(z), w=str(w), omega=omega, omega_prime=wp,
                       u_ordinary=u.denominator == 1, z_ordinary=z.denominator == 1,
                       low_block_first_letter=v2(residue), first_letter=omega[0])
            # Literal evolution of an integral low block, as a proposed repair.
            if u.denominator == 1:
                require(v2(residue) == omega[0] < H, "integral low-block first letter")
                y, vals, letters = int(u), [int(u)], []
                for _ in range(t):
                    y, e = step(y)
                    vals.append(y)
                    letters.append(e)
                rec.update(low_block_orbit=vals, low_block_letters=letters,
                           low_block_return=y == u, low_block_total=sum(letters))
            rows.append(rec)
        out.extend(rows)
    return out


def seam_and_controls():
    # A returned sum with exchanged valuations, but without exchanged values.
    xs, ys = [43], [27]
    omega, wp = (1, 2, 2, 4, 1), (1, 2, 1, 1, 1)
    for w, path in ((omega, xs), (wp, ys)):
        for e in w:
            nxt, actual = step(path[-1])
            require(e == actual, "ordinary finite seam exponent")
            path.append(nxt)
    t, a, H, L = 5, 8, 2, 4
    A, c = 1 << a, 3**t
    D, M = A-c, A+c
    x, y, xt, yt = xs[0], ys[0], xs[-1], ys[-1]
    require(x+L*y == L*xt+yt == 151, "returned finite sum")
    k, delta = x-L*xt, x-yt
    g = L*rho(wp)-rho(omega)
    require((k, delta, g) == (-1, -64, 333), "nonexchange exact witness")
    require(delta == L*(xt-y) and delta % (2*L) == 0, "exchange defect quantization")
    require(M*k-g == D*delta, "general seam conductor equation")
    require((x-L*y)*(L*xt-yt) == delta**2-k**2, "reversal predicate")
    controls = []
    for m, d, initial in [(3, 1, -1), (3, 1, -5), (3, 1, -17),
                           (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        x, values, word = initial, [], []
        for _ in range(100):
            values.append(x)
            x, e = step(x, d, m)
            word.append(e)
            if x == initial:
                break
        require(x == initial, "named control returns")
        require(primitive_period(word) == len(word), "control primitive rank")
        in_scope = len(word) % 2 == sum(word) % 2 == 0 and (len(word)//2) % 2 == 1
        require(not in_scope, "named controls miss primitive even-even dimensions")
        controls.append(dict(multiplier=m, forcing=d, initial=initial, word=word,
                             odd_period=len(word), total=sum(word), positive=min(values) > 0,
                             primitive_even_even_scope=in_scope))
    return dict(seam=dict(x=xs, y=ys, omega=omega, omega_prime=wp, k=k, delta=delta, g=g),
                controls=controls)


def check_crossings():
    data = json.loads((EV / "assets/rectification_repairs.json").read_text())
    result = dict(parity=[], shift_cells=[], fixtures=fixtures(),
                  seam_and_controls=seam_and_controls())
    for expected in data["cycle_census"]:
        rec = parity_test(expected["t"], expected["a"], expected["forcing"])
        require(all(rec[k] == v for k, v in expected.items()), "complete cycle census table")
        result["parity"].append(rec)
    for expected in data["crossing_cells"]:
        rec = shift_cell(expected["t"], expected["a"])
        require(all(rec[k] == v for k, v in expected.items()), "complete crossing-word table")
        result["shift_cells"].append(rec)
    crossing59 = next(x for x in result["fixtures"] if x["forcing"] == 59)
    require((crossing59["u"], crossing59["z"], crossing59["w"],
             crossing59["low_block_first_letter"], crossing59["first_letter"])
            == ("47/59", "643/59", "149/59", 3, 2), "rational first-letter counterexample")
    for d, total in ((125, 74), (251, 51), (2617, 18)):
        rec = next(x for x in result["fixtures"] if x["forcing"] == d)
        require(rec["low_block_total"] == total != rec["a"], "low block fails half total")
    return result
