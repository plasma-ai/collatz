"""L247 verify leg C — adversarial attacks on the backward-construction
lemmas.

Verify steward `presail.collatz.wallb.verify_l247`; fresh code, exact
integer arithmetic only (no float anywhere). Each lemma of the frozen
statement's BACKWARD CONSTRUCTION paragraph is attacked with exhaustive
small ranges plus randomized large probes concentrated near the
deep/shallow dichotomy boundary 3*2^(b-2) — the F-a margin territory.

Checks — the input that would make each fail is named:
  C1 odd-backstep arithmetic: u = (2v-1)/3 integral iff v == 2 mod 3;
     u odd; T(u) = v; negative controls on v == 0, 1 mod 3.
     FAILS IF legality, oddness, or the forward identity breaks.
  C2 unit classes and steering: v == 2, 8 mod 9 give u a unit mod 3;
     v == 5 mod 9 gives 3 | u (sharpness control); ord_9(2) = 6;
     every unit mod 9 meets {2, 8} within <= 3 doublings, and 3 is
     attained (v == 7 mod 9). FAILS IF a class or the bound is wrong.
  C3 dichotomy: for legal v the actual bitlen drop of the backstep is
     deep <=> v <= 3*2^(b-2) (ground truth vs the claimed form,
     including the exact boundary and boundary +- 1), and the form is
     doubling-invariant l <= 6. FAILS IF the form misclassifies any v.
  C4 stage-drop lemma: an odd backstep changes d by exactly -1 or -2
     (random b up to 2000 bits + dense small). FAILS IF any drop is
     outside {-1, -2}.
  C5 no-3-consecutive-deep, INTERLEAVED doublings (stronger than the
     proof page's undoubled recursion — its stated fence): exhaustive
     search v < 2^17 x doubling gaps a1, a2 in [0, 5]^2, plus seeded
     random walks at 61/200/1000 bits started within 2^12 of the
     boundary. FAILS IF any legal deep-deep-deep run exists (b >= 6).
     Also verifies the undoubled exact recursion 9*u2 = 4v - 5 and the
     27*2^(b-6) + 5/4 vs 32*2^(b-6) closing bound on every deep-deep
     prefix found.
  C6 X4 trick: hop(4^l x) = hop(x) with k up by exactly 2l, random x
     to 2^400, l in {1, 2, 3}; sharper doubling form hop(2x) = hop(x)
     (the statement's 4^l is a correct special case). FAILS IF any
     bump changes the hop value.

Rerun: /Users/aturner/.pyenv/versions/plasma/bin/python leg_c_lemma_attacks.py
(any Python >= 3.11; stdlib only). Exit 0 = all checks pass.
"""

import random
import sys


def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def hop(x):
    y = x
    for _ in range(x.bit_length() - 1):
        y = T(y)
    return y


def deep_form(v):
    """The claim's dichotomy form: next odd backstep is deep."""
    return v <= 3 * (1 << (v.bit_length() - 2))


def backstep(v):
    assert v % 3 == 2
    u, rem = divmod(2 * v - 1, 3)
    assert rem == 0
    return u


def check(ch, label, ok):
    ch.append((label, bool(ok)))
    print(("PASS " if ok else "FAIL ") + label)


