#!/usr/bin/env python3
"""Independent verification of the five-state base-3/2 halving realizer
(the derivation's A1-B4, C1, and the strengthenings C3-C5).

Third independent implementation: shares no code with main.py or the other
util legs; everything below is rebuilt from the printed definitions in
derivation.md:

  canonical expansion  a_k = 2*N_k mod 3,  N_{k+1} = (2*N_k - a_k)/3
  doubling law (D)     b = 2*(a+c) mod 3,  c' = (2*c + 2*a - b)/3
  inverse law          a = (2*b - c) mod 3, same c' formula
  raw acceptance       split at k accepts iff the unread input suffix
                       equals <c_k>  (checked at EVERY k by definition,
                       not only in the last-two window)
  strict machine S     states (c, z), cap-2 zero withholding, per (S)

Values are exact integers throughout: W(u) = 2^len(u) * [u]_{3/2} is an
integer, so [in] = 2[out] and [out] = N'/2 become integer identities.

Named predicates (any failure exits 1 with the predicate named):
  R1_LAW        nine doubling transitions satisfy 3c'+b = 2(a+c); carry
                closure is exactly {0,1,2}; the inverse law is total on
                {0,1,2}^2 and inverts doubling in all nine cases
  R2_LEMMA_A    word-level doubling: run(<n>) . <c_m> == <2n>; invariant
                N' = 2N + c at every position; emitted digits canonical;
                c_m in {1,2} for n > 0
  R3_LEMMA_B    all raw splits enumerated by definition; value identity
                [in] = 2[out] at EVERY split; exactly one split output in
                L (membership = integral value AND word == canon(value));
                that output == <n>; odd inputs: every split value = N'/2
                (non-integral), no output in L
  R4_C5_WINDOW  every raw split k satisfies len(input) - k <= 2, and the
                split count is <= 3
  R5_OFFSET     len<2n> - len<n> == len<c_m> in {1,2} for n > 0; both
                offsets attained over the tested set
  R6_STRICT_SEQ S(<2n>) == <n>; running lag <= 2 always; lag 2 attained;
                the cap-1 variant of S FAILS at n = 4 and the cap-0
                variant FAILS at n = 1 (computed, never hardcoded)

Coverage (default): exhaustive n = 0..250000 (past both predecessors'
bounds of 50000 and 200000); 3^j, 2*3^j, 3^j +/- 1 for j <= 80; 2^k and
2^k - 1 for k <= 256; 12 fixed-seed randoms at each of 128/512/1024 bits;
300 shortcut-orbit positions of each of 27, 703, 26623, 2^300 + 27.
Runtime: ~1-3 minutes full; --quick caps the exhaustive range at 2000.
Deterministic (fixed RNG seed 109); exact integer arithmetic only.
"""

import argparse
import random
import sys


def canon(n):
    """LSD-first canonical base-3/2 word of the nonnegative integer n."""
    w = []
    while n:
        a = (2 * n) % 3
        w.append(a)
        n = (2 * n - a) // 3
    return tuple(w)


def wint(u):
    """Integer W(u) = 2^len(u) * [u]_{3/2} = sum a_j 3^j 2^(len-1-j)."""
    t, p3 = 0, 1
    for a in u:
        t = 2 * t + a * p3
        p3 *= 3
    return t


def in_L(u):
    """True L_{3/2} membership: integral value whose canonical word is u."""
    w = wint(u)
    m = len(u)
    return w % (1 << m) == 0 and canon(w >> m) == tuple(u)


def double_step(c, a):
    b = (2 * (a + c)) % 3
    return b, (2 * c + 2 * a - b) // 3


def inv_step(c, b):
    a = (2 * b - c) % 3
    return a, (2 * c + 2 * a - b) // 3


CANON_C = {0: (), 1: (2,), 2: (1, 2)}   # <0>, <1>, <2> per (T)


def fail(pred, detail):
    print(f"{pred}=FAIL {detail}")
    print("STATUS=FAIL")
    sys.exit(1)


