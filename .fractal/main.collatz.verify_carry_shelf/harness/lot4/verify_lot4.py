#!/usr/bin/env python3
"""Independent exact-integer audit and refutation of frozen Lot 4."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


def require(condition: bool, tag: str, detail: str = "") -> None:
    if not condition:
        raise AssertionError(f"{tag}: {detail}")


def log_expression_ge_zero(a3: int, b2_twentieths: int, n: int) -> bool:
    """Decide a3*log2(3) + b/20 + log2((n+2)/(n+3)) >= 0.

    Multiplication by 20 and exponentiation turns the decision into one
    comparison of positive integers.  No logarithm or approximation occurs.
    """
    require(a3 >= 0, "log-expression-domain", str(a3))
    left = 3 ** (20 * a3) * (n + 2) ** 20
    right = (n + 3) ** 20
    if b2_twentieths >= 0:
        left *= 2 ** b2_twentieths
    else:
        right *= 2 ** (-b2_twentieths)
    return left >= right


def in_window(delta: int, n: int, L: int, climb: bool) -> bool:
    """Test the page's half-open move window exactly."""
    C = delta + 2 * L + 1
    if climb:
        # F = DeltaR - Deltatau.  Require delta0 <= F < delta0+beta,
        # where delta0=1/20 and beta=2-log2(3).
        lower = log_expression_ge_zero(delta + L, -20 * C - 1, n)
        upper_strict = not log_expression_ge_zero(
            delta + L + 1, -20 * C - 41, n
        )
    else:
        # Require -beta-delta0 <= F < -delta0.
        lower = log_expression_ge_zero(
            delta + L - 1, -20 * C + 41, n
        )
        upper_strict = not log_expression_ge_zero(
            delta + L, -20 * C + 1, n
        )
    return lower and upper_strict


def error_is_negative(D: int, p: int, n: int) -> bool:
    """rho_n - log2(n+2) < 0."""
    return 3**D < 2**p * (n + 2)


def choose_L(delta: int, D: int, p: int, n: int,
             scan_cap: int = 2_000_000) -> int | None:
    """Find the unique window point by an explicitly bounded linear scan."""
    climb = error_is_negative(D, p, n)
    # If L=1 is below the lower edge, every later point is still lower because
    # the progression descends by beta>0.  This is the hypothesis mutation.
    C = delta + 3
    if climb:
        top_reaches_lower = log_expression_ge_zero(
            delta + 1, -20 * C - 1, n
        )
    else:
        top_reaches_lower = log_expression_ge_zero(
            delta, -20 * C + 41, n
        )
    if not top_reaches_lower:
        return None
    for L in range(1, scan_cap + 1):
        if in_window(delta, n, L, climb):
            return L
    raise AssertionError(
        f"bounded L scan exhausted: delta={delta},n={n},cap={scan_cap}"
    )


@dataclass(frozen=True)
class Block:
    n: int
    delta: int
    L: int
    sigma: int
    next_delta: int
    D: int
    p: int
    start: int


def cone_depth(L: int, G: int = 0) -> tuple[int, int]:
    length = 3 * G + 2 * L + 1
    nxt = (2 * length + 5) // 3
    sigma = 2 * length + 5 - 3 * nxt
    return nxt, sigma


def build_exact_band(n_blocks: int = 12, delta0: int = 7
                     ) -> tuple[list[int], list[int], list[Block]]:
    depths: list[int] = []
    gaps: list[int] = []
    blocks: list[Block] = []
    delta, D, p = delta0, 0, 0
    for n in range(n_blocks):
        L = choose_L(delta, D, p, n)
        require(L is not None, "band-window-unreachable",
                f"n={n},delta={delta}")
        nxt, sigma = cone_depth(L)
        blocks.append(Block(n, delta, L, sigma, nxt, D, p, len(depths)))
        depths.append(delta)
        gaps.append(1)
        depths.extend([1] * L)
        gaps.extend([1] * L)
        D += delta + L
        p += delta + 1 + 2 * L
        require(nxt >= delta + 1, "growth", f"n={n},{delta}->{nxt}")
        delta = nxt
    # A terminal selected anchor makes every earlier future maximum literal.
    depths.append(delta)
    gaps.append(1)
    return depths, gaps, blocks