def main():
    ch = []
    rng = random.Random(4247100)

    # -- C1: backstep arithmetic.
    ok = True
    big = [(rng.getrandbits(200) * 3 + 2) for _ in range(40)]
    for v in list(range(2, 30000)) + big:
        if v % 3 == 2:
            u = backstep(v)
            ok = ok and u & 1 and T(u) == v
        else:
            ok = ok and (2 * v - 1) % 3 != 0
    check(ch, "C1 backstep legal iff v == 2 mod 3; child odd; T(child) "
              "= v (exhaustive < 30000 + 200-bit random)", ok)

    # -- C2: unit classes, ord_9(2), steering bound (tightness).
    ok = all(backstep(v) % 3 != 0
             for v in range(2, 40000) if v % 9 in (2, 8))
    ok = ok and all(backstep(v) % 3 == 0
                    for v in range(5, 40000, 9))          # v == 5 mod 9
    pow2 = [pow(2, j, 9) for j in range(1, 7)]
    ok = ok and pow2[-1] == 1 and len(set(pow2)) == 6      # ord_9(2) = 6
    steer = {u: min(j for j in range(7) if (u << j) % 9 in (2, 8))
             for u in (1, 2, 4, 5, 7, 8)}
    ok = ok and max(steer.values()) == 3 and steer[7] == 3
    check(ch, "C2 unit-child classes 2, 8 mod 9 (and 5 mod 9 kills, "
              "sharpness); ord_9(2) = 6; steering <= 3 doublings, "
              "tight at v == 7 mod 9", ok)

    # -- C3: dichotomy form == ground truth; doubling-invariant.
    ok = True
    probes = [v for v in range(5, 40000) if v % 3 == 2]
    for bits in (61, 200, 1000):
        base = 3 * (1 << (bits - 2))                       # exact boundary
        for off in range(-8, 9):
            v = base + off
            if v % 3 == 2:
                probes.append(v)
        for _ in range(40):
            v = rng.getrandbits(bits) | (1 << (bits - 1))
            v += (2 - v) % 3
            probes.append(v)
    for v in probes:
        u = backstep(v)
        truth = u.bit_length() == v.bit_length() - 1       # deep: d drops 2
        ok = ok and truth == deep_form(v)
        ok = ok and all(deep_form(v << l) == deep_form(v)
                        for l in range(1, 7))
    check(ch, "C3 dichotomy form v <= 3*2^(b-2) == actual deep drop "
              "(exhaustive small + boundary +-8 at 61/200/1000 bits + "
              "random); doubling-invariant to l = 6", ok)

    # -- C4: stage-drop in {-1, -2}.
    ok = True
    for v in probes:
        u = backstep(v)
        dd = (u.bit_length() - v.bit_length()) - 1
        ok = ok and dd in (-1, -2)
    for bits in (500, 2000):
        for _ in range(20):
            v = rng.getrandbits(bits) | (1 << (bits - 1))
            v += (2 - v) % 3
            u = backstep(v)
            ok = ok and (u.bit_length() - v.bit_length()) - 1 in (-1, -2)
    check(ch, "C4 odd backstep drops d by exactly 1 or 2 (all probes + "
              "500/2000-bit random)", ok)

    # -- C5: no 3 consecutive deep steps, interleaved doublings.
    def deep_run_triples(v, gaps):
        """Walk deep backsteps from v with doubling gaps; return the
        run of consecutive deep backsteps achieved (stops at 3)."""
        run = 0
        cur = v
        for a in gaps:
            w = cur << a
            if w % 3 != 2 or not deep_form(w):
                return run
            run += 1
            if run == 3:
                return run
            cur = backstep(w)
            if cur % 3 == 0:
                return run                     # no legal backstep ever again
        return run

    ok = True
    triples = 0
    dd_prefixes = 0
    for v in range(32, 1 << 17):
        if v % 3 != 2 or not deep_form(v):
            continue
        for a1 in range(6):
            for a2 in range(6):
                run = deep_run_triples(v, (0, a1, a2))
                if run >= 3:
                    triples += 1
                    print(f"     TRIPLE-DEEP FOUND: v = {v}, gaps = "
                          f"(0, {a1}, {a2})")
        # undoubled deep-deep prefix: exact recursion + closing bound
        u1 = backstep(v)
        if u1 % 3 == 2 and deep_form(u1):
            u2 = backstep(u1)
            b = v.bit_length()
            dd_prefixes += 1
            ok = ok and 9 * u2 == 4 * v - 5               # exact recursion
            # a third deep would force 4v - 5 <= 27*2^(b-4), i.e.
            # v <= 27*2^(b-6) + 5/4 < 32*2^(b-6) = 2^(b-1) <= v  (b >= 6)
            if b >= 6 and u2 % 3 == 2:
                third = deep_form(u2) and u2.bit_length() == b - 2
                ok = ok and not (third and v >= (1 << (b - 1)))
    ok = ok and triples == 0
    for bits in (61, 200, 1000):
        for _ in range(200):
            v = 3 * (1 << (bits - 2)) - rng.randrange(0, 1 << 12)
            v += (2 - v) % 3
            if not deep_form(v):
                continue
            for a1 in range(4):
                for a2 in range(4):
                    ok = ok and deep_run_triples(v, (0, a1, a2)) < 3
    check(ch, f"C5 NO legal deep-deep-deep run, interleaved doublings "
              f"(exhaustive v < 2^17 x gaps [0,5]^2 + near-boundary "
              f"random at 61/200/1000 bits); undoubled recursion "
              f"9*u2 = 4v - 5 and closing bound on {dd_prefixes} "
              f"deep-deep prefixes", ok)

    # -- C6: X4 trick and the sharper doubling form.
    ok = True
    for bits in (7, 62, 200, 400):
        for _ in range(10):
            x = rng.getrandbits(bits) | (1 << (bits - 1))
            if x < 8:
                continue
            h0, k0 = hop(x), x.bit_length() - 1
            for l in (1, 2, 3):
                y = x << (2 * l)
                ok = ok and hop(y) == h0
                ok = ok and y.bit_length() - 1 == k0 + 2 * l
            ok = ok and hop(x << 1) == h0                  # sharper: 2x
    check(ch, "C6 hop(4^l x) = hop(x), k up by 2l (random to 400 bits); "
              "sharper hop(2x) = hop(x) also holds", ok)

    bad = [label for label, o in ch if not o]
    print(f"\nleg C: {len(ch) - len(bad)}/{len(ch)} checks pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