def r1_law(step=None):
    step = step or double_step
    reach = {0}
    frontier = [0]
    while frontier:
        c = frontier.pop()
        for a in range(3):
            b, c2 = step(c, a)
            if not (3 * c2 + b == 2 * a + 2 * c and b in (0, 1, 2)):
                fail("R1_LAW", f"identity/range fails at c={c} a={a}")
            if c2 not in reach:
                reach.add(c2)
                frontier.append(c2)
    if reach != {0, 1, 2}:
        fail("R1_LAW", f"carry closure {sorted(reach)} != [0,1,2]")
    for c in range(3):
        for a in range(3):
            b, c2 = step(c, a)
            if inv_step(c, b) != (a, c2):
                fail("R1_LAW", f"inversion fails at c={c} a={a}")
    for c in range(3):
        for b in range(3):
            if inv_step(c, b)[1] not in (0, 1, 2):
                fail("R1_LAW", f"inverse not total-in-range at c={c} b={b}")
    return {"transitions": 9, "closure": sorted(reach)}


def check_double(n, un, w2n):
    """Lemma A on one n: word-level output, invariant, canonical digits."""
    N, NP, c = n, 2 * n, 0
    out = []
    for a in un:
        if NP != 2 * N + c:
            fail("R2_LEMMA_A", f"invariant fails at n={n}")
        if a != (2 * N) % 3:
            fail("R2_LEMMA_A", f"input digit not canonical at n={n}")
        b, c = double_step(c, a)
        if b != (2 * NP) % 3:
            fail("R2_LEMMA_A", f"emitted digit not canonical for N' at n={n}")
        out.append(b)
        N, NP = (2 * N - a) // 3, (2 * NP - b) // 3
    if N != 0 or NP != c:
        fail("R2_LEMMA_A", f"terminal remainder wrong at n={n}")
    if n > 0 and c not in (1, 2):
        fail("R2_LEMMA_A", f"terminal carry {c} not in {{1,2}} at n={n}")
    if tuple(out) + CANON_C[c] != w2n:
        fail("R2_LEMMA_A", f"output word != <2n> at n={n}")
    return c


def raw_splits(w):
    """All raw accepting splits of input w, by the definition of acceptance."""
    res = []
    c = 0
    out = []
    L = len(w)
    for k in range(L + 1):
        if tuple(w[k:]) == CANON_C[c]:
            res.append((k, tuple(out)))
        if k < L:
            a, c = inv_step(c, w[k])
            out.append(a)
    return res


def check_splits(w, np_val, expect_out):
    """Lemma B + C5 on canonical input w of value N' = np_val.

    expect_out is <N'/2> when N' is even, else None (odd exclusion)."""
    splits = raw_splits(w)
    w_in = wint(w)
    L = len(w)
    l_outputs = []
    for k, out in splits:
        if w_in != wint(out) << (L + 1 - k):
            fail("R3_LEMMA_B", f"value identity fails at N'={np_val} k={k}")
        if L - k > 2:
            fail("R4_C5_WINDOW", f"split outside window at N'={np_val} k={k}")
        if expect_out is None and k >= 1 and wint(out) != np_val << (k - 1):
            fail("R3_LEMMA_B", f"odd split value != N'/2 at N'={np_val} k={k}")
        if in_L(out):
            l_outputs.append(out)
    if len(splits) > 3:
        fail("R4_C5_WINDOW", f"{len(splits)} splits at N'={np_val}")
    if expect_out is None:
        if l_outputs:
            fail("R3_LEMMA_B", f"odd input has L-output at N'={np_val}")
    else:
        if len(l_outputs) != 1:
            fail("R3_LEMMA_B", f"{len(l_outputs)} L-outputs at N'={np_val}")
        if l_outputs[0] != expect_out:
            fail("R3_LEMMA_B", f"L-output != <n> at N'={np_val}")
    return len(splits)


def s_run(w, cap=2):
    """The strict sequential machine S of C3 (states (c, z), no final fn)."""
    c, z = 0, 0
    out = []
    maxlag = 0
    for i, b in enumerate(w):
        a, c = inv_step(c, b)
        if a != 0:
            out.extend([0] * z)
            out.append(a)
            z = 0
        elif z < cap:
            z += 1
        else:
            out.append(0)
        maxlag = max(maxlag, (i + 1) - len(out))
    return tuple(out), maxlag


