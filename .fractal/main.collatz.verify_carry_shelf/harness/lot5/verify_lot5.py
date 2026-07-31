#!/usr/bin/env python3
"""Independent exact audit of the aggregate-clearance page at its frozen pin.

This checker imports no frozen evidence code.  Its mathematical route is:

* exhaustive global-score evaluation of short ``d in {1,2}, g=1`` words;
* reverse *symbolic* endpoint equations plus an exhaustive exponent-cycle
  search for honest power-of-two completions (neither the frozen discrete-log
  lift nor its reported-seed reverse replay);
* direct Fraction arithmetic on the prescribed rational branch system;
* a fresh seed-27 orbit calculation for an odd-containing financing window;
* exact integer-power brackets for the displayed density constant; and
* frozen-tree inventory/text inspection through ``git show``/``git ls-tree``.

The last two legs exhibit refutations.  Exit zero means that the audit
successfully reproduced the surviving mathematics and detected the stated
frozen-artifact defects; it does not mean that the frozen page passed.
"""

from __future__ import annotations

import itertools
import subprocess
from fractions import Fraction


PIN = "c94a7329c1042d84e801c2b19aa64c3d75d83af3"
LOT = (
    "math/spine_potential/L528_g2_prime_top_density_kill/leads/"
    "aggregate_clearance_is_ledger_visible"
)


def need(condition: bool, tag: str, detail: str = "") -> None:
    if not condition:
        raise AssertionError(f"{tag}: {detail}")


def git_text(path: str) -> str:
    return subprocess.check_output(
        ["git", "show", f"{PIN}:{path}"], text=True
    )


def v2(n: int) -> int:
    need(n > 0, "v2-domain", f"bits={n.bit_length()}")
    return (n & -n).bit_length() - 1


def shortcut(x: int) -> int:
    need(x > 0, "shortcut-domain", f"bits={x.bit_length()}")
    return (3 * x + 1) // 2 if x & 1 else x // 2


def positions(depths: tuple[int, ...]) -> list[int]:
    out = [0]
    for d in depths[:-1]:
        out.append(out[-1] + d + 1)
    return out


def finite_tail_clearances(
    depths: tuple[int, ...], ps: list[int]
) -> list[int]:
    """Clearances from the literal finite anchor list followed by a low tail."""

    qs: list[int] = []
    for i, (d, p) in enumerate(zip(depths, ps)):
        exit_time = p + d
        later = [
            3 * depths[j] - 2 * (ps[j] - exit_time)
            for j in range(i + 1, len(depths))
        ]
        qs.append(max([0] + later))
    return qs


def grammar_score_audit() -> tuple[int, int]:
    """Exhaust all depth words of lengths 2..12 using global suffix scores."""

    words = 0
    blocks = 0
    for length in range(2, 13):
        for depths in itertools.product((1, 2), repeat=length):
            ps = positions(depths)
            scores = [3 * d - 2 * p for d, p in zip(depths, ps)]
            need(
                all(scores[i] > scores[i + 1] for i in range(length - 1)),
                "strict-pd",
                f"depths={depths}",
            )
            qs = finite_tail_clearances(depths, ps)
            for i in range(length - 1):
                expected = 3 * depths[i + 1] - 2
                need(
                    qs[i] == expected,
                    "positional-clearance",
                    f"depths={depths}, i={i}",
                )
                carry = qs[i + 1] - 2 * (depths[i + 1] + 1)
                need(carry <= 0, "carry-sign", f"depths={depths}, i={i}")
                need(
                    qs[i] == max(0, expected, carry),
                    "inclusive-recursion",
                    f"depths={depths}, i={i}",
                )
                blocks += 1

            n = length - 1
            sum_q = sum(qs[:-1])
            sum_tau = n
            need(
                sum_q + 5 * sum_tau
                == 3 * ((ps[-1] - ps[0]) + depths[-1] - depths[0]),
                "aggregate-identity",
                f"depths={depths}",
            )
            need(
                sum_q
                == 5 * sum(depths)
                - 3 * depths[0]
                - 2 * depths[-1]
                - 2 * (ps[-1] - ps[0]),
                "aggregate-ledger-form",
                f"depths={depths}",
            )

            # Red control: the claimed coefficient is genuinely tested.
            if depths == (1, 2):
                need(
                    sum_q + 4 * sum_tau
                    != 3 * ((ps[-1] - ps[0]) + depths[-1] - depths[0]),
                    "aggregate-5-to-4-mutation",
                )
            words += 1
    return words, blocks


def bits_for_depths(depths: tuple[int, ...]) -> list[int]:
    out: list[int] = []
    for d in depths:
        out.extend([1] * d)
        out.append(0)
    return out