def ledger(depths: list[int], gaps: list[int]
           ) -> tuple[list[int], list[int], list[int], list[int], list[bool]]:
    pos: list[int] = []
    p = 0
    for d, g in zip(depths, gaps):
        pos.append(p)
        p += d + g
    exits = [p0 + d for p0, d in zip(pos, depths)]
    scores = [3 * d - 2 * p0 for p0, d in zip(pos, depths)]
    suffix = [-(1 << 200)] * (len(scores) + 1)
    for i in range(len(scores) - 1, -1, -1):
        suffix[i] = max(scores[i], suffix[i + 1])
    clear = [max(0, 2 * exits[i] + suffix[i + 1])
             for i in range(len(scores))]
    pd = [scores[i] >= suffix[i + 1] for i in range(len(scores))]
    return pos, exits, scores, clear, pd


def certify_structure(depths: list[int], gaps: list[int],
                      blocks: list[Block]) -> tuple[int, int]:
    pos, exits, _, clear, pd = ledger(depths, gaps)
    skipped = mass = 0
    for b in blocks:
        s = b.start
        require(pd[s], "deep-not-pd", f"n={b.n}")
        require(clear[s] == 5 - b.sigma, "deep-Q", f"n={b.n}")
        for j in range(1, b.L + 1):
            i = s + j
            want = 5 - b.sigma + 2 * (exits[i] - exits[s])
            require(clear[i] == want, "shallow-Q", f"n={b.n},j={j}")
            require(not pd[i], "shallow-pd", f"n={b.n},j={j}")
            skipped += 1
            mass += clear[i]

        # Check R at every anchor against min(rho_n,rho_{n+1}) by cross
        # multiplication, not an enclosure.
        D0, p0 = b.D, b.p
        D1 = D0 + b.delta + b.L
        p1 = p0 + b.delta + 1 + 2 * b.L
        if 3**D0 * 2**p1 <= 3**D1 * 2**p0:
            Df, pf = D0, p0
        else:
            Df, pf = D1, p1
        D, p = D0, p0
        for i in range(s, s + b.L + 1):
            require(3**D * 2**pf >= 3**Df * 2**p,
                    "in-block-floor", f"n={b.n},i={i-s}")
            D += depths[i]
            p += depths[i] + gaps[i]
    return skipped, mass


def certify_boundary_band(blocks: list[Block]) -> None:
    for b in blocks:
        three = 3**b.D
        require(three < 2 ** (b.p + 1) * (b.n + 2),
                "band-upper", f"n={b.n}")
        if b.n:
            require(2 * three > 2**b.p * (b.n + 2),
                    "band-lower", f"n={b.n}")
        else:
            require(2 * three == 2**b.p * (b.n + 2),
                    "band-base-tie")


def density_counterexample(M: int = 100
                           ) -> tuple[Fraction, int, int, int]:
    """The exact counterexample to the page's false iff sentence."""
    depths: list[int] = []
    gaps: list[int] = []
    starts: list[int] = []
    sigmas: list[int] = []
    Ls: list[int] = []
    delta = 3
    for n in range(2 * M):
        L = 1 if n % 2 == 0 else n + 1
        starts.append(len(depths))
        Ls.append(L)
        depths.append(delta)
        gaps.append(1)
        depths.extend([1] * L)
        gaps.extend([1] * L)
        delta, sigma = cone_depth(L)
        sigmas.append(sigma)
    depths.append(delta)
    gaps.append(1)
    _, exits, _, clear, pd = ledger(depths, gaps)
    for n, (s, L, sigma) in enumerate(zip(starts, Ls, sigmas)):
        require(pd[s], "counterexample-deep-pd", f"n={n}")
        require(clear[s] == 5 - sigma, "counterexample-deep-Q", f"n={n}")
        for j in range(1, L + 1):
            i = s + j
            require(not pd[i], "counterexample-shallow-pd",
                    f"n={n},j={j}")
            require(
                clear[i] == 5 - sigma + 2 * (exits[i] - exits[s]),
                "counterexample-shallow-Q",
                f"n={n},j={j}",
            )
    selected = 2 * M
    anchors = len(depths) - 1
    require(anchors == M * M + 4 * M, "counterexample-anchor-count",
            f"{anchors}")
    density = Fraction(selected, anchors)
    require(density == Fraction(2, M + 4), "counterexample-density")
    require(all(Ls[2 * k] == 1 for k in range(M)),
            "counterexample-not-termwise")
    return density, selected, anchors, max(Ls)


