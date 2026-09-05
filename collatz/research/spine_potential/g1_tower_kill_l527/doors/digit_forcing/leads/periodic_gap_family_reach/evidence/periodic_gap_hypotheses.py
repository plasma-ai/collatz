#!/usr/bin/env python3
"""THEOREM Y1's battery — do the door's standing hypotheses survive
nonconstant gaps?

THEOREM Y2(1) shows the raw series of W_{D,g} admits a finite
integer Mahler grammar exactly when the gap sequence g is eventually
periodic.  L699 then forces irrationality of nu -- BUT ONLY IF W_{D,g} also
carries the door's standing hypotheses, which L696 establishes for CONSTANT
gaps only.  This driver tests those hypotheses on nonconstant gaps.

Definitions encoded live:

  * L577 row (`collatz/lemmas.md:432`) -- anchors, score B_k = 3 a_k - 2 k,
    pd at k iff B_k = max_{j>=k} B_j; restricted to anchors pd is positional.
    Clearance Q_r = max(0, max_{anchors rho>e}[3 a_rho - 2(rho - e)]),
    e = exit of r.  H1 in the TENDING form holds IFF Q_r -> infinity along
    pd anchors.
  * L601 row (`collatz/lemmas.md:454`) -- C_{N+1} = 3^{w_N} C_N + w_N 2^N,
    P_N = 3^{O_N}/2^N, C_N = 3^{O_N} S_N, DIV* :== P_N (1+S_N) -> infinity.
    Note P_N(1+S_N) = (3^{O_N} + C_N)/2^N = Lambda_N / 2^N.
  * L698 row (`collatz/lemmas.md:481`) -- for an all-one window of length d at
    time t: Lambda_t = 3^{O_t} + C_t and deficit
    delta(t,d) = floor(log2 Lambda_t) - t - d;  sub-critical means
    limsup(-delta) < infinity.

PREDICATES ARE ASYMPTOTIC, NOT MONOTONE.  A monotone-growth predicate is
FALSE even on the filed constant-gap control -- the
deficit zigzags between the two runs of each doubled pair and DIPS for many
blocks before it rises.  The binding subsequence is the even one, whose
surplus per doubled pair is only  2*log2(3) - 3 = log2(9/8) = 0.16992...,
i.e. exactly L698's `3^2 > 2^3` threshold.  That small constant is why the
crossover is late.  The corrected predicates below test what the mathematics
actually says: each parity subsequence eventually increases and diverges.

All integer arithmetic.  floor(log2 X) is X.bit_length() - 1 -- exact.
"""

from __future__ import annotations

import sys

REPORT: list[str] = []
CHECKS = 0
FAILURES: list[str] = []


def check(ok: bool, name: str) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILURES.append(name)


def say(line: str = "") -> None:
    REPORT.append(line)