def sample_set(exhaustive, rng):
    ns = set(range(exhaustive + 1))
    for j in range(81):
        p = 3 ** j
        ns.update((p, 2 * p, p + 1))
        if p > 1:
            ns.add(p - 1)
    for k in range(1, 257):
        q = 2 ** k
        ns.update((q, q - 1))
    for bits in (128, 512, 1024):
        for _ in range(12):
            ns.add(rng.getrandbits(bits) | (1 << (bits - 1)))
    for seed in (27, 703, 26623, 2 ** 300 + 27):
        x = seed
        for _ in range(300):
            ns.add(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    return sorted(ns)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exhaustive", type=int, default=250000)
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    exhaustive = 2000 if args.quick else args.exhaustive

    print(f"R1_LAW=PASS {r1_law()}")

    rng = random.Random(109)
    ns = sample_set(exhaustive, rng)
    offsets = {}
    lags = {}
    split_census = {}
    odd_count = 0
    for n in ns:
        un, w2n = canon(n), canon(2 * n)
        cm = check_double(n, un, w2n)
        if n > 0:
            d = len(w2n) - len(un)
            if d != len(CANON_C[cm]) or d not in (1, 2):
                fail("R5_OFFSET", f"offset {d} != len<c_m> at n={n}")
            offsets[d] = offsets.get(d, 0) + 1
        sc = check_splits(w2n, 2 * n, un)
        split_census[sc] = split_census.get(sc, 0) + 1
        out, lag = s_run(w2n)
        if out != un:
            fail("R6_STRICT_SEQ", f"S(<2n>) != <n> at n={n}")
        if lag > 2:
            fail("R6_STRICT_SEQ", f"lag {lag} > 2 at n={n}")
        lags[lag] = lags.get(lag, 0) + 1
        if n % 2:
            odd_count += 1
            check_splits(un, n, None)
    print(f"R2_LEMMA_A=PASS {{'tested': {len(ns)}}}")
    print(f"R3_LEMMA_B=PASS {{'even_inputs': {len(ns)}, "
          f"'odd_inputs': {odd_count}}}")
    print(f"R4_C5_WINDOW=PASS {{'split_count_census': {split_census}}}")
    if set(offsets) != {1, 2}:
        fail("R5_OFFSET", f"offsets attained: {sorted(offsets)}")
    print(f"R5_OFFSET=PASS {{'offset_census': {offsets}}}")
    if 2 not in lags:
        fail("R6_STRICT_SEQ", "lag 2 never attained")
    out1, _ = s_run(canon(8), cap=1)
    out0, _ = s_run(canon(2), cap=0)
    if out1 == canon(4):
        fail("R6_STRICT_SEQ", "cap-1 variant did NOT fail at n=4")
    if out0 == canon(1):
        fail("R6_STRICT_SEQ", "cap-0 variant did NOT fail at n=1")
    print(f"R6_STRICT_SEQ=PASS {{'lag_census': {lags}, "
          f"'cap1_emits_at_4': {out1!r}, 'cap0_emits_at_1': {out0!r}}}")

    # Instrument honesty: an armed self-mutation must flip a named predicate.
    def bad_step(c, a):
        b, c2 = double_step(c, a)
        return b, c2 + (1 if (c, a) == (1, 1) else 0)
    flipped = False
    import contextlib
    import io
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            r1_law(step=bad_step)
    except SystemExit:
        flipped = "R1_LAW=FAIL" in buf.getvalue()
    if not flipped:
        print("MUT_LAW=NOT-FLIPPED")
        print("STATUS=FAIL")
        sys.exit(1)
    print("MUT_LAW=FLIPPED R1_LAW")
    print(f"BOUNDS={{'exhaustive': {exhaustive}, 'total_tested': {len(ns)}, "
          f"'largest_bits': {max(ns).bit_length()}, 'seed': 109}}")
    print("STATUS=PASS")


if __name__ == "__main__":
    main()
