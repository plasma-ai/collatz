#!/usr/bin/env python3
"""Residue-increment probe for the dead RC-cap face: the identification
(IDENT), the parity lock on genuine seeds, the v_2(q_{r_i}) sweep over
H1-admissible gap-one schedules, and the exact archimedean corridor
comparisons -- with two mutation controls that must fire.

Standard library only; exact integer arithmetic throughout; deterministic
(no RNG, no time, no floats in any decision -- floats appear only in
reporting fractions).  All (q_N, h_N) come from direct Euclidean division
(modular inverse), never from the one-step lift table, so every identity
checked here is independent of the table's derivation.

Definitions (the face's dictionary):
  2^N x_N = 3^{O_N} n + C_N,  C_0 = 0            (cylinder identity)
  A_N = C_N + 2^N = 3^{O_N} h_N + 2^N q_N,  0 <= q_N < 3^{O_N}
  x_N + 1 = q_N + 3^{O_N} k_N,  n + h_N = 2^N k_N (supply ledger)
  R_N = nu(w) mod 2^N                             (least representative)

What is checked (assertions; any failure exits nonzero):
  A. (IDENT) on genuine seeds 27, 703, 26623, 3397045351, 2^61-27:
     -h_N == nu(w) (mod 2^N) and -h_N < 2^N at EVERY clock;
     (-h_N == R_N) <=> (h_N <= 0) at EVERY clock; R-jump set == supp(n);
     the LOCAL coincidence theorem -- at every N with h_N <= 0 and
     h_{N+1} <= 0, h jumps at N iff bit_N(n) = 1 -- with zero violations;
     and from the final nonpositive-h stretch on, the h-jump set == supp(n)
     exactly.  h_N <= 0 is NOT persistent from its first clock: the probe
     pins the witness (n = 2^61-27 has h_2 = -1, a maximal-pin wrap at the
     even letter w_2, h_3 = +3 > 0, and its h-jump at clock 3 has NO seed
     bit there), so the naive "coincide from the first h<=0 clock onward"
     reading is refuted and only the local form is a theorem.
  B. Parity lock on the same seeds: the lock (q_N even at odd letters, odd
     at even letters) engages exactly at the absorption clock N_0, with
     N_0 <= bit_length(n+1) + 2, and lim h = -n recovers the seed from the
     word alone.
  C. Sweep: 56 H1-admissible gap-one schedules (start depths 3, 4, 6, 9,
     14, 21, 33, 52 x ratios 9/8, 5/4, 4/3, 7/5, 3/2, 8/5, 5/3), all score
     drops Delta_i > 0, 444 measured run starts: largest lock margin
     max_i (v_2(q_{r_i}) - d_i) == -2, largest v_2(q_r) == 8, histogram
     {0: 214, 1: 128, 2: 54, 3: 20, 4: 14, 5: 10, 6: 3, 8: 1}.
  D. Corridor, exact: for every admissible ratio p/q the lock's necessary
     size condition 2^{d} < 3^{O} holds asymptotically
     (2^{p-q} < 3^q for all seven ratios), while the beyond-threshold
     control ratio 8/3 fails it (2^5 > 3^3) -- the threshold
     rho < 1 + log2(3) is real and every corner sign is an integer power
     comparison; no floating log anywhere.
  E. Mutations (both must fire):
     M1 wrong-sign identification (+h_N in place of -h_N) fails at almost
     every clock on every genuine seed and on word-level R_N checks;
     M2 depth-shuffled schedule changes the word-determined pin data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

FAILURES: list[str] = []


def check(label: str, got, want) -> None:
    ok = got == want
    print(f"  [{'OK ' if ok else 'FAIL'}] {label}: got {got!r}"
          + ("" if ok else f", want {want!r}"), flush=True)
    if not ok:
        FAILURES.append(label)


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def carries(bits):
    """C_N, O_N for N = 0..len(bits) from the map's own recurrence."""
    Cs, Os, C, O = [0], [0], 0, 0
    for N, w in enumerate(bits):
        if w:
            C = 3 * C + (1 << N)
            O += 1
        Cs.append(C)
        Os.append(O)
    return Cs, Os


def divide(N: int, C: int, O: int):
    """(q_N, h_N) by direct Euclidean division -- the definition."""
    M = 3 ** O
    A = C + (1 << N)
    if M == 1:
        return 0, A
    q = (A * pow(1 << N, -1, M)) % M
    num = A - (1 << N) * q
    assert num % M == 0, (N, C, O)
    return q, num // M


def word_quotients(bits):
    Cs, Os = carries(bits)
    return [divide(N, Cs[N], Os[N]) for N in range(len(bits) + 1)], Os


def make_word(depths, gaps=None):
    if gaps is None:
        gaps = [1] * len(depths)
    bits, starts = [], []
    for d, g in zip(depths, gaps):
        starts.append(len(bits))
        bits += [1] * d + [0] * g
    return bits, starts