def reverse_symbolic(bits: list[int]) -> tuple[int, int, int]:
    """Return A,B,O with x_0=(A*y+B)/3^O for endpoint y.

    This composes inverse branch equations symbolically; it does not use the
    forward affine-cylinder coefficient from the frozen driver.
    """

    a = 1
    b = 0
    odd = 0
    for bit in reversed(bits):
        if bit == 0:
            a *= 2
            b *= 2
        else:
            a *= 2
            b = 2 * b - 3**odd
            odd += 1
    need(a == 2 ** len(bits), "reverse-leading-coefficient")
    return a, b, odd


def endpoint_exponent(a: int, b: int, odd: int) -> tuple[int, int]:
    """Exhaust one full exact order cycle for A*2^K+B == 0 mod 3^O."""

    modulus = 3**odd
    order = 2 * 3 ** (odd - 1)
    residue = 1
    solutions: list[int] = []
    for k in range(order):
        if (a * residue + b) % modulus == 0:
            solutions.append(k)
        residue = (2 * residue) % modulus
    need(
        len(solutions) == 1,
        "endpoint-exponent-cycle",
        f"odd={odd}, solutions={solutions}",
    )
    k = solutions[0]
    while k < 2 or a * (1 << k) + b <= 0:
        k += order
    return k, order


def odd_product(xs: list[int], start: int, stop: int) -> Fraction:
    out = Fraction(1)
    for t in range(start, stop):
        if xs[t] & 1:
            out *= Fraction(3 * xs[t] + 1, 3 * xs[t])
    return out


def completion_audit() -> tuple[int, int, tuple[int, ...], int, int]:
    """Complete every depth word of lengths 2..5 at two exact heights."""

    words = 0
    financing_rows = 0
    sample_depths: tuple[int, ...] | None = None
    sample_low = 0
    sample_high = 0

    for length in range(2, 6):
        for depths in itertools.product((1, 2), repeat=length):
            bits = bits_for_depths(depths)
            a, b, odd = reverse_symbolic(bits)
            k, order = endpoint_exponent(a, b, odd)
            seeds: list[int] = []
            traces: list[list[int]] = []
            products: list[Fraction] = []

            for exponent in (k, k + order):
                numerator = a * (1 << exponent) + b
                need(
                    numerator % (3**odd) == 0,
                    "completion-divisibility",
                    f"depths={depths}, exponent={exponent}",
                )
                seed = numerator // (3**odd)
                need(seed > 0, "completion-positive", f"depths={depths}")
                xs = [seed]
                for i, bit in enumerate(bits):
                    need(
                        (xs[-1] & 1) == bit,
                        "completion-parity",
                        f"depths={depths}, i={i}",
                    )
                    xs.append(shortcut(xs[-1]))
                need(
                    xs[-1] == 1 << exponent,
                    "completion-endpoint",
                    f"depths={depths}, exponent={exponent}",
                )

                ps = positions(depths)
                need(
                    [v2(xs[p] + 1) for p in ps] == list(depths),
                    "completion-depths",
                    f"depths={depths}",
                )
                scores = [3 * d - 2 * p for d, p in zip(depths, ps)]
                need(
                    all(scores[i] > scores[i + 1] for i in range(length - 1)),
                    "completion-pd-prefix",
                    f"depths={depths}",
                )
                terminal_time = len(bits) + exponent
                need(
                    scores[-1] > 3 - 2 * terminal_time,
                    "completion-pd-tail",
                    f"depths={depths}",
                )

                # Each scheduled witness window here is its one even gap.  The
                # exact financing equality remains nontrivial because the
                # endpoint (x+1)/x factor is retained.
                for i in range(length - 1):
                    p = ps[i]
                    pn = ps[i + 1]
                    d = depths[i]
                    dn = depths[i + 1]
                    e = p + d
                    tau = pn - e
                    q = 3 * dn - 2 * tau
                    m_next = (xs[pn] + 1) >> dn
                    terminal = Fraction(xs[pn] + 1, xs[pn])
                    lhs = Fraction(2 ** (q + 5 * tau) * m_next**3)
                    rhs = Fraction(xs[e] ** 3) * terminal**3
                    need(
                        lhs == rhs,
                        "completion-financing",
                        f"depths={depths}, i={i}",
                    )
                    need(
                        Fraction(2 ** (q + 4 * tau) * m_next**3) != rhs,
                        "completion-4tau-red-control",
                        f"depths={depths}, i={i}",
                    )
                    financing_rows += 1

                seeds.append(seed)
                traces.append(xs)
                products.append(odd_product(xs, 0, ps[-1]))

            need(seeds[0] < seeds[1], "completion-height-order")
            need(
                all(x < y for x, y in zip(traces[0], traces[1])),
                "completion-trace-height-order",
                f"depths={depths}",
            )
            need(
                products[1] < products[0],
                "completion-plus-one-mass-shrinks",
                f"depths={depths}",
            )
            if depths == (2, 1, 2, 1):
                sample_depths = depths
                sample_low, sample_high = seeds
            words += 1

    need(sample_depths is not None, "completion-sample")
    return words, financing_rows, sample_depths, sample_low, sample_high


