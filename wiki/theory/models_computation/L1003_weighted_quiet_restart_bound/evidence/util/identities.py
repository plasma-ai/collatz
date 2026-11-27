"""Exact paired-exit identities and finite two-restart capacities.

All checks use rational arithmetic and explicit failures. Capacity diagnostics
sum every pre-exit path, then all white continuations up to a height cutoff.
They discard any loss before the exit, so are a relaxed capacity, not the full
Fourier energy or a proof of exponential decay. Escaped mass is an upper error
bound. No sampling, fitted rate, or floating-point nonvanishing is used.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def pair_prob(b):
    return F(b - 1, 1 << b) if b >= 2 else F(0)


def letter_sum(k, h):
    if k == 0:
        return F(h == 0)
    return F(choose(h - 1, k - 1), 1 << h) if h >= k else F(0)


def exit_prob(s, j, g):
    return F((g - 1) * choose(s, 2 * j - 2) + choose(s, 2 * j - 1), 1 << (s + g))


def exit_tail(s, j, cutoff):
    return F((cutoff + 1) * choose(s, 2 * j - 2) + choose(s, 2 * j - 1), 1 << (s + cutoff))


def v2(x):
    x = abs(x)
    require(x > 0, "nonzero valuation input")
    return (x & -x).bit_length() - 1


def center(r, q):
    r %= q
    return r - q if 2 * r > q else r


def identity_checks():
    count = 0
    for s in range(1, 29):
        for j in range(1, s // 2 + 3):
            for g in range(1, 13):
                direct = sum((letter_sum(2 * (j - 1), u) * pair_prob(s + g - u) for u in range(s + 1)), F(0))
                require(direct == exit_prob(s, j, g), ("first-exit", s, j, g))
                count += 1
        for g in range(1, 13):
            require(sum((exit_prob(s, j, g) for j in range(1, s // 2 + 2)), F(0)) == F(g, 1 << (g + 1)), ("overshoot", s, g))
            count += 1
    # F_a(z)=z/[(2-z)^2-a*z^2]. The coefficient recursion avoids radicals.
    for a in [F(0), F(1, 4), F(1, 2), F(16, 17), F(64, 65)]:
        coeff = [F(0), F(1, 4)]
        for g in range(2, 25):
            coeff.append(coeff[-1] - (1 - a) * coeff[-2] / 4)
        for g in range(1, 25):
            direct = sum((F(g0, 1 << (g0 + 1)) * a**w * letter_sum(2 * w, g - g0)
                          for g0 in range(1, g + 1) for w in range((g - g0) // 2 + 1)), F(0))
            require(direct == coeff[g], ("Green coefficient", a, g))
            count += 1
    # Enumerate all finite paths for a small top as an independent recurrence.
    for s in range(1, 11):
        live = {0: F(1)}
        for j in range(1, s // 2 + 2):
            nxt = defaultdict(F)
            ex = defaultdict(F)
            for u, mass in live.items():
                for b in range(2, s + 13 - u):
                    z = u + b
                    if z <= s:
                        nxt[z] += mass * pair_prob(b)
                    elif z - s <= 12:
                        ex[z - s] += mass * pair_prob(b)
            for g in range(1, 13):
                require(ex[g] == exit_prob(s, j, g), ("path recurrence", s, j, g))
                count += 1
            live = nxt
    return count


EPS = F(1, 8)
DISCOUNT = F(64, 65)  # exp(-V/16) <= 1/(1+EPS^2) at every white phase.


@lru_cache(maxsize=1024)
def capacity(N, r, D, cutoff, allow_shallow=False):
    """Relaxed mass of the first quiet entry above the current top, d>=D.

The current state is r modulo 3^N, after an already observed quiet column.
All later conductors are 3^(N-2j). The state retains one frequency exactly.
    Return exact success masses by successor state, plus escaped height mass.
    If allow_shallow, continue through every shallow quiet state for free;
    this is the long-short-long test, not the next-quiet-entry theorem.
