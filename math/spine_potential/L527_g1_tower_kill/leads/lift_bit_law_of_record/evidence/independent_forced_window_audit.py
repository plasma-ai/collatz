#!/usr/bin/env python3
"""Independent exhaustive audit of the lift and forced-window formulas.

Unlike lift_bit_grammar_check.py, this driver first enumerates the actual
parity-vector bijection by iterating every residue x modulo 2^N.  It never
uses the inverse-cylinder formula to construct the realizing residue.
It then tests the candidate formulas against those brute-force residues for
every binary word of lengths 1..12.

The optional positional argument is the JSON output path.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(x: int, n: int) -> tuple[int, ...]:
    ans = []
    for _ in range(n):
        ans.append(x & 1)
        x = step(x)
    return tuple(ans)


def iterate(x: int, n: int) -> int:
    for _ in range(n):
        x = step(x)
    return x


def eta_integer(eta: list[int], start: int, length: int) -> int:
    return sum(eta[start + j] << j for j in range(length))


def anchors(word: tuple[int, ...]) -> list[tuple[int, int]]:
    out = []
    i = 0
    while i < len(word):
        if word[i] == 0:
            i += 1
            continue
        r = i
        while i < len(word) and word[i] == 1:
            i += 1
        if i < len(word):
            out.append((r, i - r))
    return out


def main() -> int:
    words = prefixes = run_windows = maximal_windows = combined = 0
    dropped_plus_one_fires = 0
    wrong_sigma_fires = 0

    for n in range(1, 13):
        table: dict[tuple[int, ...], int] = {}
        for residue in range(1 << n):
            w = parity_word(residue, n)
            if w in table:
                raise AssertionError(("parity map collision", n, w))
            table[w] = residue
        if len(table) != 1 << n:
            raise AssertionError(("parity map not onto", n))

        for word, r_full in table.items():
            words += 1
            gs = [1]
            cs = [0]
            rs = [0]
            aa = [0]
            eta = []
            for k, w in enumerate(word):
                r_k = r_full % (1 << k)
                r_next = r_full % (1 << (k + 1))
                if r_k != rs[-1]:
                    raise AssertionError(("brute prefix incompatibility", n, k))
                bit = (r_next - r_k) >> k
                eta.append(bit)

                g, c = gs[-1], cs[-1]
                a_affine = (g * r_k + c) // (1 << k)
                a_brute = iterate(r_k, k)
                if a_affine != a_brute or a_affine != aa[-1]:
                    raise AssertionError(("endpoint disagreement", n, k))

                old = (-c * pow(g, -1, 1 << (k + 1))) % (1 << (k + 1))
                beta = (old >> k) & 1
                if bit != (beta ^ w) or bit != ((a_brute + w) & 1):
                    raise AssertionError(("unified digit law failed", n, k))
                if bit != (beta ^ (1 - w)):
                    wrong_sigma_fires += 1

                c_next = (3 if w else 1) * c + w * (1 << k)
                g_next = (3 if w else 1) * g
                a_next = iterate(r_next, k + 1)
                gs.append(g_next)
                cs.append(c_next)
                rs.append(r_next)
                aa.append(a_next)
                prefixes += 1

            aps = anchors(word)
            for r, d in aps:
                mod_d = 1 << d
                q_d = eta_integer(eta, r, d)
                expected_d = (-(aa[r] + 1) * pow(gs[r], -1, mod_d)) % mod_d
                if q_d != expected_d:
                    raise AssertionError(("run formula", n, word, r))
                run_windows += 1

                mod = 1 << (d + 1)
                q = eta_integer(eta, r, d + 1)
                expected = ((1 << d) - aa[r] - 1) * pow(gs[r], -1, mod) % mod
                if q != expected:
                    raise AssertionError(("maximal formula", n, word, r))
                mutated = ((1 << d) - aa[r]) * pow(gs[r], -1, mod) % mod
                if mutated != q:
                    dropped_plus_one_fires += 1
                maximal_windows += 1

            for (r, d), (rp, _dp) in zip(aps, aps[1:]):
                e = r + d
                ggap = rp - e
                length = d + ggap
                q = eta_integer(eta, r, length)
                mod = 1 << length
                inv3 = pow(pow(3, d, 1 << ggap), -1, 1 << ggap)
                target = (1 << d) * inv3
                expected = (target - aa[r] - 1) * pow(gs[r], -1, mod) % mod
                if q != expected:
                    raise AssertionError(("combined formula", n, word, r, rp))
                y = aa[r] + gs[r] * q
                h = (y + 1) >> d
                if (pow(3, d) * h - 1) >> ggap != aa[rp]:
                    raise AssertionError(("combined endpoint", n, word, r, rp))
                combined += 1

    checks = [
        {
            "name": "brute parity-vector enumeration is bijective at every N <= 12",
            "ok": words == sum(1 << n for n in range(1, 13)),
            "detail": {"words": words},
        },
        {
            "name": "unified digit law holds on every brute-force prefix",
            "ok": prefixes > 0,
            "detail": {"prefixes": prefixes},
        },
        {
            "name": "run and maximal-run cosets hold exhaustively",
            "ok": run_windows > 0 and run_windows == maximal_windows,
            "detail": {"run_windows": run_windows, "maximal_windows": maximal_windows},
        },
        {
            "name": "combined anchor-hop coset holds exhaustively",
            "ok": combined > 0,
            "detail": {"combined_blocks": combined},
        },
        {
            "name": "mutation controls fire",
            "ok": dropped_plus_one_fires > 0 and wrong_sigma_fires == prefixes,
            "detail": {
                "dropped_plus_one": dropped_plus_one_fires,
                "wrong_sigma": wrong_sigma_fires,
            },
        },
    ]
    for row in checks:
        print(("PASS " if row["ok"] else "FAIL ") + row["name"] + " -- " + str(row["detail"]))
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_suffix(".json")
    out.write_text(json.dumps({"checks": checks}, indent=2, sort_keys=True) + "\n")
    failures = sum(not row["ok"] for row in checks)
    print(f"WROTE {out}")
    print(f"CHECKS={len(checks)} FAILURES={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
