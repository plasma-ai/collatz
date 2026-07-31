#!/usr/bin/env python3
"""Exact checker for the 104.2 GAP-B/DICT parity-window bridge.

The two inputs are deliberately recomputed on separate recurrences:

* GAP B's anchor-mantissa carry ``(D_N,H_N,C_N,b_N)``;
* DICT's shortcut-prefix carry ``(D_N,L_N,c_N,n_N,n_N^+)``.

For a gap-one block word ``d_0,d_1,...`` and 1 <= N before the final
available block, the checker verifies

    b_N = G_N = (x_N^min + 1 + 3^D_N t_N) / 2^d_N,
    b_N mod 2 = 1 - s_N,

where t_N is the seed integer in the next odd-run window and s_N is the
single seed digit in the following gap window.  In particular

    b_N is even  <=>  bit_{L_N+d_N}(nu) = s_N = 1.

All arithmetic is exact Python integer arithmetic.  The output destination is
an argument so a verifier can rerun without overwriting the attack artifact.

Usage:
    python3 parity_window_transfer.py
    python3 parity_window_transfer.py --output /tmp/report.json
"""

from __future__ import annotations

import argparse
import json
import random
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


def v2(n: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    return (n & -n).bit_length() - 1


def least_positive_unit_residue(a: int, modulus: int) -> int:
    r = a % modulus
    if r == 0:
        return modulus
    return r


@dataclass(frozen=True)
class BandState:
    N: int
    D: int
    H: int
    C: int


@dataclass(frozen=True)
class DictState:
    N: int
    D: int
    L: int
    c: int


@dataclass(frozen=True)
class Record:
    tag: str
    N: int
    d0: int
    d_next: int
    D: int
    H: int
    L: int
    C: int
    c: int
    P: int
    b: int
    n_plain: int
    n_aug: int
    n_next: int
    x_plain: int
    t: int
    s: int
    G: int
    gap_position: int
    capital: int


def band_states(depths: list[int]) -> list[BandState]:
    """GAP-B recurrence, starting at the empty mantissa stage."""
    D = H = C = 0
    out = [BandState(0, D, H, C)]
    for N in range(len(depths) - 1):
        C = 3 ** depths[N] * C + (1 << H)  # g_N=1, the +1 deposit
        D += depths[N]
        H += 1 + depths[N + 1]
        out.append(BandState(N + 1, D, H, C))
    return out


def dict_states(depths: list[int]) -> list[DictState]:
    """DICT's full shortcut-prefix recurrence, one block 1^d 0 at a time."""
    D = L = c = 0
    out = [DictState(0, D, L, c)]
    for N in range(len(depths) - 1):
        d = depths[N]
        c = 3**d * c + (1 << L) * (3**d - 2**d)
        D += d
        L += d + 1
        out.append(DictState(N + 1, D, L, c))
    return out


def n_plain(st: DictState) -> int:
    M = 1 << st.L
    return least_positive_unit_residue(
        -st.c * pow(3**st.D, -1, M), M
    )


def n_aug(st: DictState, d_next: int) -> int:
    M = 1 << st.L
    Md = M << d_next
    return least_positive_unit_residue(
        -(st.c + M) * pow(3**st.D, -1, Md), Md
    )


def orbit_endpoint(seed: int, steps: int) -> tuple[list[int], int]:
    x = seed
    parity = []
    for _ in range(steps):
        parity.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return parity, x


def expected_parities(depths: list[int], blocks: int, augment: int = 0) -> list[int]:
    out: list[int] = []
    for d in depths[:blocks]:
        out.extend([1] * d)
        out.append(0)
    if augment:
        out.extend([1] * augment)
    return out


def records_for_word(depths: list[int], tag: str) -> list[Record]:
    if len(depths) < 3 or any(d < 1 for d in depths):
        raise ValueError("need at least three positive block depths")
    bs = band_states(depths)
    ds = dict_states(depths)
    d0 = depths[0]
    out: list[Record] = []

    # N+1 must be present in order to read the following one-bit gap window.
    for N in range(1, len(depths) - 1):
        B, U, U_next = bs[N], ds[N], ds[N + 1]
        d = depths[N]
        assert (B.N, U.N) == (N, N)
        assert B.D == U.D
        D, H, L, C, c = B.D, B.H, U.L, B.C, U.c
        P, Q, M = 3**D, 1 << H, 1 << L

        # The two clocks and the two carries are the alignment theorem.
        assert L + d == d0 + H
        assert c == P + (1 << d0) * C - M

        b = (C * pow(Q, -1, P)) % P
        assert 0 < b < P and C % 3 != 0

        n = n_plain(U)
        np = n_aug(U, d)
        nn = n_plain(U_next)
        assert (np - n) % M == 0
        t = (np - n) // M
        assert 0 <= t < (1 << d)
        gap_modulus = M << d
        assert (nn - np) % gap_modulus == 0
        s = (nn - np) // gap_modulus
        assert s in (0, 1)

        x_num = P * n + c
        assert x_num % M == 0
        x = x_num // M
        G_num = P * np + c + M
        assert G_num % gap_modulus == 0
        G = G_num // gap_modulus

        # DICT itself and the coordinate weld.
        assert np == n + t * M
        assert G == (x + 1 + P * t) // (1 << d)
        assert (x + 1 + P * t) % (1 << d) == 0
        rbar = (-C * pow(P, -1, Q)) % Q
        assert rbar != 0
        assert np == (1 << d0) * rbar - 1
        assert G == (P * rbar + C) // Q
        assert G % P == b

        # Direct all-low proof at the matching tape time.  The least prefix
        # endpoint is 3^d G-1 and is below the full ones conductor.
        par_aug, endpoint_aug = orbit_endpoint(np, L + d)
        assert par_aug == expected_parities(depths, N, augment=d)
        assert endpoint_aug == 3**d * G - 1
        assert 0 <= endpoint_aug < 3 ** (D + d)
        assert G <= P
        # Equality G=P would give P|C, impossible because gap one gives C a
        # nonzero last deposit modulo 3.  Hence the canonical reduction is
        # actually equality, with no lift bit.
        assert G < P
        assert G == b

        # N1's one-bit gap window, independently read from the next residue.
        gap_position = L + d
        assert ((nn >> gap_position) & 1) == s
        par_next, _ = orbit_endpoint(nn, gap_position + 1)
        assert par_next == expected_parities(depths, N + 1)
        # The exact-depth endpoint mantissa is G+P*s and must be odd.
        assert (G + P * s) & 1
        assert (b & 1) == 1 - s
        assert ((b & 1) == 0) == (s == 1)

        cap = max(v2(b + 1), v2(b - 1)) if b & 1 else 0
        out.append(Record(tag, N, d0, d, D, H, L, C, c, P, b,
                          n, np, nn, x, t, s, G, gap_position, cap))
    return out


def exhaustive_words(length: int) -> Iterable[list[int]]:
    for mask in range(1 << length):
        yield [1 + ((mask >> i) & 1) for i in range(length)]


def adaptive_all_odd_words(rng: random.Random, wanted: int = 80) -> list[list[int]]:
    """Grow genuine fixed-origin words while every computed b remains odd.

    This is a stress ensemble only.  It asserts no asymptotic survival.
    """
    words: list[list[int]] = []
    attempts = 0
    while len(words) < wanted and attempts < 5000:
        attempts += 1
        depths = [rng.choice((1, 2))]
        D = H = C = 0
        target_len = rng.randint(7, 24)
        while len(depths) < target_len:
            d = depths[-1]
            candidates = []
            for dn in (1, 2):
                Cn = 3**d * C + (1 << H)
                Dn = D + d
                Hn = H + 1 + dn
                bn = Cn * pow(1 << Hn, -1, 3**Dn) % 3**Dn
                if bn & 1:
                    candidates.append((dn, Dn, Hn, Cn))
            if not candidates:
                break
            dn, D, H, C = rng.choice(candidates)
            depths.append(dn)
        if len(depths) >= 4:
            words.append(depths)
    if len(words) < wanted:
        raise AssertionError(f"only grew {len(words)}/{wanted} all-odd words")
    return words


def mutation_witnesses(records: list[Record]) -> dict[str, dict[str, int]]:
    """Three independent corruptions, each required to fail on real data."""
    out: dict[str, dict[str, int]] = {}

    # M1: shift t by one.  This breaks the augmented congruence/divisibility.
    for r in records:
        t_bad = (r.t + 1) % (1 << r.d_next)
        if (r.x_plain + 1 + r.P * t_bad) % (1 << r.d_next):
            out["break_augmented_congruence"] = {
                "N": r.N, "D": r.D, "t": r.t, "t_bad": t_bad
            }
            break

    # M2: move the window read one bit left.  It must disagree somewhere with
    # the actual GAP-B parity event.
    for r in records:
        if r.gap_position == 0:
            continue
        wrong = (r.n_next >> (r.gap_position - 1)) & 1
        if ((r.b & 1) == 0) != (wrong == 1):
            out["shift_window_offset_left"] = {
                "N": r.N, "D": r.D, "true_position": r.gap_position,
                "wrong_position": r.gap_position - 1, "wrong_bit": wrong
            }
            break

    # M3: replace the plus augmented endpoint x+1 by the twin x-1 while
    # retaining the plus t.  The divisibility/identity must break somewhere.
    for r in records:
        if (r.x_plain - 1 + r.P * r.t) % (1 << r.d_next):
            out["flip_plus_to_minus"] = {
                "N": r.N, "D": r.D, "x_plain": r.x_plain, "t": r.t
            }
            break

    expected = {
        "break_augmented_congruence",
        "shift_window_offset_left",
        "flip_plus_to_minus",
    }
    if set(out) != expected:
        raise AssertionError(f"mutation teeth missing: {expected - set(out)}")
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("parity_window_transfer_output.json"),
    )
    args = parser.parse_args()

    rng = random.Random(104_2_528)
    ensembles: list[tuple[str, list[int]]] = []
    ensembles.extend((f"exhaustive8_{i}", w)
                     for i, w in enumerate(exhaustive_words(8)))
    for i in range(220):
        ensembles.append((f"random_{i}", [rng.choice((1, 2))
                                           for _ in range(rng.randint(8, 26))]))
    for i, w in enumerate(adaptive_all_odd_words(rng)):
        ensembles.append((f"adaptive_all_odd_{i}", w))
    ensembles.extend([
        ("constant_depth_1", [1] * 45),
        ("constant_depth_2", [2] * 45),
        ("capital2_terminal", [1, 1, 2, 1, 2, 2]),
        ("caged_then_depth1_break", [1, 1, 1, 1, 2, 2, 1, 2, 1]),
        ("P_macro", [1, 2, 2, 2, 1, 2, 2, 2, 2] * 5),
        ("Q_macro", [1, 2, 2, 2, 2, 1, 2, 2, 2] * 5),
    ])

    records: list[Record] = []
    word_counts: dict[str, int] = {}
    for tag, word in ensembles:
        rr = records_for_word(word, tag)
        records.extend(rr)
        family = tag.split("_")[0]
        word_counts[family] = word_counts.get(family, 0) + len(rr)

    capital2 = [r for r in records if r.b & 1 and r.capital == 2]
    all_odd_records = [r for r in records if r.tag.startswith("adaptive_all_odd")]
    if not capital2:
        raise AssertionError("structured/exhaustive census hit no capital-2 state")
    if not all_odd_records:
        raise AssertionError("no adaptive all-odd records checked")

    mutations = mutation_witnesses(records)
    report = {
        "result": "PASS",
        "arithmetic": "Python arbitrary-precision integers only",
        "identity": {
            "coordinate": "b_N = G_N = (x_min+1+3^D*t_N)/2^d",
            "parity": "b_N even iff s_N=bit_{L_N+d_N}(nu)=1",
            "window": "s_N is the one-bit gap window immediately after the odd-run t_N window",
        },
        "counts": {
            "words": len(ensembles),
            "records": len(records),
            "adaptive_all_odd_records": len(all_odd_records),
            "capital2_odd_records": len(capital2),
        },
        "record_counts_by_tag_prefix": word_counts,
        "capital2_witnesses": [asdict(r) for r in capital2[:8]],
        "mutations": mutations,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        "PARITY WINDOW TRANSFER PASS: "
        f"{len(records)} exact prefix states on {len(ensembles)} words; "
        f"{len(all_odd_records)} adaptive-all-odd states; "
        f"{len(capital2)} capital-2 odd states; 3/3 mutations fired"
    )
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