def rational_lift_audit(blocks: int = 128) -> tuple[int, Fraction]:
    """Run the prescribed branch system independently in Fraction arithmetic."""

    def d(i: int) -> int:
        return 1 if i > 0 and i & (i - 1) == 0 else 2

    m = Fraction(1)
    x = Fraction(3)
    first_next: Fraction | None = None
    for i in range(blocks):
        di, dn = d(i), d(i + 1)
        need(x == 2**di * m - 1 and x > 0, "rational-anchor", f"i={i}")
        branch = x
        for _ in range(di):
            branch = (3 * branch + 1) / 2
        x_exit = branch
        branch /= 2
        m_next = (3**di * m + 1) / 2 ** (dn + 1)
        x_next = 2**dn * m_next - 1
        need(branch == x_next and x_next > 0, "rational-hop", f"i={i}")
        q = 3 * dn - 2
        need(
            2 ** (q + 5) * m_next**3
            == x_exit**3 * ((x_next + 1) / x_next) ** 3,
            "rational-financing",
            f"i={i}",
        )
        if i == 0:
            first_next = m_next
            bad_m = (3**di * m + 1) / 2**dn
            need(
                2**dn * bad_m - 1 != branch,
                "rational-missing-gap-red-control",
            )
        m, x = m_next, x_next
    need(first_next == Fraction(5, 2), "rational-nonintegral-first")
    return blocks, first_next


def seed27_odd_window() -> tuple[int, int, int, int, int, int]:
    """Find and verify an O>0 canonical window without frozen helper code."""

    seed = 27
    xs = [seed]
    while xs[-1] != 1 and len(xs) <= 10_000:
        xs.append(shortcut(xs[-1]))
    need(xs[-1] == 1, "seed27-cap")
    first_one = len(xs) - 1
    for _ in range(40):
        xs.append(shortcut(xs[-1]))

    depth = [v2(x + 1) for x in xs]
    anchors = [
        t
        for t, dep in enumerate(depth)
        if dep >= 1 and (t == 0 or depth[t - 1] == 0)
    ]
    scores = [3 * depth[p] - 2 * p for p in anchors]
    pd_rev: list[int] = []
    suffix: int | None = None
    for i in range(len(anchors) - 1, -1, -1):
        if suffix is None or scores[i] >= suffix:
            pd_rev.append(anchors[i])
        suffix = scores[i] if suffix is None else max(suffix, scores[i])
    pd = list(reversed(pd_rev))

    chosen: tuple[int, int, int, int, int, int] | None = None
    for p, pn in zip(pd, pd[1:]):
        if pn > first_one:
            continue
        d, dn = depth[p], depth[pn]
        e = p + d
        tau = pn - e
        q = max(
            3 * depth[e + h] - 2 * h for h in range(len(depth) - e)
        )
        odd = sum(xs[t] & 1 for t in range(e, pn))
        if q <= 0 or odd <= 0:
            continue
        product = odd_product(xs, e, pn)
        m_next = (xs[pn] + 1) >> dn
        terminal = Fraction(xs[pn] + 1, xs[pn])
        lhs = Fraction(2 ** (q + 5 * tau) * m_next**3)
        rhs = Fraction(xs[e] ** 3 * 3 ** (3 * odd)) * product**3 * terminal**3
        need(lhs == rhs, "seed27-financing")
        need(
            lhs
            != Fraction(xs[e] ** 3 * 3 ** (3 * odd))
            * product**3,
            "seed27-drop-terminal-red-control",
        )
        need(
            lhs
            != Fraction(xs[e] ** 3 * 3 ** (3 * odd))
            * terminal**3,
            "seed27-drop-odd-product-red-control",
        )
        need(q == 3 * dn - 2 * tau, "seed27-next-pd")
        chosen = (p, pn, tau, odd, q, first_one)
        break
    need(chosen is not None, "seed27-odd-window")
    return chosen


def density_decimal_refutation() -> tuple[str, str]:
    """Bracket 2-1/(log2(3)-1) without floating point."""

    # c > 3631/12500 (= 0.29048) iff
    # log_2(3) > 33869/21369 iff 3^21369 > 2^33869.
    need(3**21369 > 2**33869, "density-lower-certificate")
    # c < 29049/100000 (= 0.29049) iff
    # log_2(3) < 270951/170951 iff 3^170951 < 2^270951.
    need(3**170951 < 2**270951, "density-upper-certificate")
    return "3^21369 > 2^33869", "3^170951 < 2^270951"