def orbit_word(n: int):
    """Parity word of n's Terras orbit until the first repeated state."""
    xs, seen, x = [], {}, n
    while x not in seen:
        seen[x] = len(xs)
        xs.append(x)
        x = T(x)
    return [v & 1 for v in xs]


def supp(n: int):
    return {i for i in range(n.bit_length()) if (n >> i) & 1}


# --------------------------------------------------------------------------
# A + B: (IDENT) and the parity lock on genuine positive seeds
# --------------------------------------------------------------------------
GENUINE = (27, 703, 26623, 3397045351, 2 ** 61 - 27)

# per seed: (N_0, |J|, last h-jump, first clock of the FINAL h<=0 stretch,
#            clocks with h_N > 0 past the FIRST h<=0 clock)
LOCK_RECORD = {
    27: (5, 3, 4, 3, ()),
    703: (10, 3, 9, 7, ()),
    26623: (15, 3, 14, 12, ()),
    3397045351: (32, 16, 31, 4, ()),
    2 ** 61 - 27: (61, 59, 60, 4, (3,)),
}


def section_ab(report):
    print("\n## A+B  (IDENT) + parity lock on genuine seeds", flush=True)
    rec = {}
    for n in GENUINE:
        bits = orbit_word(n)
        L = len(bits)
        qh, _ = word_quotients(bits)
        hs = [h for _, h in qh]
        # (IDENT): congruence, strict bound, equality criterion, every clock
        for N in range(L + 1):
            assert (n + hs[N]) % (1 << N) == 0, (n, N)      # -h == nu mod 2^N
            assert -hs[N] < (1 << N), (n, N)                # -h_N < 2^N always
            assert ((-hs[N]) == (n % (1 << N))) == (hs[N] <= 0), (n, N)
        # jump sets
        J = [N for N in range(L) if hs[N + 1] != hs[N]]
        RJ = [N for N in range(L) if (n % (1 << (N + 1))) != (n % (1 << N))]
        assert set(RJ) == supp(n), n                        # R-jumps = supp(n)
        # LOCAL coincidence theorem: h_N <= 0 and h_{N+1} <= 0 at N makes
        # (jump at N) <=> (bit N of n) -- zero violations allowed
        assert all((hs[N + 1] != hs[N]) == (N in supp(n))
                   for N in range(L)
                   if hs[N] <= 0 and hs[N + 1] <= 0), n
        # persistence is NOT a theorem: record the bounce clocks explicitly
        c = next(N for N in range(L + 1) if hs[N] <= 0)
        bounce = tuple(N for N in range(c, L + 1) if hs[N] > 0)
        stable = max(N for N in range(L + 1) if hs[N] > 0) + 1
        assert {N for N in J if N >= stable} \
            == {N for N in supp(n) if N >= stable}, n
        # parity lock engages exactly at absorption
        N0 = next(N for N in range(L + 1)
                  if all(hs[M] == -n for M in range(N, L + 1)))
        assert N0 <= (n + 1).bit_length() + 2, n
        locked = all((qh[N][0] % 2) != bits[N] for N in range(N0, L))
        assert locked, n
        want_N0, want_J, want_last, want_stable, want_bounce = LOCK_RECORD[n]
        check(f"n={n}: (N_0, |J|, last jump, final h<=0 stretch, bounces)",
              (N0, len(J), J[-1], stable, bounce),
              (want_N0, want_J, want_last, want_stable, want_bounce))
        check(f"n={n}: lim h == -n", hs[-1], -n)
        rec[str(n)] = dict(N0=N0, jumps=len(J), last_jump=J[-1],
                           stable_from=stable, bounce=list(bounce),
                           word_len=L)
    report["genuine"] = rec


# --------------------------------------------------------------------------
# C: the v_2(q_r) sweep over H1-admissible gap-one schedules
# --------------------------------------------------------------------------
D0S = (3, 4, 6, 9, 14, 21, 33, 52)
RATIOS = ((9, 8), (5, 4), (4, 3), (7, 5), (3, 2), (8, 5), (5, 3))


def schedule(d0, p, q, runs=9, cap=4000):
    depths = [d0]
    while len(depths) < runs:
        nxt = (p * depths[-1]) // q
        if nxt <= depths[-1]:
            nxt = depths[-1] + 1
        depths.append(nxt)
    if sum(depths) + len(depths) > cap:
        depths = [d for i, d in enumerate(depths)
                  if sum(depths[:i + 1]) + i + 1 <= cap]
    return depths


def sweep_family(depths):
    """v_2(q) at every run start (None for q == 0, never seen)."""
    bits, starts = make_word(depths)
    qh, _ = word_quotients(bits)
    return [v2(qh[r][0]) if qh[r][0] else None for r in starts]


