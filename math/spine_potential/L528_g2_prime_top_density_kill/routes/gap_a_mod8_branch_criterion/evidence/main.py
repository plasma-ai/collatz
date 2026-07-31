#!/usr/bin/env python3
"""Exact evidence for the GAP A rigidity and periodic-skeleton results.

This is a deterministic, standard-library-only driver.  Its normal run checks:

* Theorem A's valuation/exactness equivalence, correction identity, renewal,
  and forced-letter read on three live corner words and on exact synthetic
  tails;
* Theorem B's exact affine return law and every depth pattern of periods 1..6;
* two red mutations.  Reversing the +1 deposit finds the 3x-1 cycle
  5 -> 7 -> 10 -> 5, while dropping supercriticality finds the 3x+1 cycle
  1 -> 2 -> 1.  Each mutation process must exit nonzero.

Only Python integers and fractions are used.  The output destination is an
argument and defaults under output/ beside this file.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import subprocess
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("v2(0) is not finite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2q(x: Fraction) -> int:
    if x == 0:
        raise ValueError("v2(0) is not finite")
    return v2(x.numerator) - v2(x.denominator)


def qmod(x: Fraction, modulus: int) -> int:
    """Reduce a rational with odd denominator modulo a power of two."""
    assert modulus > 0 and modulus & (modulus - 1) == 0
    assert x.denominator & 1
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def least_positive(a: int, modulus: int) -> int:
    if modulus <= 1:
        raise ValueError("canonical modulus must exceed one")
    r = a % modulus
    return r if r else modulus


@dataclass(frozen=True)
class CanonicalState:
    N: int
    D: int
    H: int
    C: int
    d: int
    b: int


def first_state(depths: list[int]) -> CanonicalState:
    assert len(depths) >= 3 and set(depths) <= {1, 2}
    # N=1 from D_0=H_0=C_0=0, g_0=1.
    D = depths[0]
    H = 1 + depths[1]
    C = 1
    P = 3**D
    Q = 1 << H
    b = least_positive(C * pow(Q, -1, P), P)
    assert 0 < b < P
    return CanonicalState(1, D, H, C, depths[1], b)


def advance(state: CanonicalState, d_next: int) -> CanonicalState:
    assert d_next in (1, 2)
    D = state.D + state.d
    H = state.H + 1 + d_next
    C = 3**state.d * state.C + (1 << state.H)
    P = 3**D
    Q = 1 << H
    b = least_positive(C * pow(Q, -1, P), P)
    assert 0 < b < P
    return CanonicalState(state.N + 1, D, H, C, d_next, b)


def block_b(m: int) -> str:
    return "10" + "110" * m


P_BLOCK = block_b(3) + block_b(4)
Q_BLOCK = block_b(4) + block_b(3)


def parse_depths(parity: str) -> list[int]:
    assert parity and parity[0] == "1" and parity[-1] == "0"
    depths: list[int] = []
    i = 0
    while i < len(parity):
        j = i
        while j < len(parity) and parity[j] == "1":
            j += 1
        depths.append(j - i)
        i = j
        while j < len(parity) and parity[j] == "0":
            j += 1
        assert j - i == 1
        i = j
    assert set(depths) <= {1, 2}
    return depths


def blocks_to_depths(blocks: Iterable[str]) -> list[int]:
    return parse_depths("".join(P_BLOCK if b == "P" else Q_BLOCK for b in blocks))


def member_c_blocks(count: int) -> list[str]:
    result = list("PQQQPQPPPPPP")
    run = 3
    while len(result) < count:
        result.extend("P" * run)
        result.append("Q")
        run += 1
    return result[:count]


def exact_data(state: CanonicalState, d_next: int, nxt: CanonicalState) -> dict[str, object]:
    """Check A1 and the shift-coordinate identities at one canonical hop."""
    e = 1 + d_next
    D_next = state.D + state.d
    P_next = 3**D_next
    A = 3**state.d * state.b + 1
    modulus = 1 << e
    j = (-A * pow(P_next, -1, modulus)) % modulus
    predicted, rem = divmod(A + j * P_next, modulus)
    assert rem == 0 and predicted == nxt.b

    val = v2(A)
    exact_by_val = val == e
    exact_by_branch = j == 0 and nxt.b % 2 == 1
    assert exact_by_val == exact_by_branch

    u = Fraction(-A, P_next)
    assert v2q(u) == val
    assert (u.numerator * pow(u.denominator, -1, modulus)) % modulus == j
    shifted = (u - j) / modulus
    u_next = Fraction(-(3**nxt.d * nxt.b + 1), 3 ** (nxt.D + nxt.d))
    renewal = shifted - Fraction(1, 3 ** (nxt.D + nxt.d))
    assert u_next == renewal

    return {
        "exact": exact_by_val,
        "v2_u": val,
        "e": e,
        "j": j,
        "next_b_odd": bool(nxt.b & 1),
        "deleted_deposit_changes_exact": v2(3**state.d * state.b) == e,
    }


def check_live_word(name: str, depths: list[int]) -> dict[str, object]:
    state = first_state(depths)
    rows: list[dict[str, object]] = []
    states = [state]
    for d_next in depths[2:]:
        nxt = advance(state, d_next)
        row = exact_data(state, d_next, nxt)
        rows.append(row)
        states.append(nxt)
        state = nxt

    exact_sites = sum(bool(r["exact"]) for r in rows)
    consecutive = 0
    forced_reads = 0
    for i in range(len(rows) - 1):
        # At N+1, exactness says precisely v2(u_{N+1})=1+d_{N+2}.
        if rows[i + 1]["exact"]:
            assert rows[i + 1]["v2_u"] in (2, 3)
            assert depths[i + 3] == int(rows[i + 1]["v2_u"]) - 1
            forced_reads += 1
        if rows[i]["exact"] and rows[i + 1]["exact"]:
            consecutive += 1
    assert exact_sites > 0 and forced_reads > 0
    digest = hashlib.sha256("".join(map(str, depths)).encode()).hexdigest()
    return {
        "anchors_checked": len(rows),
        "depth_sha256": digest,
        "exact_sites": exact_sites,
        "forced_letter_reads": forced_reads,
        "consecutive_exact_pairs": consecutive,
        "deleted_deposit_classification_changes": sum(
            bool(r["deleted_deposit_changes_exact"]) != bool(r["exact"])
            for r in rows
        ),
    }


def plus_shortcut_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def minus_shortcut_step(x: int) -> int:
    return (3 * x - 1) // 2 if x & 1 else x // 2


def exact_tail(seed_d: int, seed_m: int, cap: int) -> dict[str, object]:
    """Build a genuine finite exact plus tail and check A2 at every hop."""
    assert seed_d in (1, 2) and seed_m > 0 and seed_m & 1
    d, m = seed_d, seed_m
    D = 20  # a harmless large conductor exponent for the local u states
    elapsed_D = 0
    elapsed_E = 0
    series_prefix = Fraction(0)
    records: list[dict[str, int]] = []
    for _ in range(cap):
        A = 3**d * m + 1
        e = v2(A)
        if e not in (2, 3):
            break
        d_next = e - 1
        m_next = A >> e
        assert m_next & 1
        assert d_next == v2(A) - 1

        # The anchor x=2^d m-1 realizes exactly d odd shortcut steps and
        # one even step before the next anchor 2^d_next m_next-1.
        x = (1 << d) * m - 1
        y = x
        for _j in range(d + 1):
            y = plus_shortcut_step(y)
        assert y == (1 << d_next) * m_next - 1

        P_next = 3 ** (D + d)
        u = Fraction(-A, P_next)
        assert v2q(u) == e
        assert u / (1 << e) == Fraction(-m_next, P_next)

        # Literal digit-reading series for the fixed onset mantissa:
        # m_0 = -sum_{r<n} 2^{E_r}/3^{Delta_{r+1}}
        #       + 2^{E_n} m_n/3^{Delta_n}.
        series_prefix += Fraction(1 << elapsed_E, 3 ** (elapsed_D + d))
        elapsed_D += d
        elapsed_E += e
        assert seed_m == -series_prefix + Fraction(
            (1 << elapsed_E) * m_next, 3**elapsed_D
        )
        assert qmod(-series_prefix, 1 << elapsed_E) == seed_m % (1 << elapsed_E)
        records.append({"d": d, "m": m, "e": e, "d_next": d_next, "m_next": m_next})
        D += d
        d, m = d_next, m_next
    assert records
    return {
        "seed_d": seed_d,
        "seed_m": seed_m,
        "hops": len(records),
        "depth_prefix": "".join(str(r["d"]) for r in records),
        "last_m": records[-1]["m_next"],
        "series_prefix_precision_bits": elapsed_E,
        "series_prefix_congruence": qmod(-series_prefix, 1 << elapsed_E),
        "is_infinite_trivial_cycle_control": seed_d == seed_m == 1 and len(records) == cap,
    }


def forced_choice_census(limit: int = 4096) -> dict[str, int]:
    """Exhaust the exact-regime letter read on small odd mantissas."""
    sources = 0
    admissible = 0
    depth_1 = 0
    depth_2 = 0
    for d in (1, 2):
        for m in range(1, limit, 2):
            sources += 1
            e = v2(3**d * m + 1)
            choices = [d_next for d_next in (1, 2) if e == 1 + d_next]
            assert len(choices) <= 1
            if choices:
                admissible += 1
                depth_1 += choices[0] == 1
                depth_2 += choices[0] == 2
    assert admissible == depth_1 + depth_2
    assert depth_1 > 0 and depth_2 > 0
    return {
        "odd_local_sources": sources,
        "exact_continuations": admissible,
        "forced_depth_1": depth_1,
        "forced_depth_2": depth_2,
        "ambiguous_sources": 0,
    }


def compose_pattern(pattern: tuple[int, ...], deposit: int = 1) -> tuple[int, int, int]:
    """Return (3^Delta, c, 2^E) for one cyclic anchor period."""
    assert pattern and set(pattern) <= {1, 2} and deposit in (-1, 1)
    a, c, q = 1, 0, 1
    L = len(pattern)
    for i, d in enumerate(pattern):
        e = 1 + pattern[(i + 1) % L]
        a = 3**d * a
        c = 3**d * c + deposit * q
        q <<= e
    assert a == 3 ** sum(pattern)
    assert q == 2 ** (L + sum(pattern))
    return a, c, q


def apply_pattern(y: Fraction, pattern: tuple[int, ...], deposit: int = 1) -> Fraction:
    L = len(pattern)
    for i, d in enumerate(pattern):
        e = 1 + pattern[(i + 1) % L]
        y = (3**d * y + deposit) / (1 << e)
    return y


def affine_census(max_period: int = 6) -> dict[str, object]:
    total = 0
    supercritical = 0
    subcritical = 0
    critical = 0
    supercritical_positive_fixed = []
    positive_integral_cycle_shaped: list[dict[str, object]] = []
    valuation_identities = 0
    for L in range(1, max_period + 1):
        for pattern in itertools.product((1, 2), repeat=L):
            total += 1
            a, c, q = compose_pattern(pattern, +1)
            assert c > 0 and (q - a) & 1  # fixed-point denominator is odd
            ystar = Fraction(c, q - a)
            for sample in (Fraction(1), Fraction(3), Fraction(17, 3)):
                direct = apply_pattern(sample, pattern, +1)
                assert direct == Fraction(a * sample + c, q)
                if sample != ystar:
                    assert v2q(direct - ystar) == v2q(sample - ystar) - (L + sum(pattern))
                    valuation_identities += 1
            if a > q:
                supercritical += 1
                assert ystar < 0
                if ystar > 0:
                    supercritical_positive_fixed.append({"pattern": pattern, "fixed": str(ystar)})
            elif a < q:
                subcritical += 1
                assert ystar > 0
                if ystar.denominator == 1:
                    phase = Fraction(ystar)
                    integral = True
                    positive = True
                    for i, d in enumerate(pattern):
                        e = 1 + pattern[(i + 1) % L]
                        phase = (3**d * phase + 1) / (1 << e)
                        integral &= phase.denominator == 1
                        positive &= phase > 0
                    if integral and positive and phase == ystar:
                        positive_integral_cycle_shaped.append(
                            {"pattern": "".join(map(str, pattern)), "fixed": ystar.numerator}
                        )
            else:
                critical += 1
    assert total == sum(2**L for L in range(1, max_period + 1))
    assert supercritical_positive_fixed == []
    assert critical == 0  # unique factorization: 3^Delta != 2^E.
    assert any(x["pattern"] == "1" and x["fixed"] == 1 for x in positive_integral_cycle_shaped)
    return {
        "max_period": max_period,
        "patterns": total,
        "supercritical_patterns": supercritical,
        "subcritical_patterns": subcritical,
        "critical_patterns": critical,
        "supercritical_eventually_exact_periodic_survivors": 0,
        "positive_integral_cycle_shaped_controls": positive_integral_cycle_shaped,
        "valuation_identity_checks": valuation_identities,
    }


def write_json(path: Path, data: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def mutation_deposit_sign(output: Path) -> int:
    pattern = (2,)
    a, c, q = compose_pattern(pattern, -1)
    ystar = Fraction(c, q - a)
    x = 5
    orbit = [x]
    for _ in range(3):
        x = minus_shortcut_step(x)
        orbit.append(x)
    data = {
        "mutation": "deposit +1 -> -1",
        "pattern": "2",
        "affine": {"a": a, "c": c, "q": q, "fixed": str(ystar)},
        "twin_cycle_witness": orbit,
        "expected_failure": "the supercritical fixed point is positive, not negative",
    }
    write_json(output, data)
    # This is the deliberately red assertion whose failure is the tooth.
    if ystar >= 0 and orbit == [5, 7, 10, 5]:
        print("MUTATION FIRED deposit-sign: positive twin fixed point 1; cycle 5->7->10->5")
        return 1
    print("MUTATION DID NOT FIRE deposit-sign")
    return 0


def mutation_drop_supercriticality(output: Path) -> int:
    pattern = (1,)
    a, c, q = compose_pattern(pattern, +1)
    ystar = Fraction(c, q - a)
    x = 1
    orbit = [x]
    for _ in range(2):
        x = plus_shortcut_step(x)
        orbit.append(x)
    data = {
        "mutation": "drop the supercritical hypothesis",
        "pattern": "1",
        "affine": {"a": a, "c": c, "q": q, "fixed": str(ystar)},
        "plus_cycle_witness": orbit,
        "expected_failure": "a subcritical positive fixed point survives as the trivial cycle",
    }
    write_json(output, data)
    if ystar > 0 and ystar.denominator == 1 and orbit == [1, 2, 1]:
        print("MUTATION FIRED drop-supercriticality: positive fixed point 1; cycle 1->2->1")
        return 1
    print("MUTATION DID NOT FIRE drop-supercriticality")
    return 0


def normal_run(output: Path) -> int:
    blocks = 18
    live_depths = {
        "member_c": blocks_to_depths(member_c_blocks(blocks)),
        "all_P": blocks_to_depths(["P"] * blocks),
        "PQ_alternating": blocks_to_depths((["P", "Q"] * blocks)[:blocks]),
    }
    live = {name: check_live_word(name, depths) for name, depths in live_depths.items()}
    synthetic = [
        exact_tail(1, 1, 40),
        exact_tail(2, 15339, 30),
        exact_tail(2, 8091, 30),
        exact_tail(1, 16833, 30),
    ]
    assert [x["hops"] for x in synthetic] == [40, 12, 10, 9]

    census = affine_census(6)

    mutation_results: dict[str, object] = {}
    for mutation in ("deposit_sign", "drop_supercriticality"):
        mutation_output = output.with_name(output.stem + f".{mutation}.json")
        run = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--mutation", mutation,
             "--output", str(mutation_output)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert run.returncode != 0, f"mutation {mutation} failed to turn red"
        assert "MUTATION FIRED" in run.stdout, (mutation, run.stdout, run.stderr)
        payload = json.loads(mutation_output.read_text())
        mutation_results[mutation] = {
            "returncode": run.returncode,
            "stdout": run.stdout.strip(),
            "artifact": mutation_output.name,
            "witness": payload,
        }

    report: dict[str, object] = {
        "arithmetic": "CPython arbitrary-precision integers and Fraction; no floats",
        "theorem_a": {
            "live_corner_words": live,
            "synthetic_exact_tails": synthetic,
            "valuation_equivalence": "checked at every listed live hop",
            "renewal": "checked as an exact Fraction identity at every listed live hop",
            "forced_letter_law": "d_next = v2(u)-1 at every listed exact read",
        },
        "stretch_digit_reading": {
            "forced_choice_census": forced_choice_census(),
            "series_law": (
                "m_0 = -sum_{r<n} 2^E_r/3^Delta_(r+1) "
                "+ 2^E_n m_n/3^Delta_n; checked exactly and modulo 2^E_n "
                "on every synthetic tail"
            ),
            "digit_block_law": (
                "-A_N/3^D_(N+1) = 2^e_N(-m_(N+1)/3^D_(N+1)), "
                "so the block is 0^e_N followed by 1"
            ),
        },
        "theorem_b": census,
        "mutations": mutation_results,
        "verdict": "PASS",
    }
    write_json(output, report)
    print(
        "GAP A EVIDENCE PASS: "
        f"{sum(x['anchors_checked'] for x in live.values())} canonical hops; "
        f"{sum(x['hops'] for x in synthetic)} synthetic exact hops; "
        f"{census['patterns']} periodic patterns through period 6; "
        "2/2 mutations red"
    )
    print(f"artifact: {output}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent / "output" / "report.json",
    )
    parser.add_argument(
        "--mutation",
        choices=("deposit_sign", "drop_supercriticality"),
    )
    args = parser.parse_args()
    if args.mutation == "deposit_sign":
        return mutation_deposit_sign(args.output)
    if args.mutation == "drop_supercriticality":
        return mutation_drop_supercriticality(args.output)
    return normal_run(args.output)


if __name__ == "__main__":
    raise SystemExit(main())