No probability is assigned to an independently selected later frequency.
"""
    q0 = 3**N
    require(r != 0 and r % 3 != 0 and abs(r) <= EPS * q0, "initial quiet unit")
    s = v2(r)
    if s == 0:
        return (), F(0), F(0), F(0)
    R = r >> s
    horizon = (N - 1) // 2
    white = [defaultdict(F) for _ in range(horizon + 1)]
    success = defaultdict(F)
    escaped, shallow, killed = F(0), F(0), F(0)
    for j in range(1, horizon + 1):
        escaped += exit_tail(s, j, cutoff)
        for g in range(1, cutoff + 1):
            white[j][g] += exit_prob(s, j, g)
    for j in range(1, horizon + 1):
        N1 = N - 2 * j
        q = 3**N1
        residues = [0] * (cutoff + 1)
        inverse = pow(2, -1, q)
        cur = R % q
        for g in range(1, cutoff + 1):
            cur = cur * inverse % q
            residues[g] = center(cur, q)
        continued = [F(0)] * (cutoff + 1)
        for g, mass in white[j].items():
            if not mass:
                continue
            nxt_r = residues[g]
            if abs(nxt_r) <= EPS * q:
                if v2(nxt_r) >= D:
                    success[N1, nxt_r] += mass
                    continue
                else:
                    shallow += mass
                    if not allow_shallow:
                        continue
            else:
                killed += mass * (1 - DISCOUNT)
                mass *= DISCOUNT
            if j == horizon:
                continue
            room = cutoff - g
            escaped += mass * (F(1) if room < 2 else F(room + 1, 1 << room))
            continued[g] += mass
        if j < horizon:
            # Two geometric convolutions, linear rather than quadratic work.
            first, second = F(0), F(0)
            for g in range(1, cutoff + 1):
                second = (second + first) / 2
                first = (first + continued[g - 1]) / 2
                white[j + 1][g] += second
    ended_shallow = F(0) if allow_shallow else shallow
    require(sum(success.values(), F(0)) + escaped + ended_shallow + killed <= 1, "capacity mass bound")
    return tuple(sorted(success.items())), escaped, shallow, killed


def as_num(x):
    return {"fraction": str(x), "approx": float(x)}


def direct_capacity(N, r, D, cutoff, allow_shallow):
    """Independent column/height recurrence, without the first-exit formula."""
    s = v2(r)
    maximum = s + cutoff
    live = {0: F(1)}
    success = defaultdict(F)
    escape, shallow, killed = F(0), F(0), F(0)
    for j in range(1, (N - 1) // 2 + 1):
        q = 3 ** (N - 2 * j)
        incoming = defaultdict(F)
        for u, mass in live.items():
            room = maximum - u
            escape += mass * (F(1) if room < 2 else F(room + 1, 1 << room))
            for b in range(2, room + 1):
                incoming[u + b] += mass * pair_prob(b)
        live = {}
        for u, mass in incoming.items():
            if u <= s:
                live[u] = mass
                continue
            r1 = center(r * pow(2, -u, q), q)
            if abs(r1) <= EPS * q:
                if v2(r1) >= D:
                    success[N - 2 * j, r1] += mass
                    continue
                shallow += mass
                if not allow_shallow:
                    continue
            else:
                killed += mass * (1 - DISCOUNT)
                mass *= DISCOUNT
            live[u] = mass
    return tuple(sorted(success.items())), escape, shallow, killed


def capacity_checks():
    count = 0
    for N, s, R in [(8, 3, 1), (10, 5, -7), (12, 8, 5), (14, 4, 23)]:
        for allow in [False, True]:
            args = (N, R << s, 2, 12, allow)
            actual = capacity(*args)
            oracle = direct_capacity(*args)
            require(actual == oracle, ("dense independent capacity", args))
            opposite = capacity(N, -(R << s), 2, 12, allow)
            require(actual[1:] == opposite[1:], ("negation mass", args))
            require(dict(actual[0]) == {(nn, -rr): mass for (nn, rr), mass in opposite[0]}, ("negation states", args))
            count += 3
    return count


def diagnostic(N, s, R, cutoff=96, allow_shallow=False):
    r = R << s
    D = (N - 1).bit_length() + 2
    rows, escape, shallow, killed = capacity(N, r, D, cutoff, allow_shallow)
    one = sum((mass for _, mass in rows), F(0))
    two, second_escape = F(0), F(0)
    max_sum = s
    max_path = None
    above = F(0)
    for (N1, r1), mass1 in rows:
        nxt, e2, _, _ = capacity(N1, r1, D, cutoff, allow_shallow)
        second_escape += mass1 * e2
        for (N2, r2), mass2 in nxt:
            mass = mass1 * mass2
            two += mass
            total = s + v2(r1) + v2(r2)
            if total > max_sum:
                max_sum, max_path = total, [N1, r1, v2(r1), N2, r2, v2(r2)]
            if 5 * total >= 9 * N:
                above += mass
    return {
        "N": N, "s": s, "R": R, "D": D, "cutoff": cutoff,
        "allow_shallow": allow_shallow,
        "first_successors": len(rows), "one_mass": as_num(one),
        "two_mass": as_num(two), "two_error_upper": as_num(min(F(1), escape + second_escape)),
        "max_sum_depths": max_sum, "max_path": max_path,
        "two_mass_sum_depth_ge_1_8N": as_num(above),
        "scope": "Relaxed finite capacity; pre-exit phase losses discarded; exact original path weights and successor arithmetic retained."
    }



def checks():
    identities = identity_checks()
    independent = capacity_checks()
    inputs = [(40, 40, -55105), (32, 30, 1), (64, 72, 1), (96, 108, 1)]
    diagnostics = [diagnostic(N, s, R, cutoff=2*N, allow_shallow=allow)
                   for N, s, R in inputs for allow in [False, True]]
    require(F(diagnostics[1]["one_mass"]["fraction"]) > F(diagnostics[0]["one_mass"]["fraction"]),
            "shallow continuation changes the actual finite capacity")
    require(F(diagnostics[0]["one_mass"]["fraction"]) > F(2, 5), "next-quiet fixture lower bound")
    require(F(diagnostics[1]["one_mass"]["fraction"]) > F(1, 2), "allow-shallow fixture lower bound")
    return {"identity_checks": identities, "independent_capacity_checks": independent,
            "diagnostics": diagnostics}
