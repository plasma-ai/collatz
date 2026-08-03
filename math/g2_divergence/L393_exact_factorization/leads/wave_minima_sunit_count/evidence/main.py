#!/usr/bin/env python3
"""Exact probe for bounded-depth present-dominated (pd) checkpoints.

The driver accepts an output directory, defaulting to a fresh directory under
the system temp dir -- never inside evidence/ (committed outputs carry zero
evidentiary weight; verify by re-running).  Every
orbit used here is followed to an actual repeated state, so D3 and the pd
predicate are evaluated on the full eventually-periodic orbit, not merely on
the displayed prefix.  Integer arithmetic is exact throughout.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable
from itertools import combinations


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def t_step(x: int, sign: int = 1) -> int:
    assert x > 0 and sign in (-1, 1)
    return x // 2 if x % 2 == 0 else (3 * x + sign) // 2


def clock_depth(x: int, sign: int = 1) -> int:
    y = x + sign
    if y <= 0:
        # The minus-map fixed point 1 has x-1=0 and is outside the clock.
        raise ValueError("the signed clock is undefined at x + sign = 0")
    return v2(y)


@dataclass(frozen=True)
class Orbit:
    seed: int
    sign: int
    states: tuple[int, ...]
    cycle_start: int
    d3: tuple[int, ...]
    depths: tuple[int, ...]

    @property
    def cycle(self) -> tuple[int, ...]:
        return self.states[self.cycle_start :]

    @property
    def pd(self) -> tuple[bool, ...]:
        return tuple(q == 3 * d for q, d in zip(self.d3, self.depths))


def exact_eventual_orbit(seed: int, sign: int = 1, max_steps: int = 200_000) -> Orbit:
    """Follow to a repeat and solve D3 exactly by cycle plus back recursion."""
    seen: dict[int, int] = {}
    states: list[int] = []
    x = seed
    while x not in seen:
        if len(states) >= max_steps:
            raise RuntimeError(f"no repeat within {max_steps} steps for seed {seed}")
        # Avoid the minus fixed point, where v2(x-1) is undefined.
        if sign == -1 and x == 1:
            raise RuntimeError("minus orbit entered x=1, outside the x-1 clock")
        seen[x] = len(states)
        states.append(x)
        x = t_step(x, sign)
    cycle_start = seen[x]
    depths = [clock_depth(z, sign) for z in states]
    ell = len(states) - cycle_start
    assert ell > 0

    # A further full cycle subtracts 2*ell from every discounted term, so one
    # traversal contains the maximum.
    d3 = [0] * len(states)
    for i in range(cycle_start, len(states)):
        offset = i - cycle_start
        d3[i] = max(
            3 * depths[cycle_start + ((offset + k) % ell)] - 2 * k
            for k in range(ell)
        )
    for i in range(cycle_start - 1, -1, -1):
        d3[i] = max(3 * depths[i], d3[i + 1] - 2)

    # Recursion plus independent direct maxima on representative indices.
    for i in range(len(states)):
        nxt = i + 1 if i + 1 < len(states) else cycle_start
        assert d3[i] == max(3 * depths[i], d3[nxt] - 2)
    sample_indices = sorted({0, cycle_start // 2, max(0, cycle_start - 1), cycle_start})
    for i in sample_indices:
        brute = max(
            3 * clock_depth(states[(i + k) if i + k < len(states)
                                   else cycle_start + ((i + k - cycle_start) % ell)], sign)
            - 2 * k
            for k in range((len(states) - i) + ell)
        )
        assert d3[i] == brute
    return Orbit(seed, sign, tuple(states), cycle_start, tuple(d3), tuple(depths))


def integer_digest(n: int) -> str:
    raw = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    return hashlib.sha256(raw).hexdigest()


def carry_data(
    orb: Orbit, start: int, end: int, *, include_values: bool = True
) -> dict[str, object]:
    """Unroll T from start to end as 2^E*b - 3^k*a = sign*c."""
    assert 0 <= start < end < len(orb.states)
    odd_positions = [s for s in range(start, end) if orb.states[s] % 2]
    terms: list[dict[str, int]] = []
    for s in odd_positions:
        threes_after = sum(orb.states[r] % 2 for r in range(s + 1, end))
        local_time = s - start
        terms.append(
            {
                "three_exponent": threes_after,
                "two_exponent": local_time,
                "value": pow(3, threes_after) * pow(2, local_time),
            }
        )
    carry_abs = sum(t["value"] for t in terms)
    E = end - start
    k = len(odd_positions)
    lhs = pow(2, E) * orb.states[end] - pow(3, k) * orb.states[start]
    assert lhs == orb.sign * carry_abs

    runs: list[list[int]] = []
    for s in odd_positions:
        if not runs or s != runs[-1][-1] + 1:
            runs.append([s])
        else:
            runs[-1].append(s)
    compressed: Counter[tuple[int, int]] = Counter()
    grouped_pairs: list[tuple[int, int]] = []
    for run in runs:
        a = run[0] - start
        run_len = len(run)
        later = sum(orb.states[q] % 2 for q in range(run[-1] + 1, end))
        P = pow(2, a) * pow(3, later + run_len)
        N = pow(2, a + run_len) * pow(3, later)
        grouped_pairs.append((P, N))
        if run_len == 1:
            compressed[(a, later)] += 1
        else:
            compressed[(a, later + run_len)] += 1
            compressed[(a + run_len, later)] -= 1
    compressed_terms = [
        {"coefficient": coeff, "two_exponent": ab[0], "three_exponent": ab[1]}
        for ab, coeff in sorted(compressed.items())
        if coeff
    ]
    compressed_value = sum(
        z["coefficient"] * pow(2, z["two_exponent"]) * pow(3, z["three_exponent"])
        for z in compressed_terms
    )
    assert compressed_value == carry_abs
    grouped_check: dict[str, object] | None = None
    if runs:
        final = pow(2, E) * orb.states[end]
        initial = pow(3, k) * orb.states[start]
        Ps = [pair[0] for pair in grouped_pairs]
        Ns = [pair[1] for pair in grouped_pairs]
        grouped_terms = (
            [final, -initial] + [-value for value in Ps] + Ns
            if orb.sign == 1
            else [final, -initial] + Ps + [-value for value in Ns]
        )
        assert sum(grouped_terms) == 0
        q0 = v2(orb.states[start])
        assert runs[0][0] - start == q0
        assert v2(initial) == v2(Ps[0]) == q0
        for idx, (left, right) in enumerate(zip(runs, runs[1:])):
            assert left[-1] + 1 < right[0]
            assert v2(grouped_pairs[idx][1]) < v2(grouped_pairs[idx + 1][0])
        last_end = runs[-1][-1] - start + 1
        assert v2(final) >= last_end == v2(Ns[-1])
        if orb.sign == 1 and len(runs) <= 4:
            for mask in range(1, (1 << len(grouped_terms)) - 1):
                assert sum(
                    value
                    for i, value in enumerate(grouped_terms)
                    if mask >> i & 1
                ) != 0
        grouped_check = {
            "run_count": len(runs),
            "term_count_before_normalization": 2 * len(runs) + 2,
            "term_count_after_normalization": 2 * len(runs) + 1,
            "boundary_and_strict_valuation_structure_verified": True,
            "all_proper_subsums_exhausted": orb.sign == 1 and len(runs) <= 4,
        }
    row: dict[str, object] = {
        "start_index": start,
        "end_index": end,
        "start_value_bits": orb.states[start].bit_length(),
        "end_value_bits": orb.states[end].bit_length(),
        "start_depth": orb.depths[start],
        "end_depth": orb.depths[end],
        "E": E,
        "k": k,
        "signed_carry": lhs,
        "monomial_count": len(terms),
        "terms": terms,
        "odd_run_count": len(runs),
        "run_compression_monomial_count": len(compressed_terms),
        "run_compression_terms": compressed_terms,
        "run_compression_is_only_an_upper_bound": True,
        "grouped_sunit_nondegeneracy_check": grouped_check,
        "identity": (
            f"2^{E}*{orb.states[end]} - 3^{k}*{orb.states[start]} = {lhs}"
            if include_values
            else f"2^{E}*x_end - 3^{k}*x_start = {lhs}"
        ),
    }
    if include_values:
        row["start_value"] = orb.states[start]
        row["end_value"] = orb.states[end]
    else:
        row["start_value_sha256"] = integer_digest(orb.states[start])
        row["end_value_sha256"] = integer_digest(orb.states[end])
    return row


def analyze(orb: Orbit, depth_bounds: Iterable[int]) -> dict[str, object]:
    # The divergent hypothesis would exclude the eventual cycle.  Counts and
    # interval data therefore use the genuine preperiod only.
    pre = range(orb.cycle_start)
    rows: dict[str, object] = {}
    for V in depth_bounds:
        selected = [i for i in pre if orb.pd[i] and orb.depths[i] <= V]
        blocks = Counter(orb.states[i].bit_length() - 1 for i in selected)
        counts = []
        for j in sorted(blocks):
            n = blocks[j]
            scale = Fraction(pow(2, j), pow(j, 3)) if j > 0 else None
            counts.append(
                {
                    "j": j,
                    "N_j": n,
                    "scale_eps_1": str(scale) if scale is not None else None,
                    "N_over_scale_eps_1": str(Fraction(n, 1) / scale)
                    if scale is not None
                    else None,
                }
            )
        intervals = [carry_data(orb, a, b) for a, b in zip(selected, selected[1:])]
        rows[str(V)] = {
            "selected_indices": selected,
            "selected_values": [orb.states[i] for i in selected],
            "block_counts": counts,
            "intervals": intervals,
            "max_carry_monomials": max((r["monomial_count"] for r in intervals), default=0),
            "max_interval_length": max((r["E"] for r in intervals), default=0),
        }
    return {
        "seed": orb.seed,
        "sign": orb.sign,
        "steps_to_repeat": len(orb.states),
        "cycle_start": orb.cycle_start,
        "cycle": list(orb.cycle),
        "preperiod_pd_count": sum(orb.pd[: orb.cycle_start]),
        "depth_bounds": rows,
    }


def anchor_hop_rows(orb: Orbit) -> list[dict[str, object]]:
    """Check the four-term equation between maximal-odd-run starts."""
    anchors = [
        i
        for i in range(orb.cycle_start)
        if orb.states[i] % 2 == 1 and (i == 0 or orb.states[i - 1] % 2 == 0)
    ]
    rows: list[dict[str, object]] = []
    for a, b in zip(anchors, anchors[1:]):
        x, xp = orb.states[a], orb.states[b]
        d = orb.depths[a]
        assert d >= 1
        assert all(orb.states[a + q] % 2 for q in range(d))
        assert orb.states[a + d] % 2 == 0
        g = b - a - d
        assert g >= 1 and all(orb.states[a + d + q] % 2 == 0 for q in range(g))
        A = pow(2, d + g) * xp
        B = pow(3, d) * x
        P = pow(3, d)
        Q = pow(2, d)
        if orb.sign == 1:
            assert A + Q == B + P
            lhs_terms = (A, Q, -B)
            normalized_equation = "A/P + Q/P - B/P = 1"
        else:
            assert A + P == B + Q
            lhs_terms = (B, Q, -A)
            normalized_equation = "B/P + Q/P - A/P = 1"
        # Every nonempty proper left subsum in the L611 normalization is nonzero.
        subsums = []
        for size in (1, 2):
            for inds in combinations(range(3), size):
                value = sum(lhs_terms[i] for i in inds)
                assert value != 0
                subsums.append({"indices": list(inds), "numerator_over_P": value})
        rows.append(
            {
                "start_index": a,
                "end_index": b,
                "x": x,
                "x_prime": xp,
                "d": d,
                "g": g,
                "A": A,
                "B": B,
                "P": P,
                "Q": Q,
                "identity": "A+Q=B+P" if orb.sign == 1 else "A+P=B+Q",
                "normalized_equation": normalized_equation,
                "all_six_proper_left_subsums_nonzero": True,
                "proper_left_subsums": subsums,
            }
        )
    return rows


def anchor_multihop_checks(
    hops: list[dict[str, object]], max_width: int = 4
) -> dict[str, int]:
    """Check the iterated fixed-hop S-unit identity and nondegeneracy.

    For W consecutive hops put A_i=sum_{j<i}(d_j+g_j) and
    D_i=sum_{j>=i}d_j.  The expanded identity has two valuation-zero
    terms and otherwise strictly ordered 2-adic valuations.  Exhausting all
    proper subsums here is a finite control for the analytic parity proof.
    """
    counts: dict[str, int] = {}
    for W in range(1, max_width + 1):
        count = 0
        for left in range(0, len(hops) - W + 1):
            block = hops[left : left + W]
            assert all(
                block[i]["end_index"] == block[i + 1]["start_index"]
                for i in range(W - 1)
            )
            ds = [int(row["d"]) for row in block]
            gs = [int(row["g"]) for row in block]
            prefix = [0]
            for d, g in zip(ds, gs):
                prefix.append(prefix[-1] + d + g)
            suffix = [0] * (W + 1)
            for i in range(W - 1, -1, -1):
                suffix[i] = suffix[i + 1] + ds[i]
            x0 = int(block[0]["x"])
            xW = int(block[-1]["x_prime"])
            final = pow(2, prefix[W]) * xW
            initial = pow(3, suffix[0]) * x0
            positive_carry = [
                pow(2, prefix[i]) * pow(3, suffix[i]) for i in range(W)
            ]
            negative_carry = [
                pow(2, prefix[i] + ds[i]) * pow(3, suffix[i + 1])
                for i in range(W)
            ]
            signed_terms = (
                [final, -initial]
                + [-value for value in positive_carry]
                + negative_carry
            )
            assert sum(signed_terms) == 0
            ordered_even_terms = []
            for i in range(W):
                ordered_even_terms.append(negative_carry[i])
                if i + 1 < W:
                    ordered_even_terms.append(positive_carry[i + 1])
            ordered_even_terms.append(final)
            valuations = [v2(value) for value in ordered_even_terms]
            assert valuations == sorted(set(valuations))
            assert v2(initial) == v2(positive_carry[0]) == 0
            # Full nondegeneracy, checked exhaustively for W <= 4.
            for mask in range(1, (1 << len(signed_terms)) - 1):
                assert sum(
                    value for i, value in enumerate(signed_terms) if mask >> i & 1
                ) != 0
            count += 1
        counts[str(W)] = count
    return counts


def plus_stopping_records(limit: int) -> list[dict[str, int]]:
    records: list[dict[str, int]] = []
    best = -1
    for seed in range(2, limit + 1):
        orb = exact_eventual_orbit(seed, 1)
        if len(orb.cycle) != 2 or set(orb.cycle) != {1, 2}:
            raise AssertionError(f"unexpected plus cycle below {limit}: {orb.cycle}")
        if orb.cycle_start > best:
            best = orb.cycle_start
            records.append({"seed": seed, "preperiod_length": best})
    return records


def synthetic_all_odd(N: int) -> dict[str, object]:
    seed = pow(2, N) - 1
    orb = exact_eventual_orbit(seed, 1)
    formula_ok = all(
        orb.states[t] == pow(3, t) * pow(2, N - t) - 1 for t in range(N + 1)
    )
    parity_ok = all(orb.states[t] % 2 == 1 for t in range(N))
    assert formula_ok and parity_ok
    row = analyze(orb, (0, 1, 2, 3, 4))
    row["terras_prefix"] = {
        "length": N,
        "residue_class": f"-1 mod 2^{N}",
        "all_odd_verified": parity_ok,
        "closed_form_verified": formula_ok,
    }
    return row


def unbounded_carry_completion(r: int) -> dict[str, object]:
    """L582-style completion with consecutive depth-zero pd endpoints.

    The displayed word is 0^L 1^r 00, L=ceil(3r/2).  Its carry is
    2^L(3^r-2^r), congruent to -2^(L+r) modulo 3^r.  Since 2 is primitive
    modulo 3^r and -1=2^(3^(r-1)), the chosen E solves the completion
    congruence explicitly; adding full orders handles the small r cases.
    """
    assert r >= 1
    L = (3 * r + 1) // 2
    word = [0] * L + [1] * r + [0, 0]
    N = len(word)
    carry = pow(2, L) * (pow(3, r) - pow(2, r))
    order = 2 * pow(3, r - 1)
    E = L + r + pow(3, r - 1)
    while E < N + 2 or pow(2, E) <= carry:
        E += order
    assert (pow(2, E, pow(3, r)) - carry) % pow(3, r) == 0
    seed = (pow(2, E) - carry) // pow(3, r)
    orb = exact_eventual_orbit(seed, 1)
    assert [orb.states[i] % 2 for i in range(N)] == word
    endpoint = L + r
    assert orb.depths[0] == orb.depths[endpoint] == 0
    assert orb.pd[0] and orb.pd[endpoint]
    assert not any(
        orb.pd[i] and orb.depths[i] == 0 for i in range(1, endpoint)
    )
    interval = carry_data(orb, 0, endpoint, include_values=False)
    assert interval["monomial_count"] == r
    return {
        "r": r,
        "L": L,
        "word": f"0^{L} 1^{r} 00",
        "N": N,
        "completion_exponent_E": E,
        "seed_bit_length": seed.bit_length(),
        "seed_sha256": integer_digest(seed),
        "completion_congruence_verified": True,
        "start_and_endpoint_pd_depth_zero": True,
        "consecutive_among_depth_zero_pd_times": True,
        "interval": interval,
    }


def twin_cycle_control(seed: int) -> dict[str, object]:
    orb = exact_eventual_orbit(seed, -1)
    # On a repeated cycle every cycle pd checkpoint repeats infinitely, and
    # its value-prime support is automatically finite.  This is a control,
    # not a divergent counterexample.
    cycle_rows = []
    for i in range(orb.cycle_start, len(orb.states)):
        cycle_rows.append(
            {
                "value": orb.states[i],
                "depth_v2_x_minus_1": orb.depths[i],
                "d3": orb.d3[i],
                "pd": orb.pd[i],
            }
        )
    return {"seed": seed, "cycle": list(orb.cycle), "cycle_rows": cycle_rows}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=None,
    )
    parser.add_argument("--record-limit", type=int, default=10_000)
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    if args.output_dir is None:
        args.output_dir = Path(tempfile.mkdtemp(prefix="wave_minima_probe_"))
    args.output_dir.mkdir(parents=True, exist_ok=True)

    record_limit = min(args.record_limit, 2_000) if args.quick else args.record_limit
    records = plus_stopping_records(record_limit)
    named_seeds = sorted({27, 703, 6171, 77031, *(r["seed"] for r in records[-5:])})
    real = [analyze(exact_eventual_orbit(seed), (0, 1, 2, 3, 4)) for seed in named_seeds]
    synthetic_depths = (24, 32) if args.quick else (24, 32, 40, 48, 64)
    carry_depths = range(1, 8) if args.quick else range(1, 11)
    synthetic = [synthetic_all_odd(N) for N in synthetic_depths]
    carry_family = [unbounded_carry_completion(r) for r in carry_depths]
    twin = [twin_cycle_control(seed) for seed in (5, 17)]
    anchor_rows = [
        {"seed": seed, "hops": anchor_hop_rows(exact_eventual_orbit(seed, 1))}
        for seed in named_seeds
    ]
    anchor_multihop = [
        {"seed": row["seed"], "window_counts": anchor_multihop_checks(row["hops"])}
        for row in anchor_rows
    ]

    payload = {
        "arithmetic": "exact Python integers and Fraction",
        "wave_minimum_convention": (
            "a wave minimum is a L527 present-dominated checkpoint; only "
            "preperiod checkpoints enter divergent-hypothesis proxy counts"
        ),
        "count_scale": "epsilon=1 specialization 2^j/j^3",
        "record_search_limit": record_limit,
        "stopping_records": records,
        "real_orbits": real,
        "terras_all_odd_prefixes": synthetic,
        "unbounded_carry_completion_family": carry_family,
        "twin_controls": twin,
        "anchor_sunit_hops": anchor_rows,
        "anchor_multihop_non_degeneracy": anchor_multihop,
        "ghost_answer": (
            "L34's ghost ray has abstract points with no integer values and "
            "therefore no prime factorization or v2(x+1) clock; the instrument "
            "cannot even be interpreted there."
        ),
        "ess_binding_note": (
            "For an interval with k odd steps the exact carry has k positive "
            "2^a*3^b monomials. A fixed-arity ESS application would have "
            "arity k+2 after moving the two endpoint terms to one side. The "
            "probe tests whether k stays bounded under bounded endpoint depth."
        ),
    }
    target = args.output_dir / "results.json"
    target.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    all_intervals = []
    for family in (real, synthetic):
        for orbit in family:
            for V, row in orbit["depth_bounds"].items():
                for interval in row["intervals"]:
                    all_intervals.append((interval["monomial_count"], interval["E"], orbit["seed"], V, interval))
    all_intervals.sort(reverse=True, key=lambda x: (x[0], x[1]))
    all_run_intervals = []
    for family in (real, synthetic):
        for orbit in family:
            for V, row in orbit["depth_bounds"].items():
                for interval in row["intervals"]:
                    all_run_intervals.append(
                        (
                            interval["odd_run_count"],
                            interval["run_compression_monomial_count"],
                            interval["monomial_count"],
                            orbit["seed"],
                            V,
                        )
                    )
    all_run_intervals.sort(reverse=True)
    grouped_positive_count = sum(
        interval[4]["grouped_sunit_nondegeneracy_check"] is not None
        for interval in all_intervals
    )
    grouped_exhaustive_count = sum(
        bool(
            interval[4]["grouped_sunit_nondegeneracy_check"]
            and interval[4]["grouped_sunit_nondegeneracy_check"][
                "all_proper_subsums_exhausted"
            ]
        )
        for interval in all_intervals
    )
    anchor_hop_count = sum(len(row["hops"]) for row in anchor_rows)
    anchor_multihop_count = sum(
        sum(int(value) for value in row["window_counts"].values())
        for row in anchor_multihop
    )
    assert anchor_hop_count == (229 if args.quick else 258)
    expected_interval_count = 2_625 if args.quick else 5_188
    assert len(all_intervals) == expected_interval_count
    assert any(
        interval["E"] == 52
        and interval["k"] == 35
        and interval.get("start_value") == 388
        and interval.get("end_value") == 4616
        and interval["signed_carry"] == 1_376_376_381_530_323_220
        for _, _, _, _, interval in all_intervals
    )
    assert {tuple(row["cycle"]) for row in twin} == {
        (5, 7, 10),
        (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34),
    }
    summary = [
        "Exact bounded-depth pd-checkpoint probe",
        f"record search: seeds <= {record_limit}; {len(records)} successive records",
        f"real seeds: {named_seeds}",
        "synthetic all-odd Terras prefixes: " + ",".join(map(str, synthetic_depths)),
        f"symbolic/L582 carry family checked for r=1..{max(carry_depths)}",
        f"intervals analyzed: {len(all_intervals)}",
        f"consecutive maximal-odd-run anchor hops checked: {anchor_hop_count} (all four-term identities and nondegeneracy subsums)",
        f"anchor windows of widths 1..4 checked after expansion: {anchor_multihop_count} (all proper subsums)",
        f"positive-run grouped intervals checked: {grouped_positive_count}; all proper subsums exhausted on {grouped_exhaustive_count}",
    ]
    if all_intervals:
        m, E, seed, V, interval = all_intervals[0]
        summary += [
            f"largest carry: {m} monomials (E={E}, seed={seed}, V={V})",
            f"identity: {interval['identity']}",
        ]
    if all_run_intervals:
        rr, cc, raw, seed, V = all_run_intervals[0]
        summary += [
            f"largest odd-run count: {rr}; standard run compression uses {cc} signed monomials (raw={raw}, seed={seed}, V={V})",
        ]
    last_r = carry_family[-1]["r"]
    assert carry_family[-1]["interval"]["monomial_count"] == last_r
    assert max((x[0] for x in all_intervals), default=0) >= 35
    assert max((x[0] for x in all_run_intervals), default=0) >= 13
    summary += [
        f"carry-family endpoint: r={last_r} gives {last_r} monomials between consecutive depth-0 pd checkpoints",
    ]
    summary += [
        "twin controls: exact 3n-1 cycles from seeds 5 and 17",
        "ghost control: not interpretable (no arithmetic values)",
        f"full JSON: {target.name}",
        "RESULT PASS",
    ]
    (args.output_dir / "summary.txt").write_text("\n".join(summary) + "\n")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
