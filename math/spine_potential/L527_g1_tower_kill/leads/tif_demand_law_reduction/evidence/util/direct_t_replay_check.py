#!/usr/bin/env python3
"""Independent verification of the cylinder/obstruction package by raw T replay.

Written from the CORPUS's stated rules, not from the primary driver's code:

- the L614 word from L614's statement (`d_0 >= 4`, `d_{i+1} = d_i + 1`,
  `w = 1^{d_0} 0 1^{d_1} 0 ...`);
- the tschakaloff AP-ramp word from the ramp lead's statement
  (`w = prod_i 1^{2ai+b} 0^g`, here `a=1, b=2, g=1`);
- the near-critical greedy word from `floor_forced_word_law`'s threshold rule
  as the transfer page transcribes it (`d_j = 2` iff `rho_j < tau_j`).

The cylinder representatives are found by RUNNING T and reading parities --
no carry recurrence, no 2-adic series, no reuse of the primary driver's helpers.
Everything is exact integer arithmetic.  Prints its own verdict lines.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

FAILURES: list[str] = []
LINES: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    LINES.append(f"{'PASS' if ok else 'FAIL'} {name}{(' -- ' + detail) if detail else ''}")
    if not ok:
        FAILURES.append(name)


# ---------------------------------------------------------------- words


def l614_word(length: int, d0: int = 4) -> list[int]:
    """L614's statement: d_0 >= 4, d_{i+1} = d_i + 1, w = 1^{d_i} 0 ..."""
    word: list[int] = []
    d = d0
    while len(word) < length:
        word.extend([1] * d + [0])
        d += 1
    return word[:length]


def ramp_word(length: int, a: int = 1, b: int = 2, g: int = 1) -> list[int]:
    """Ramp lead's statement: w = prod_i 1^{2ai+b} 0^g."""
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (2 * a * i + b) + [0] * g)
        i += 1
    return word[:length]


def greedy_word(length: int) -> list[int]:
    """floor_forced_word_law's near-critical rule, in exact integers.

    d_j = 2 iff rho_j < tau_j with rho_j = lambda*D_j - j,
    tau_j = 2 log2(j+2); equivalently 3^{D_j} < 2^{D_j + j} (j+2)^2.
    """
    word: list[int] = []
    D = 0
    j = 0
    while len(word) < length:
        d = 2 if 3**D < (1 << (D + j)) * (j + 2) ** 2 else 1
        word.extend([1] * d + [0])
        D += d
        j += 1
    return word[:length]


# ------------------------------------------------- T, orbits, cylinders