def section_c(report):
    print("\n## C  lock-margin sweep (56 gap-one schedules)", flush=True)
    hist, total, worst, best, rows = {}, 0, None, -1, 0
    for d0 in D0S:
        for p, q in RATIOS:
            depths = schedule(d0, p, q)
            if len(depths) < 4:
                continue
            drops = [5 * depths[i] + 2 - 3 * depths[i + 1]
                     for i in range(len(depths) - 1)]
            assert all(d > 0 for d in drops), (d0, p, q)    # H1-admissible
            vs = sweep_family(depths)
            for i in range(1, len(depths)):
                vi = vs[i]
                assert vi is not None, (d0, p, q, i)
                hist[vi] = hist.get(vi, 0) + 1
                total += 1
                m = vi - depths[i]
                worst = m if worst is None else max(worst, m)
                best = max(best, vi)
            rows += 1
    check("schedules", rows, 56)
    check("run starts measured (i>=1)", total, 444)
    check("largest lock margin (needs >= 0 to lock)", worst, -2)
    check("largest v_2(q_r)", best, 8)
    check("v_2 histogram", dict(sorted(hist.items())),
          {0: 214, 1: 128, 2: 54, 3: 20, 4: 14, 5: 10, 6: 3, 8: 1})
    report["sweep"] = dict(schedules=rows, run_starts=total,
                           largest_margin=worst, largest_v2=best,
                           histogram={str(k): v for k, v in sorted(hist.items())})


# --------------------------------------------------------------------------
# D: the corridor, by exact integer power comparison only
# --------------------------------------------------------------------------
def section_d(report):
    print("\n## D  archimedean corridor (exact power comparisons)", flush=True)
    # ratio p/q: size condition 2^{d} < 3^{O} asymptotically iff 2^{p-q} < 3^q
    inside = {f"{p}/{q}": (1 << (p - q)) < 3 ** q for p, q in RATIOS}
    check("size condition holds at all seven corridor ratios",
          all(inside.values()), True)
    # the corridor bound itself: rho <= 5/3 and 5/3 < 1 + log2 3 <=> 4 < 27
    check("5/3 inside threshold (2^2 < 3^3)", (1 << 2) < 3 ** 3, True)
    # the threshold is real: 8/3 > 1 + log2 3 fails the condition (2^5 > 3^3)
    check("beyond-threshold control 8/3 fails (2^5 > 3^3)",
          (1 << 5) > 3 ** 3, True)
    report["corridor"] = dict(inside=inside,
                              threshold_control_fires=(1 << 5) > 3 ** 3)


# --------------------------------------------------------------------------
# E: mutation controls -- both must fire
# --------------------------------------------------------------------------
def section_e(report):
    print("\n## E  mutation controls", flush=True)
    # M1: wrong-sign identification (+h_N in place of -h_N)
    m1 = 0
    m1_clocks = 0
    for n in GENUINE:
        bits = orbit_word(n)
        qh, _ = word_quotients(bits)
        for N in range(1, len(bits) + 1):
            m1_clocks += 1
            if (n - qh[N][1]) % (1 << N) != 0:              # +h != nu mod 2^N
                m1 += 1
    check("M1 wrong-sign identification fails somewhere", m1 > 0, True)
    print(f"        ({m1} of {m1_clocks} clocks reject the wrong sign)")
    # word-level R_N form on one sweep family
    depths = schedule(9, 3, 2)
    bits, _ = make_word(depths)
    qh, _ = word_quotients(bits)
    Cs, Os = carries(bits)
    L = len(bits)
    nu = (-Cs[L] * pow(3 ** Os[L], -1, 1 << L)) % (1 << L)
    ok_right = all((nu + qh[N][1]) % (1 << N) == 0 for N in range(L + 1))
    m1w = sum(1 for N in range(1, L + 1) if (nu - qh[N][1]) % (1 << N) != 0)
    check("word-level R_N == -h_N mod 2^N at every clock", ok_right, True)
    check("M1 word-level wrong sign fails somewhere", m1w > 0, True)
    # M2: depth shuffle changes the word-determined pin data
    shuffled = list(depths)
    shuffled[1], shuffled[2] = shuffled[2], shuffled[1]
    check("M2 depth-shuffled pin data differs",
          sweep_family(shuffled) != sweep_family(depths), True)
    report["mutations"] = dict(
        wrong_sign_failures=m1, wrong_sign_clocks=m1_clocks,
        word_level_wrong_sign_failures=m1w,
        shuffle_fires=sweep_family(shuffled) != sweep_family(depths))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", type=Path,
                    default=Path(__file__).resolve().parent / "out")
    args = ap.parse_args()
    report: dict = {}
    section_ab(report)
    section_c(report)
    section_d(report)
    section_e(report)
    verdict = "RESIDUE-INCREMENT-OK" if not FAILURES else "FAILED"
    report["verdict"] = verdict
    report["failures"] = FAILURES
    args.output_dir.mkdir(parents=True, exist_ok=True)
    out = args.output_dir / "residue_lock.json"
    blob = json.dumps(report, indent=1, sort_keys=True)
    out.write_text(blob + "\n")
    print(json.dumps({"output": str(out),
                      "residue_lock.json": hashlib.sha256(
                          (blob + "\n").encode()).hexdigest(),
                      "verdict": verdict}))
    raise SystemExit(0 if not FAILURES else 1)


if __name__ == "__main__":
    main()