def main() -> int:
    certificates = {
        "beta<1/2": 16 < 18,
        "beta+1/20<1/2": 4**20 < 2**9 * 3**20,
        "reachability_delta4": 3**80 > 2**121,
        "growth_delta7": 3**220 > 2**341,
        "positive_growth_coefficient": 3**7 > 2**10,
        "delta3_block0_break": 3**60 < 2**101,
        "delta3_block1_break": 3**100 < 2**161,
    }
    require(all(certificates.values()), "exact-certificates")

    depths, gaps, blocks = build_exact_band()
    certify_boundary_band(blocks)
    skipped, mass = certify_structure(depths, gaps, blocks)

    # The two load-bearing hypothesis mutations, using the same exact window
    # comparisons as the positive construction.
    require(choose_L(3, 0, 0, 0) is None, "delta0=3-mutation")
    L0 = choose_L(4, 0, 0, 0)
    require(L0 == 1, "delta0=4-first-choice", str(L0))
    delta1, _ = cone_depth(L0)
    require(delta1 == 3, "delta0=4-next-depth", str(delta1))
    D1, p1 = 4 + L0, 4 + 1 + 2 * L0
    require(choose_L(delta1, D1, p1, 1) is None,
            "delta0=4-block1-mutation")

    # Cone rounding is red-capable: the ceiling rather than floor has score
    # 6-sigma and exceeds the advertised clearance whenever sigma=0.
    L_round = 1  # 4L+7=11, floor depth 3; ceiling depth 4.
    d_floor, sigma = cone_depth(L_round)
    d_ceil = (4 * L_round + 7 + 2) // 3
    require(d_floor == 3 and sigma == 2 and d_ceil == 4,
            "cone-rounding-input")
    require(3 * d_ceil - 2 * (2 * L_round + 1) == 6,
            "cone-rounding-mutation")

    density, selected, anchors, max_L = density_counterexample()

    print("LOT 4 INDEPENDENT LOG-FREE BAND AUDIT -- exact integers")
    print(
        "PASS exact certificates: "
        + ", ".join(certificates)
    )
    print(
        "PASS one-letter greedy by twentieth-power comparisons: "
        f"blocks={len(blocks)}, terminal depth={depths[-1]}, "
        f"materialized anchors={len(depths)}"
    )
    print(
        "PASS all checked boundary bands and structure: e_0=-1 tie, "
        f"skipped anchors={skipped}, skipped mass={mass}; "
        "pd set exactly the deep anchors"
    )
    print(
        "PASS reachability/growth hypotheses are live: Delta_0=3 fails at "
        "block 0; Delta_0=4 forces L_0=1, Delta_1=3, then fails at block 1"
    )
    print(
        "PASS cone-rounding mutation fires at L=1: ceiling depth 4 gives "
        "next-deep score 6, outside Q_deep<=5"
    )
    print(
        "REFUTATION density iff, input G_n=0, L_(2k)=1, "
        "L_(2k+1)=2k+2: "
        f"at M=100, pd={selected}, anchors={anchors}, "
        f"density={density}=2/(M+4), max_L={max_L}; "
        "density tends to zero but G_(2k)+L_(2k)=1 forever"
    )
    print(
        "REPAIR exact criterion: (1/N) sum_{n<N}(G_n+L_n) -> infinity; "
        "alternatively replace 'exactly when' by 'whenever'"
    )
    print(
        "OVERALL REFUTATION -- Lot 4 is refuted as stated at frozen "
        "page lines 132-137; the all-n G_n=0 band itself survived"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
