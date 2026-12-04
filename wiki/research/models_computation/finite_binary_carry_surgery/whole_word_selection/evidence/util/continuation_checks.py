"""Exact bounded-orbit, decoder and inverse-branch checks.

Author evidence; no universal cycle-exclusion claim.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from .word_checks import FIXTURES, affine, cycle, decode_constant, labels, require, word


def step(n, s=1, m=3):
    return n // 2 if n % 2 == 0 else (m * n + s) // 2


def bounded_orbit(start, cap, s=1, m=3):
    path, seen = [], {}
    n = start
    while 1 <= n < cap and n not in seen:
        seen[n] = len(path)
        path.append(n)
        n = step(n, s, m)
    if not 1 <= n < cap:
        return path, [], n
    return path[:seen[n]], path[seen[n]:], None


def decoder_semantics():
    checks = 0
    failures = Counter()
    for s in (1, 3, 13, 235):
        for y in range(1, 61):
            for length in range(1, 8):
                n, actual = y, ""
                for _ in range(length):
                    actual += str(n % 2)
                    n = step(n, s)
                for z in sorted({1, 2, n, n + 1, max(1, n - 1)}):
                    for ones in range(length + 1):
                        numerator = (1 << length) * z - 3**ones * y
                        if numerator % s:
                            continue
                        candidate, failure = decode_constant(length, ones, numerator // s)
                        expected = n == z and actual.count("1") == ones
                        require((candidate is not None) == expected,
                                (s, y, z, length, ones, candidate, actual, n, failure))
                        if candidate is not None:
                            require(candidate == actual)
                        else:
                            failures[failure[0]] += 1
                        checks += 1
    print("decoder is literal orbit with requested endpoint/count", checks, dict(failures))


def basin_quotients():
    for s, n in FIXTURES:
        source = cycle(n, s)
        maximum = max(source)
        p = len(source)
        H = (maximum - 1).bit_length() - 1
        for h in sorted({min(p - 1, H), min(p - 1, max(1, H - 1))}, reverse=True):
            stats = Counter()
            found = {}
            for cut, old in enumerate(source):
                for t in (-1, 1):
                    seed = old + (1 << h) * t
                    if not 1 <= seed < maximum:
                        continue
                    prefix, closed, escape = bounded_orbit(seed, maximum, s)
                    stats["seeds"] += 1
                    if escape is not None:
                        stats["escape"] += 1
                        continue
                    excess = 2 * sum(x % 2 for x in closed) - len(closed)
                    stats[("transient" if prefix else "return") + ("_heavy" if excess > 0 else "_light")] += 1
                    if excess > 0:
                        require(max(closed) < maximum)
                        require(all(x > 0 and isinstance(x, int) for x in prefix + closed))
                        found.setdefault(min(closed), (cut, old, seed, t, len(prefix),
                                                       min(closed), max(closed), len(closed)))
            print("basin quotient", (s, n), "h", h, dict(stats), "found", found, flush=True)


def high_bit():
    cases = [(3, s, n) for s, n in FIXTURES] + [(3, -1, 5), (3, -1, 17),
                                                       (5, 1, 13), (5, 1, 17)]
    for m, s, n in cases:
        source = cycle(n, s, m)
        M = max(source)
        start = source.index(M)
        h = M.bit_length() - 1
        z = M - (1 << h)
        require(z > 0)
        a, b = M, z
        odd_count = 0
        first = []
        for i in range(h + 1):
            require(a - b == 2**(h - i) * m**odd_count)
            first.append((a, b))
            if i < h:
                require(a % 2 == b % 2)
                odd_count += a % 2
                a, b = step(a, s, m), step(b, s, m)
        require(a % 2 != b % 2)
        if s > 0:
            require(all(1 <= b < a <= M for a, b in first))
        prefix, closed, escape = bounded_orbit(z, M, s, m)
        print("top-bit", (m, s, n), "M,h,z", (M, h, z),
              "forced_endpoint", b, "steps_before_escape_or_repeat", len(prefix) + len(closed),
              "escape", escape, "cycle", (min(closed), max(closed), len(closed)) if closed else None,
              flush=True)

    # A unit-offset bounded trajectory is not a closed source.  Locate an
    # exact test of whether the known low prefix alone protects future height.
    found = []
    for M in range(2, 10001, 2):
        if M % 3 != 2 or M & (M - 1) == 0:
            continue
        prefix, closed, escape = bounded_orbit(M, M + 1)
        if escape is not None or min(closed) != 1:
            continue
        h = M.bit_length() - 1
        z = M - (1 << h)
        pp, cc, ee = bounded_orbit(z, M)
        if ee is not None:
            found.append((M, h, z, prefix, closed, pp, ee))
            break
    require(found, "finite unit cap counterexample not found")
    M, h, z, prefix, closed, pp, ee = found[0]
    require(len(pp) >= h)
    print("unit capped open source is insufficient", "M,h,z", (M, h, z),
          "source_path", prefix + closed, "erased_path", pp, "first_escape", ee)


def edit_length():
    # This is an integer-only audit of the tail constants, not a finite
    # replacement for the analytic power-separation input.
    require(2**103 > 540 * 103**14)
    for k in (103, 128, 1024, 10000):
        loss = (540 * k**14).bit_length()
        print("necessary number of replaced source letters", "k", k,
              "at_least", max(1, k - loss + 1), "ceiling_log_loss", loss)


def phase_high_bits():
    for s, n in FIXTURES:
        source = cycle(n, s)
        M = max(source)
        stats, found = Counter(), {}
        for i, old in enumerate(source):
            h = old.bit_length() - 1
            z = old - (1 << h)
            if z == 0:
                stats["zero"] += 1
                continue
            prefix, closed, escape = bounded_orbit(z, M, s)
            if escape is not None:
                stats["escape"] += 1
                continue
            excess = 2 * sum(x % 2 for x in closed) - len(closed)
            stats["heavy" if excess > 0 else "light"] += 1
            found.setdefault(min(closed), (i, old, h, z, len(prefix), min(closed),
                                           max(closed), len(closed), excess))
        print("all phase top bits", (s, n), dict(stats), "cycles", found, flush=True)


def odd_predecessors(v, cap, s=1, m=3, avoid_multiples=True):
    """All native odd predecessors with their WHOLE compressed arc below cap."""
    out = []
    a, high = 1, v
    while high < cap:
        numerator = 2 * high - s
        if numerator % m == 0:
            u = numerator // m
            if 1 <= u < cap and u % 2 == 1 and (not avoid_multiples or u % m):
                value = u
                arc = [u]
                for _ in range(a):
                    value = step(value, s, m)
                    arc.append(value)
                require(value == v and max(arc) < cap)
                require(all(x % 2 == 0 for x in arc[1:-1]))
                out.append((u, a))
        a += 1
        high *= 2
    return out


def inverse_quotients():
    # At the successful quotient, the inverse selection recovers the complete
    # smaller cycle without guessing the edited length or odd count.
    v, cap, offset = 421, 2786, 13
    seen, backwards, exponents = {}, [], []
    while v not in seen:
        seen[v] = len(backwards)
        backwards.append(v)
        options = odd_predecessors(v, cap, offset)
        require(options)
        v, a = options[0]
        exponents.append(a)
    require(v == 421)
    require(backwards == [421, 557, 367, 485, 319])
    require(exponents == [2, 1, 2, 1, 2])
    require(cycle(319, 13) == [319, 485, 734, 367, 557, 842, 421, 638])
    print("least capped inverse on quotient421", backwards, exponents)

    # Choosing a smaller legal predecessor does NOT preserve cyclicity.
    source = cycle(131, 13)
    odds = [x for x in source if x % 2]
    require(odds[-1] == 1393)
    options = odd_predecessors(131, max(source) + 1, 13)
    require(options == [(83, 1), (1393, 5)])
    require(options[0] == (83, 1) and (1393, 5) in options)
    require(83 not in source)
    print("greedy inverse loses actual source", "source_min", 131,
          "actual predecessor", (1393, 5), "other capped choices", options)
    dead_path = [131]
    while True:
        candidates = odd_predecessors(dead_path[-1], max(source) + 1, 13)
        if not candidates:
            break
        require(candidates[0][0] not in dead_path)
        dead_path.append(candidates[0][0])
    require(dead_path == [131, 83, 217, 1153])
    print("even after deleting multiples of3, greedy inverse reaches a cap dead end", dead_path)

    control = cycle(13, 1, 5)
    cc = odd_predecessors(13, max(control) + 1, 1, 5)
    require((5, 1) not in cc)  # multiples of multiplier have no cyclic ancestor
    raw = odd_predecessors(13, max(control) + 1, 1, 5, False)
    require(raw[0] == (5, 1) and (83, 5) in raw)
    print("5x+1 control forbids careless smallest-predecessor rule", raw, "filtered", cc)


def reverse_spacing():
    # Check the exact backward integrality criterion using complete rational
    # branch inverses, including labels of either parity at the anchor.
    checks = 0
    for s, n in FIXTURES[:3]:
        source = cycle(n, s)
        w = word(source)
        p = len(w)
        for anchor in range(p):
            for length in range(1, min(p, 12) + 1):
                prior = "".join(w[(anchor - i - 1) % p] for i in range(length))
                j = prior.count("1")
                for delta in (-17, -9, -3, -1, 0, 1, 3, 9, 17, 3**j):
                    y = Fraction(source[anchor] - delta)
                    native = True
                    for e in prior:
                        y = 2 * y if e == "0" else (2 * y - s) / 3
                        native = native and y.denominator == 1
                        if y.denominator == 1:
                            native = native and y.numerator % 2 == int(e)
                    require(native == (delta % 3**j == 0), (s, n, anchor, length, delta, y))
                    checks += 1
    print("backward ordinary integrality iff 3^j divides anchor difference", checks)


def first_split_guard():
    """Refute extending the cap after paying the first changed parity."""
    found = None
    examined = 0
    for M in range(2, 100001, 2):
        Q = 1 << (M.bit_length() - 1)
        if M % 3 != 2 or not Q < M or 2*M >= 3*Q:
            continue
        pp, cc, ee = bounded_orbit(M, M + 1)
        if ee is not None or min(cc) != 1:
            continue
        h, z = M.bit_length() - 1, M-Q
        a, b = M, z
        for _ in range(h):
            require(a % 2 == b % 2)
            a, b = step(a), step(b)
        if a % 2 != 0 or b % 2 != 1 or 3*b + 1 >= a:
            continue
        require(step(b) < step(a))
        examined += 1
        prefix, closed, escape = bounded_orbit(z, M)
        if escape is not None:
            found = (M, Q, z, h, a, b, pp+cc, prefix, escape)
            break
    require(found is not None, ("no guarded counterexample in first test", examined))
    require(found[:6] == (1316, 1024, 292, 10, 314, 71))
    require(len(found[7]) == 42 and found[7][-1] == 1079 and found[8] == 1619)
    print("first-split guard is not a continuation theorem", found, "earlier guarded cases", examined-1)


def exact_outputs_and_controls():
    source = cycle(131, 13)
    require(max(source) == 2786)
    expected = {
        251: [251, 383, 581, 878, 439, 665, 1004, 502],
        259: [259, 395, 599, 905, 1364, 682, 341, 518],
        287: [287, 437, 662, 331, 503, 761, 1148, 574],
        319: [319, 485, 734, 367, 557, 842, 421, 638],
    }
    for start, wanted in expected.items():
        require(cycle(start, 13) == wanted)
        v = word(wanted)
        a, b, q = affine(v)
        require((len(v), v.count("1"), q-a, b) == (8, 5, 13, start))
        aa, bb, qq = affine(v*4)
        require(qq-aa == 808182895 and (qq-aa)*start == 13*bb)
        require(labels(v*4, 13) == wanted*4)
        print("new exact output", start, wanted, "word", v,
              "displayed_type", (32, 20), "D", qq-aa, "B", bb)

    for m, s, n in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        src = cycle(n, s, m)
        M = max(src)
        stats, found = Counter(), set()
        terminal = set(cycle(1, s, m))
        for old in src:
            z = old - (1 << (old.bit_length()-1))
            if z == 0:
                stats["zero"] += 1
                continue
            pp, cc, ee = bounded_orbit(z, M, s, m)
            if ee is not None:
                stats["escape"] += 1
            elif set(cc) == terminal:
                stats["terminal"] += 1
            else:
                stats["nonterminal"] += 1
                found.add((min(cc), max(cc), len(cc)))
        print("all-phase native control", (m, s, n), dict(stats), sorted(found))