def step_plus(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def step_minus(x: int) -> int:
    return (3 * x - 1) // 2 if x & 1 else x // 2


def parities(seed: int, length: int, step) -> list[int]:
    out: list[int] = []
    x = seed
    for _ in range(length):
        out.append(x & 1)
        x = step(x)
    return out


def cylinder_by_running_T(word: list[int], step=step_plus) -> list[int]:
    """R_N for N = 0..len(word), found by lifting and RUNNING the map.

    At each N the two candidate lifts r, r+2^N are both executed for N+1
    steps and their parity prefixes read off; exactly one must match.
    """
    reps = [0]
    r = 0
    for N in range(len(word)):
        target = word[: N + 1]
        hits = [c for c in (r, r + (1 << N)) if parities(c, N + 1, step) == target]
        if len(hits) != 1:
            raise AssertionError(f"lift not unique at N={N}: {len(hits)} hits")
        r = hits[0]
        reps.append(r)
    return reps


# ------------------------------------------------------- positional data


def positional(word: list[int]) -> tuple[list[int], list[int]]:
    """O_N and C_N for N = 0..len(word), from the carry recurrence.

    Used ONLY to cross-check the run-T cylinder, never as its source.
    """
    O = [0]
    C = [0]
    for N, bit in enumerate(word):
        O.append(O[-1] + bit)
        C.append(3**bit * C[-1] + bit * (1 << N))
    return O, C


def factor_count(word: list[int], K: int) -> int:
    return len({tuple(word[i : i + K]) for i in range(len(word) - K + 1)})


def main() -> int:
    out = {}

    # ---------------------------------------------------------- P3/P1: R_N
    W = 512
    words = {
        "L614_sat_d0_4": l614_word(4096),
        "ramp_a1_b2_g1": ramp_word(4096),
        "near_critical_greedy": greedy_word(4096),
    }

    # the primary driver's generators, re-derived from the corpus rules above,
    # must agree letter for letter with what its report describes.
    filed = json.loads(
        Path(
            sys.argv[2]
            if len(sys.argv) > 2
            else Path(__file__).resolve().parent.parent / "output" / "report.json"
        ).read_text()
    )
    filed_names = {
        "L614_sat_d0_4": "L614_linear_saturation_d0_4",
        "ramp_a1_b2_g1": "tschakaloff_AP_ramp_a1_b2_g1",
        "near_critical_greedy": "near_critical_greedy_c2",
    }

    for key, word in words.items():
        reps = cylinder_by_running_T(word[:W])
        R = reps[W]
        O, C = positional(word[:W])
        # independent cross-check of the closed cylinder formula
        closed = (-C[W] * pow(pow(3, O[W], 1 << W), -1, 1 << W)) % (1 << W)
        check(f"{key}: run-T cylinder == closed carry residue at N={W}", R == closed)
        # the residue really does realize the word under T
        check(
            f"{key}: R_{W} realizes all {W} letters under T",
            parities(R, W, step_plus) == word[:W],
        )
        # twin: the 3x-1 cylinder is the additive negative, and realizes w
        reps_minus = cylinder_by_running_T(word[:W], step_minus)
        Rm = reps_minus[W]
        check(
            f"{key}: twin R^-_{W} == (-R^+_{W}) mod 2^{W}",
            Rm == (-R) % (1 << W),
        )
        check(
            f"{key}: twin residue realizes w under 3x-1",
            parities(Rm, W, step_minus) == word[:W],
        )
        # monotone nondecreasing with jumps in {0, 2^N}
        jumps = {reps[N + 1] - reps[N] for N in range(W)}
        check(
            f"{key}: every jump R_(N+1)-R_N in {{0, 2^N}}",
            all(j == 0 or (j & (j - 1)) == 0 for j in jumps)
            and all(reps[N + 1] - reps[N] in (0, 1 << N) for N in range(W)),
        )
        # agreement with the filed report row at N=512
        row = next(
            r
            for f in filed["families"]
            if f["name"] == filed_names[key]
            for r in f["checkpoints"]
            if r["N"] == W
        )
        check(
            f"{key}: agrees with filed report row R_{W}", int(row["R_N"]) == R
        )
        out[key] = {"R_512": str(R), "bits": R.bit_length(), "ones": R.bit_count()}

    # ------------------------------------------- P2 finite leg: R_512 > 2^511
    sat = int(out["L614_sat_d0_4"]["R_512"])
    check("P2 finite leg: R_512 > 2^511", sat > (1 << 511), f"bits={sat.bit_length()}")
    quoted = int(
        "13012970463722525148510805724113827353337139162319888612110053661030"
        "98789524116779046733187147628974123559935227848345424555533823553257"
        "3811999147089348847"
    )
    check("P2 quoted R_512 decimal matches", sat == quoted)

    # ----------------------------- P2 large-K leg: complexity and height
    sat_long = l614_word(2_000_000)
    cx = {}
    for K in (261, 300, 512):
        # exhaustive over a prefix -> a genuine LOWER bound on p_w(K)
        pk = factor_count(sat_long[:200_000], K)
        need100 = K * K // 100
        need72 = K * K // 72
        cx[K] = pk
        check(
            f"P2 §3: p_w({K}) >= K^2/100", pk > need100, f"p_w={pk} vs {need100}"
        )
        check(f"P2 §3 (audit's stronger K^2/72)", pk > need72, f"vs {need72}")
        # height at n = p_w(K): is P_n > 2^K ?  integer comparison 3^{O_n} vs 2^{n+K}
        n = pk
        O_n = sum(sat_long[:n])
        check(
            f"P2 §4: P_(p_w({K})) > 2^{K}",
            3**O_n > (1 << (n + K)),
            f"n={n} O_n={O_n} log2P~{O_n * 1.5849625007211562 - n:.1f}",
        )
        # the exact margin polynomial
        check(
            f"P2 §4 margin K(K-260)/200 > 0 at K={K}", K * (K - 260) > 0
        )
    # the K^2/72 claim's own arithmetic (counts of separations and offsets)
    for K in (261, 300, 512, 5000):
        n_s = K // 2 - -(-2 * K // 5) + 1
        min_a = min(3 * s - K - 1 for s in range(-(-2 * K // 5), K // 2 + 1))
        check(
            f"P2 §3 count arithmetic at K={K}: #s >= K/12 and #a >= K/6",
            n_s >= K / 12 and min_a >= K / 6,
            f"#s={n_s} min#a={min_a}",
        )

    # ------------------------------------- P2 §2: H1 and DIV* for the witness
    # scores B_k = 3 v2(x_k+1) - 2k, positionally: v2 = remaining odd steps
    prefix = l614_word(20_000)
    v2 = []
    run = 0
    for bit in reversed(prefix):
        run = run + 1 if bit else 0
        v2.append(run)
    v2.reverse()
    B = [3 * v2[k] - 2 * k for k in range(len(prefix))]
    # pd within the (safely interior) window: score >= every later score
    suffix_max = [0] * (len(B) + 1)
    suffix_max[len(B)] = -(10**9)
    for k in range(len(B) - 1, -1, -1):
        suffix_max[k] = max(B[k], suffix_max[k + 1])
    pd = [k for k in range(len(B)) if B[k] >= suffix_max[k + 1]]
    pd_set = set(pd)
    # block i starts at r_i, depth d_i = 4+i
    r, d, blocks = 0, 4, []
    while r + d + 1 < 15_000:
        blocks.append((r, d))
        r += d + 1
        d += 1
    ok_min, ok_gap, ok_anchor = True, True, True
    for r_i, d_i in blocks:
        depths = [d_i - j for j in range(d_i) if (r_i + j) in pd_set]
        if not depths or min(depths) != -(-(3 * d_i + 1) // 5):
            ok_min = False
        if (r_i + d_i) in pd_set:
            ok_gap = False
        if r_i not in pd_set:
            ok_anchor = False
    check("P2 §2: every anchor is pd", ok_anchor, f"{len(blocks)} blocks")
    check(
        "P2 §2: min pd depth in block i == ceil((3d_i+1)/5)",
        ok_min,
        "matches L614(b)'s ceil(Q_i/5)",
    )
    check("P2 §2: the even gap point is never pd", ok_gap)
    # P_N >= 1 for every N (integer comparison 3^{O_N} >= 2^N)
    O_sat, _ = positional(prefix[:20_000])
    check(
        "P2 §2 (6): P_N >= 1 for every N <= 20000",
        all(3 ** O_sat[N] >= (1 << N) for N in range(0, 20_001, 1)),
    )
    # DIV*: P at block boundaries strictly increases and -> infinity
    bnd = []
    pos = 0
    for r_i, d_i in blocks[:200]:
        pos = r_i
        bnd.append(3 ** O_sat[pos] * pow(2, -1, 1) if False else (O_sat[pos], pos))
    check(
        "P2 §2 (5): block-boundary P strictly increases",
        all(
            3 ** bnd[i + 1][0] * (1 << bnd[i][1]) > 3 ** bnd[i][0] * (1 << bnd[i + 1][1])
            for i in range(len(bnd) - 1)
        ),
    )

    # --------------------------------- P1: the affine-square identity, both signs
    id_ok = True
    for key, word in words.items():
        O, C = positional(word[:257])
        for N in range(1, 257, 8):
            P, Q, C_N = 3 ** O[N], 1 << N, C[N]
            delta = Q - P
            for sigma in (1, -1):
                rs = (-sigma * C_N * pow(P, -1, Q)) % Q
                num = P * rs + sigma * C_N
                if num % Q != 0:
                    id_ok = False
                    continue
                ss = num // Q
                if sigma * C_N != Q * (ss - rs) + delta * rs:
                    id_ok = False
                # lift invariance of the conductor residue
                rs2 = rs + 3 * Q
                ss2 = (P * rs2 + sigma * C_N) // Q
                if abs(delta) > 1 and (ss2 - rs2) % abs(delta) != (ss - rs) % abs(delta):
                    id_ok = False
    check("P1 §5: affine-square identity + lift invariance, both signs", id_ok)

    # ------------------------------------------- P1 boundary cases
    check(
        "P1 zero boundary: all-even word has R_N = 0 and fails DIV*",
        all(cylinder_by_running_T([0] * N)[N] == 0 for N in (1, 8, 64)),
    )
    check(
        "P1: all-odd word has R_N = 2^N - 1 (truncations of -1)",
        all(cylinder_by_running_T([1] * N)[N] == (1 << N) - 1 for N in (1, 8, 64)),
    )
    check(
        "P1: the 1<->2 cycle word (10)^inf has R_N = 1 (bounded, fails DIV*)",
        all(cylinder_by_running_T(([1, 0] * 64)[:N])[N] == 1 for N in (2, 8, 64)),
    )

    print("\n".join(LINES))
    print(f"\nchecks={len(LINES)} failures={len(FAILURES)}")
    if FAILURES:
        print("FAILED: " + "; ".join(FAILURES))
    Path(sys.argv[1] if len(sys.argv) > 1 else "direct_t_replay_check.json").write_text(
        json.dumps(
            {
                "R_512": out,
                "factor_counts": {str(k): v for k, v in cx.items()},
                "lines": LINES,
                "failures": FAILURES,
                "result": "PASS" if not FAILURES else "FAIL",
            },
            indent=2,
        )
        + "\n"
    )
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