def frozen_surface_refutations() -> tuple[list[str], int]:
    page_path = f"{LOT}/_index.md"
    main_path = f"{LOT}/evidence/main.py"
    independent_path = f"{LOT}/evidence/independent_completion.py"
    page = git_text(page_path)
    main = git_text(main_path)
    independent = git_text(independent_path)

    need(
        "`< 2 − 1/(L3−1)` (= 0.29047…) forces" in page,
        "frozen-density-text",
    )
    need("Do not cite L578(e)" in page, "page-citation-discipline")
    stale_hits = [
        line.strip()
        for line in main.splitlines()
        if "L578(e)" in line or "L578e-" in line
    ]
    need(len(stale_hits) == 2, "stale-citation-hit-count", repr(stale_hits))

    evidence_prefix = f"{LOT}/evidence/"
    inventory = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", PIN, evidence_prefix],
        text=True,
    ).splitlines()
    need(len(inventory) == 5, "frozen-evidence-file-count", repr(inventory))
    need(
        "20,200 seeds, 105,792" in page and "433,757 windows" in page,
        "frozen-second-implementation-claim",
    )
    evidence_text = "\n".join(git_text(path) for path in inventory)
    for advertised in ("20,200", "105,792", "433,757"):
        need(
            advertised not in evidence_text,
            "advertised-count-unimplemented",
            advertised,
        )
    need(
        "source = json.loads" in independent
        and 'source["convergent_prefix_completions"]["records"]' in independent,
        "second-driver-scope",
    )
    need(
        "honest_aggregate_battery" not in independent,
        "second-driver-no-aggregate-leg",
    )
    return stale_hits, len(inventory)


def main() -> int:
    print("LOT 5 INDEPENDENT SYMBOLIC/INVENTORY AUDIT -- exact integers/Fractions")

    words, blocks = grammar_score_audit()
    print(
        "PASS global-score grammar exhaustion: "
        f"words={words}, blocks={blocks}; Q in {{1,4}}, aggregate identity exact"
    )

    comp_words, financing, sample_depths, low, high = completion_audit()
    print(
        "PASS reverse-symbolic honest completions: "
        f"words={comp_words}, financing rows={financing}, two heights each; "
        f"sample depths={sample_depths}, low_bits={low.bit_length()}, "
        f"high_bits={high.bit_length()}"
    )

    blocks, first_next = rational_lift_audit()
    print(
        "PASS rational c=1 lift: "
        f"blocks={blocks}, first nonintegral mantissa={first_next.numerator}/"
        f"{first_next.denominator}; missing-gap mutation fires at block 0"
    )

    p, pn, tau, odd, q, first_one = seed27_odd_window()
    print(
        "PASS odd-containing honest window without H1: "
        f"seed=27, p={p}, next_pd={pn}, tau={tau}, O={odd}, Q={q}, "
        f"first_one={first_one}; exact financing and positional attainment agree"
    )

    lower, upper = density_decimal_refutation()
    print(
        "REFUTATION wrong density decimal at frozen page lines 141-148: "
        "2-1/(log2(3)-1) lies strictly between 0.29048 and 0.29049; "
        f"exact certificates {lower} and {upper}; it is not 0.29047..."
    )

    stale_hits, files = frozen_surface_refutations()
    print(
        "REFUTATION H1-scoped citation leakage in frozen evidence/main.py "
        f"lines 17 and 297: hits={len(stale_hits)}; the page itself correctly "
        "requires L577(B)/L578(b), never L578(e)"
    )
    print(
        "REFUTATION unreproducible coverage claim at frozen page lines 199-203: "
        f"evidence_files={files}; the only second driver reads completion records "
        "and checks 10 seeds/6 full replays, not 20,200 seeds, 105,792 chains, "
        "or 433,757 windows"
    )
    print(
        "SCOPE REFUTATION literal 'any non-pointwise budget': input law "
        "sum_{i<N} Q_i <= 4N is a non-pointwise ledger-only law satisfied by "
        "every displayed {1,2}-depth word; only laws incompatible with the "
        "countermodel (such as a sublinear injection-1 budget) are excluded"
    )
    print(
        "PASS red controls: coefficient 5->4 fails on depths (1,2); "
        "completion congruence scans a full order cycle; missing prescribed "
        "gap division fails at rational block 0; dropping either the odd "
        "product or terminal factor fails on seed 27"
    )
    print(
        "OVERALL REFUTATION -- Lot 5 is refuted as stated; aggregate identity, "
        "formal family, rational lift, and honest completion theorem survived"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
