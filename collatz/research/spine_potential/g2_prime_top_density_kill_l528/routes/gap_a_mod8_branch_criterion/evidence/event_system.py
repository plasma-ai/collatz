#!/usr/bin/env python3
"""Exact finite evidence for the reset-event composition.

This driver uses Python integers only.  It does *not* prove an infinite-orbit
claim.  It does check, exhaustively for every valid reset source X below the
requested bound, the symbolic event formulas against a literal shortcut-map
walk.  It also probes the exact overlap with band_deficit_partition's
``z=x+1`` block coordinate and builds finite certificates for the sparse,
maximal-factor-complexity reset-word creature used in the proof draft.

Normal usage::

    python3 event_system.py --limit 1048576 --output PATH

The normal run launches five mutations.  Every mutation must exit nonzero:

``event_power``
    Replace the exponent ``2h-1`` in the event map by ``2h+1``.
``delete_charge``
    Delete the ``-8^h`` part of the compounded positive carry.
``pair_closes_target``
    Assert the false pair-only closure reading; X=619 refutes it.
``sharpen_charge``
    Sharpen the exact local 16/15 charge factor to 1; X=38827 refutes it.
``intersection_d3``
    Assert that the d=3 face of the sibling block family lies in the
    depth-{1,2} GAP-A corner.

The output destination defaults beside this script.  Mutation logs follow the
chosen output destination, so a verifier can rerun into a separate directory.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
MUTATIONS = (
    "event_power",
    "delete_charge",
    "pair_closes_target",
    "sharpen_charge",
    "intersection_d3",
)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def raw_hop(x: int) -> tuple[int, int, int]:
    """One complete odd-anchor block of the literal plus shortcut map."""
    assert x > 0 and x & 1
    d = v2(x + 1)
    odd_tail = (x + 1) >> d
    even_value = pow(3, d) * odd_tail - 1
    g = v2(even_value)
    return d, g, even_value >> g


def literal_hop(x: int, d: int, g: int) -> int:
    y = x
    for _ in range(d):
        assert y & 1
        y = (3 * y + 1) // 2
    for _ in range(g):
        assert not (y & 1)
        y //= 2
    return y


def corner_admitted(x: int) -> bool:
    if x <= 0 or not (x & 1):
        return False
    d, g, _ = raw_hop(x)
    return d in (1, 2) and g == 1


def event_parameters(x: int) -> tuple[int, int, int]:
    """Return (w,r,u) on the valid reset-event domain."""
    y = x + 5
    assert y % 16 == 0 and v2(y) == 4
    w = y // 16
    assert w & 1
    e = v2(3 * w - 1)
    assert e >= 2 and e % 2 == 0
    r = e // 2
    u = (3 * w - 1) >> e
    assert r >= 1 and u & 1 and u % 3 == 2
    assert corner_admitted(x) and raw_hop(x)[:2] == (2, 1)
    return w, r, u


def return_candidate(x: int) -> tuple[int, int, int, list[int]]:
    """Literal depth-2 hop plus its r forced depth-1 hops."""
    _, r, u = event_parameters(x) if v2(x + 5) == 4 else return_parameters(x)
    anchors = [x]
    d, g, cur = raw_hop(x)
    assert (d, g) == (2, 1) and literal_hop(x, d, g) == cur
    anchors.append(cur)
    for _ in range(r):
        d, g, nxt = raw_hop(cur)
        assert (d, g) == (1, 1) and literal_hop(cur, d, g) == nxt
        cur = nxt
        anchors.append(cur)
    assert cur == 1 + 2 * pow(3, r + 1) * u
    return cur, r, u, anchors


def return_parameters(x: int) -> tuple[int, int, int]:
    """Return a dummy first entry plus (r,u) on any even-q depth-2 anchor."""
    assert x > 0 and x % 16 == 11 and raw_hop(x)[:2] == (2, 1)
    q = v2(3 * x - 1)
    assert q >= 4 and q % 2 == 0
    r = (q - 4) // 2
    u = (3 * x - 1) >> q
    assert u & 1 and u % 3 == 2
    return 0, r, u


def scan_events(limit: int, mutation: str | None) -> dict[str, Any]:
    sources = complete = incomplete = target_valid = target_invalid = 0
    literal_blocks = affine_checks = lowbit_checks = charge_checks = 0
    max_h = max_r = 0
    first_complete: dict[str, int] | None = None
    pair_only_witness: dict[str, int] | None = None
    sharp_charge_witness: dict[str, int] | None = None
    target_e_hist: dict[int, int] = {}

    for x in range(11, limit, 16):
        if v2(x + 5) != 4:
            continue
        w = (x + 5) // 16
        e = v2(3 * w - 1)
        if e < 2 or e % 2:
            continue
        w, r, u = event_parameters(x)
        sources += 1
        max_r = max(max_r, r)
        t = 1 + pow(3, r) * u
        v = v2(t)
        if v < 3 or v % 3:
            incomplete += 1
            continue

        complete += 1
        h = v // 3
        a = t >> (3 * h)
        assert a & 1 and h >= 1
        max_h = max(max_h, h)

        exponent = 2 * h + 1 if mutation == "event_power" else 2 * h - 1
        w_plus = pow(3, exponent) * a
        x_plus = 16 * w_plus - 5

        # Literal composition: the source r-block, then h-1 zero-reset
        # returns.  The final anchor need not lie in the next event domain.
        cur, rr, uu, anchors = return_candidate(x)
        assert (rr, uu) == (r, u)
        literal_blocks += len(anchors) - 1
        for _ in range(h - 1):
            assert v2(cur + 5) >= 7
            _, r0, _ = return_parameters(cur)
            assert r0 == 0
            cur, _, _, anchors0 = return_candidate(cur)
            literal_blocks += len(anchors0) - 1
        assert cur == x_plus, (mutation, x, h, cur, x_plus)

        # Event affine law q z+ = p z + c.
        z = 8 * (3 * w - 1)
        z_plus = 8 * (3 * w_plus - 1)
        p = pow(3, r + 2 * h)
        q = 1 << (2 * r + 3 * h)
        chi = pow(9, h) if mutation == "delete_charge" else pow(9, h) - pow(8, h)
        c = (1 << (2 * r + 3)) * chi
        assert q * z_plus == p * z + c, (mutation, x)
        affine_checks += 1

        # The local inequality behind the event-count charge law.  Since
        # 3^r u >= 15, 1+t <= (16/15)t.
        rhs_factor = 15 if mutation == "sharpen_charge" else 16
        assert 15 * (1 << (3 * h)) <= rhs_factor * pow(3, r) * u, (
            mutation, x, r, u, h, a
        )
        charge_checks += 1
        if a == 1 and sharp_charge_witness is None:
            sharp_charge_witness = {
                "X": x,
                "w": w,
                "r": r,
                "u": u,
                "h": h,
                "a": a,
                "two_to_3h": 1 << (3 * h),
                "three_to_r_u": pow(3, r) * u,
            }

        # The target-domain condition is separate from completion of the
        # zero-run block.
        e_plus = v2(3 * w_plus - 1)
        target_e_hist[e_plus] = target_e_hist.get(e_plus, 0) + 1
        if mutation == "pair_closes_target":
            assert e_plus >= 2 and e_plus % 2 == 0, (x, w, r, u, v, h, w_plus, e_plus)
        if e_plus >= 2 and e_plus % 2 == 0:
            target_valid += 1
            r_plus = e_plus // 2
            u_plus = (3 * w_plus - 1) >> e_plus
            bracket = pow(3, r + 2 * h) * u + pow(9, h) - pow(8, h)
            assert bracket == (1 << (3 * h + 2 * r_plus)) * u_plus
            assert v2(bracket) == 3 * h + 2 * r_plus
            lowbit_checks += 1
        else:
            target_invalid += 1
            if pair_only_witness is None:
                pair_only_witness = {
                    "X": x,
                    "w": w,
                    "r": r,
                    "u": u,
                    "v": v,
                    "h": h,
                    "odd_part": a,
                    "X_plus": x_plus,
                    "w_plus": w_plus,
                    "v2_3w_plus_minus_1": e_plus,
                }
        if first_complete is None:
            first_complete = {
                "X": x, "w": w, "r": r, "u": u, "v": v, "h": h,
                "w_plus": w_plus, "X_plus": x_plus,
            }

    assert sources and complete and incomplete and target_valid and target_invalid
    assert affine_checks == complete == charge_checks
    assert lowbit_checks == target_valid
    assert pair_only_witness is not None and pair_only_witness["X"] == 619
    assert sharp_charge_witness is not None and sharp_charge_witness["X"] == 38827
    return {
        "bound_X_strict": limit,
        "valid_reset_sources": sources,
        "completed_blocks": complete,
        "incomplete_blocks": incomplete,
        "target_event_valid_invalid": [target_valid, target_invalid],
        "literal_anchor_blocks_walked": literal_blocks,
        "affine_checks": affine_checks,
        "lowbit_target_checks": lowbit_checks,
        "local_charge_checks": charge_checks,
        "max_r": max_r,
        "max_h": max_h,
        "target_e_histogram": dict(sorted(target_e_hist.items())),
        "first_complete": first_complete,
        "pair_only_closure_counterexample": pair_only_witness,
        "sharp_16_over_15_witness": sharp_charge_witness,
    }


def scan_band_comparison(limit: int, mutation: str | None) -> dict[str, Any]:
    d2 = d3 = identity_checks = 0
    first_d2: dict[str, int] | None = None
    first_d3: dict[str, int] | None = None
    for x in range(1, limit, 2):
        d, g, xn = raw_hop(x)
        if d not in (2, 3) or g != 1:
            continue
        z, zn = x + 1, xn + 1
        assert (1 << (d + 1)) * zn == pow(3, d) * z + (1 << d)
        identity_checks += 1
        if d == 2:
            d2 += 1
            assert xn * 8 == 9 * x + 5
            assert 8 * (xn + 5) == 9 * (x + 5)
            if first_d2 is None:
                first_d2 = {"x": x, "x_next": xn, "z": z, "z_next": zn}
        else:
            d3 += 1
            if mutation == "intersection_d3":
                assert d in (1, 2), (x, d, g, xn)
            assert not (d in (1, 2))
            if first_d3 is None:
                first_d3 = {"x": x, "x_next": xn, "z": z, "z_next": zn}

    # Finite constant-d=2 cylinders on the exact intersection.  The
    # translation Y=z+4 makes the affine sibling map Y -> 9Y/8.
    constant_prefixes = []
    for n in range(1, 10):
        x = (1 << (3 * n + 4)) - 5
        x0 = x
        for _ in range(n):
            d, g, xn = raw_hop(x)
            assert (d, g) == (2, 1)
            assert 8 * (xn + 5) == 9 * (x + 5)
            x = xn
        constant_prefixes.append({"length": n, "seed": x0, "terminal": x})

    assert d2 and d3 and first_d2 is not None and first_d3 is not None
    # Multi-block explicit-orbit probe, not just isolated edges.  Search all
    # odd seeds under the same bound and retain the longest literal prefix in
    # the sibling {2,3}, gap-one family.
    longest: dict[str, Any] = {"length": 0}
    orbit_identity_checks = 0
    for x0 in range(1, limit, 2):
        x = x0
        depths: list[int] = []
        values = [x]
        for _ in range(32):
            d, g, xn = raw_hop(x)
            if d not in (2, 3) or g != 1:
                break
            z, zn = x + 1, xn + 1
            assert (1 << (d + 1)) * zn == pow(3, d) * z + (1 << d)
            orbit_identity_checks += 1
            depths.append(d)
            values.append(xn)
            x = xn
        if len(depths) > longest["length"]:
            longest = {
                "length": len(depths),
                "seed": x0,
                "depths": depths,
                "values": values,
            }
    return {
        "bound_x_strict": limit,
        "sibling_d2_edges": d2,
        "sibling_d3_edges": d3,
        "block_identity_checks": identity_checks,
        "alphabet_intersection": [2],
        "coordinate_translation_on_intersection": "Y = z + 4; Y_next = 9Y/8",
        "first_d2_edge": first_d2,
        "first_d3_mismatch": first_d3,
        "explicit_orbit_identity_checks": orbit_identity_checks,
        "longest_explicit_mixed_prefix": longest,
        "constant_d2_finite_cylinders": constant_prefixes,
    }


def creature_certificates(max_n: int = 8) -> dict[str, Any]:
    """Finite checks for the proof's sparse maximal-complexity construction.

    At stage n, B_n is the concatenation of all binary words of length n.
    It is placed after a zero gap at a position S_n=2^E_n with E_n chosen
    so the cumulative reset count through B_n is at most E_n/n^2.  The proof
    draft gives the asymptotic construction; here we check its exact finite
    stage certificates without allocating the huge zero gaps.
    """
    cumulative_ones = 0
    previous_exponent = 0
    rows = []
    for n in range(1, max_n + 1):
        words = [tuple(bits) for bits in itertools.product((0, 1), repeat=n)]
        block = tuple(bit for word in words for bit in word)
        block_ones = sum(block)
        cumulative_ones += block_ones
        exponent = max(previous_exponent + 2, n * n * (cumulative_ones + 1))
        previous_exponent = exponent
        factors = {block[i:i + n] for i in range(len(block) - n + 1)}
        assert set(words).issubset(factors)
        assert cumulative_ones * n * n <= exponent
        rows.append({
            "n": n,
            "block_length": len(block),
            "block_ones": block_ones,
            "cumulative_ones": cumulative_ones,
            "placement_log2": exponent,
            "all_binary_n_words_present": len(set(words)),
            "factor_complexity_certificate": len(factors),
            "reset_over_log2_position_upper_bound": [cumulative_ones, exponent],
        })
    return {
        "construction": "concatenate every n-word at stage n; separate stages by zero gaps",
        "stages_checked": max_n,
        "rows": rows,
        "asymptotic_rule": "E_n >= n^2(Q_n+1) gives Q_n/log2(S_n) <= 1/n^2",
    }


def mutation_run(limit: int, name: str) -> None:
    assert name in MUTATIONS
    if name == "intersection_d3":
        scan_band_comparison(min(limit, 1 << 16), name)
    else:
        scan_events(limit, name)


def run_mutations(limit: int, output: Path) -> dict[str, Any]:
    log_dir = output.parent / f"{output.stem}.mutations"
    log_dir.mkdir(parents=True, exist_ok=True)
    results: dict[str, Any] = {}
    for name in MUTATIONS:
        script = Path(__file__).resolve()
        cmd = [sys.executable, str(script), "--limit", str(limit),
               "--mutation", name, "--output", str(output)]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        # The committed log is a mathematical artifact, not an execution
        # trace.  Render a location-independent command and require the
        # mutation process to emit a concise deterministic refutation rather
        # than a traceback containing machine-local source paths.
        display_cmd = ["python3", Path(__file__).name, "--limit", str(limit),
                       "--mutation", name, "--output", output.name]
        log = "COMMAND: " + " ".join(display_cmd) + "\n" + \
              f"EXIT: {proc.returncode}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        log_path = log_dir / f"{name}.log"
        log_path.write_text(log)
        if proc.returncode == 0:
            raise AssertionError(f"mutation survived: {name}")
        if "MUTATION FIRED" not in proc.stdout:
            raise AssertionError(f"mutation {name} failed without a deterministic refutation")
        results[name] = {
            "exit_code": proc.returncode,
            "log": str(Path(f"{output.stem}.mutations") / f"{name}.log"),
            "stderr_sha256": hashlib.sha256(proc.stderr.encode()).hexdigest(),
        }
    return results


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=1 << 20)
    ap.add_argument("--output", type=Path, default=HERE / "reset_event_system.json")
    ap.add_argument("--mutation", choices=MUTATIONS)
    args = ap.parse_args()
    if args.limit <= 38828:
        raise SystemExit("--limit must exceed 38827 to exercise all named teeth")
    if args.mutation:
        try:
            mutation_run(args.limit, args.mutation)
        except AssertionError as exc:
            print(f"MUTATION FIRED {args.mutation}: {exc}")
            return 1
        print(f"MUTATION SURVIVED {args.mutation}: no refuting witness found")
        return 0

    result = {
        "arithmetic": "exact Python integers only",
        "scope": "finite exhaustive reset sources and finite word certificates; no infinite conclusion by computation",
        "events": scan_events(args.limit, None),
        "band_comparison": scan_band_comparison(min(args.limit, 1 << 18), None),
        "creature": creature_certificates(),
    }
    result["mutations_refuted"] = run_mutations(args.limit, args.output)
    result["pass"] = True
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end="")
    ev = result["events"]
    bc = result["band_comparison"]
    print(
        "RESET EVENT SYSTEM PASS: "
        f"{ev['valid_reset_sources']} valid event sources below {args.limit}; "
        f"{ev['completed_blocks']} completed blocks walked literally; "
        f"targets valid/invalid {ev['target_event_valid_invalid'][0]}/"
        f"{ev['target_event_valid_invalid'][1]}; {ev['affine_checks']} affine and "
        f"{ev['lowbit_target_checks']} low-bit checks; sibling d=2/d=3 edges "
        f"{bc['sibling_d2_edges']}/{bc['sibling_d3_edges']}; "
        f"{len(MUTATIONS)}/{len(MUTATIONS)} mutations rejected."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