def wgap(D: int, gaps: list[int]) -> tuple[list[int], list[int]]:
    """Run lengths and run start times of W_{D,g}."""
    n = len(gaps) + 1
    runs = [D * (1 << (i // 2)) for i in range(n)]
    starts, t = [], 0
    for i, d in enumerate(runs):
        starts.append(t)
        t += d
        if i < len(gaps):
            t += gaps[i]
    return runs, starts


def pd_flags(B: list[int]) -> list[bool]:
    """rho_i pd iff B_i >= B_j for every later anchor j (L577(B))."""
    out = [False] * len(B)
    running = None
    for i in range(len(B) - 1, -1, -1):
        out[i] = running is None or B[i] >= running
        running = B[i] if running is None else max(running, B[i])
    return out


def prefix_state(runs: list[int], gaps: list[int]) -> tuple[list[int], list[int]]:
    """Lambda_t = 3^{O_t} + C_t and O_t at every time t, computed incrementally.

    C_{t+1} = 3^{w_t} C_t + w_t 2^t  and  pow3_t = 3^{O_t}, both by one
    multiplication per step -- no repeated exponentiation.
    """
    lam, O = [], []
    C, p3, o, t = 0, 1, 0, 0
    for i, d in enumerate(runs):
        for _ in range(d):
            lam.append(p3 + C)
            O.append(o)
            C = 3 * C + (1 << t)
            p3 *= 3
            o += 1
            t += 1
        if i < len(gaps):
            for _ in range(gaps[i]):
                lam.append(p3 + C)
                O.append(o)
                t += 1
    lam.append(p3 + C)
    O.append(o)
    return lam, O


def eventually_increasing(seq: list[int], tail: int) -> bool:
    """seq is strictly increasing over its last `tail` entries."""
    s = seq[-tail:]
    return all(s[k] < s[k + 1] for k in range(len(s) - 1))


def analyse(D: int, gaps: list[int], label: str) -> None:
    runs, starts = wgap(D, gaps)
    n = len(runs)
    B = [3 * d - 2 * t for d, t in zip(runs, starts)]
    pd = pd_flags(B)
    Q = []
    for i, (d, t) in enumerate(zip(runs, starts)):
        e = t + d
        Q.append(max([0] + [B[j] + 2 * e for j in range(i + 1, n)]))
    lam, _O = prefix_state(runs, gaps)

    # --- (i) pd inventory ---------------------------------------------------
    # every even-index run is pd; odd run 2m+1 is pd iff D*2^m <= 2*g_(2m+1)
    check(all(pd[i] for i in range(0, n - 1, 2)), f"[{label}] even runs all pd")
    got = [i for i in range(1, n - 1, 2) if pd[i]]
    want = [i for i in range(1, n - 1, 2) if D * (1 << (i // 2)) <= 2 * gaps[i]]
    check(got == want, f"[{label}] odd-run pd set == (D*2^m <= 2 g_(2m+1))")

    # --- (ii) H1 (TENDING): Q_r -> infinity along pd anchors ----------------
    Qpd = [Q[i] for i in range(n - 1) if pd[i]]
    check(eventually_increasing(Qpd, 6) and Qpd[-1] > 8 * Qpd[len(Qpd) // 2],
          f"[{label}] H1: Q_r diverges along pd anchors")
    # closed form (THEOREM Y1(b)) for a pd even anchor 2m once
    # D*2^m > 2 g_(2m+1):   Q_(2m) = 4 D 2^m - 2 (g_2m + g_(2m+1))
    cf = 0
    for m in range(1, (n - 2) // 2):
        i = 2 * m
        if i + 2 >= n or D * (1 << m) <= 2 * gaps[i + 1]:
            continue
        check(Q[i] == 4 * D * (1 << m) - 2 * (gaps[i] + gaps[i + 1]),
              f"[{label}] closed-form Q at even anchor {i}")
        cf += 1

    # --- (iii) DIV*: Lambda_N / 2^N -> infinity -----------------------------
    # exact integer surrogate: floor(log2 Lambda_N) - N -> +infinity
    div = [lam[N].bit_length() - 1 - N for N in range(len(lam))]
    blockmin = [min(div[starts[i]:starts[i] + runs[i] + 1]) for i in range(n)]
    check(eventually_increasing(blockmin, 6) and blockmin[-1] > 0,
          f"[{label}] DIV*: per-block minimum of log2(P_N(1+S_N)) diverges")

    # --- (iv) sub-criticality: delta -> +infinity on cofinal windows --------
    delta = [(lam[t].bit_length() - 1) - t - d for d, t in zip(runs, starts)]
    even, odd = delta[0::2], delta[1::2]
    check(eventually_increasing(even, 5) and even[-1] > 0,
          f"[{label}] deficit: even subsequence rises and turns positive")
    check(eventually_increasing(odd, 5) and odd[-1] > 0,
          f"[{label}] deficit: odd subsequence rises and turns positive")
    # the run START is the worst window inside its run
    for i in range(min(n, 10)):
        d, t = runs[i], starts[i]
        base = (lam[t].bit_length() - 1) - t - d
        for off in range(1, min(d, 32)):
            dv = (lam[t + off].bit_length() - 1) - (t + off) - (d - off)
            check(dv >= base, f"[{label}] run start is the worst window i={i}")
    cross = next((i for i in range(n) if all(v > 0 for v in delta[i:])), None)

    say(f"  {label}:  D={D}, gaps={gaps[:6]}{'...' if len(gaps) > 6 else ''}, "
        f"{n} runs")
    say(f"     pd anchors, first 12: "
        f"{[i for i in range(min(12, n - 1)) if pd[i]]}"
        f"    non-pd: {[i for i in range(min(12, n - 1)) if not pd[i]]}")
    say(f"     H1  Q_r along pd anchors (last 6): {Qpd[-6:]}   "
        f"[closed form verified at {cf} even anchors]")
    say(f"     DIV* floor-log2 P_N(1+S_N), per-block min (last 6): "
        f"{blockmin[-6:]}")
    say(f"     deficit delta at run starts: {delta}")
    say(f"     -> delta turns permanently positive at run i={cross} "
        f"(t={starts[cross]}) and diverges on both parities")


def main() -> int:
    say("DO THE DOOR'S HYPOTHESES SURVIVE NONCONSTANT GAPS?")
    say("(THEOREM Y1's exact-integer battery)")
    say()
    say("Binding surplus per doubled pair: 2*log2(3) - 3 = log2(9/8)")
    say("  = 0.1699250014...  -- exactly L698's `3^2 > 2^3` threshold at k=2.")
    say("  Each unit of gap costs one bit, so the deficit DIPS for the first")
    say("  several blocks and only then rises; the crossover index grows with")
    say("  the mean gap.  Sub-criticality is asymptotic, never uniform.")
    say()
    say("A. CONSTANT GAPS -- the FILED L696 case, as a control")
    analyse(1, [1] * 25, "g=1, D=1")
    analyse(2, [3] * 25, "g=3, D=2")
    say()
    say("B. ALTERNATING UNEQUAL GAPS -- THEOREM Y2(1): grammar-admitting at s=2")
    analyse(1, [2 if i % 2 == 0 else 5 for i in range(25)], "gaps (2,5), D=1")
    analyse(3, [7 if i % 2 == 0 else 1 for i in range(25)], "gaps (7,1), D=3")
    say()
    say("C. LONGER PERIODS -- THEOREM Y2(1): grammar-admitting at s = 2^t")
    analyse(1, [(1, 2, 4)[i % 3] for i in range(25)], "period (1,2,4), D=1")
    analyse(2, [(7, 2, 6, 1, 4)[i % 5] for i in range(25)],
            "period (7,2,6,1,4), D=2")
    say()
    say("D. BOUNDED BUT NON-PERIODIC -- separates the two halves: the")
    say("   hypotheses hold, but THEOREM Y2(1) says the GRAMMAR fails, so L699 does")
    say("   not apply.  Boundedness buys the hypotheses; periodicity buys")
    say("   the grammar.  They are independent requirements.")
    analyse(1, [3 if (int(round(i ** 0.5)) ** 2 == i) else 1 for i in range(25)],
            "square-spike gaps, D=1")
    say()
    say("E. MUTATION CONTROL -- gaps of the same order as the runs must BREAK")
    say("   the hypotheses; the control names the predicate that fails")
    D, gaps = 1, [1 << (i // 2 + 2) for i in range(21)]
    runs, starts = wgap(D, gaps)
    lam, _O = prefix_state(runs, gaps)
    dl = [(lam[t].bit_length() - 1) - t - d for d, t in zip(runs, starts)]
    check(not eventually_increasing(dl[0::2], 5) or dl[-1] < 0,
          "geometric gaps break sub-criticality")
    say(f"   gaps g_i = 2^(i//2+2), D=1:")
    say(f"     deficit at run starts: {dl}")
    say(f"     FAILING PREDICATE = 'delta(t,d) -> +infinity on cofinal all-one")
    say(f"     windows' (L698 sub-criticality).  It fails because G_i is no")
    say(f"     longer o(D 2^(i/2)): the zeros consume the log2(9/8) surplus.")
    say(f"     => BOUNDEDNESS of the gaps is load-bearing.  Eventual")
    say(f"     periodicity implies it, so THEOREM Y2's dividing line is safe -- but a")
    say(f"     filed statement must SAY bounded, not merely 'nonconstant'.")
    say()

    say("SCOPE")
    say("  Finite exact-integer support for the general argument written up on")
    say("  the lead page.  No floats enter any decision: floor(log2 X) is")
    say("  X.bit_length()-1, and every Lambda_t = 3^{O_t} + C_t is an integer.")
    say(f"checks: {CHECKS}")
    say(f"failures: {len(FAILURES)}")
    for f in FAILURES:
        say(f"  FAILED: {f}")
    say("HYPOTHESIS DRIVER PASS" if not FAILURES else "HYPOTHESIS DRIVER FAIL")

    out = "\n".join(REPORT) + "\n"
    sys.stdout.write(out)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(out)
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    raise SystemExit(main())
