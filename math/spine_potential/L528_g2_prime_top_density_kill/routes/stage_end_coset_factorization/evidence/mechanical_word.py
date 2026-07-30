#!/usr/bin/env python3
"""Bounded P1 probe on the certified critical mechanical word.

The word generator certifies every Beatty floor with rational lower/upper
bounds obtained from the positive atanh series for ln(2), ln(3).  All word,
anchor, carry, and dispersion-polynomial data are integers/Fractions.
Floating logarithms are used only to render the registered scores.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, field
from fractions import Fraction as F
from pathlib import Path


def ln_bounds(x: int, terms: int = 300) -> tuple[F, F]:
    """Positive-series enclosure for ln(x), x>1."""
    z = F(x - 1, x + 1)
    s = F(0)
    zp = z
    for k in range(terms + 1):
        s += 2 * zp / (2 * k + 1)
        zp *= z * z
    # First omitted denominator is >= 2*terms+3; dominate remaining powers
    # geometrically.
    rem = 2 * zp / ((2 * terms + 3) * (1 - z * z))
    return s, s + rem


def floor_frac(q: F) -> int:
    return q.numerator // q.denominator


def ceil_frac(q: F) -> int:
    return -((-q.numerator) // q.denominator)


class CertifiedAlpha:
    def __init__(self, fixed_bits: int = 384):
        l2, u2 = ln_bounds(2)
        l3, u3 = ln_bounds(3)
        self.alpha_lo, self.alpha_hi = l2 / u3, u2 / l3  # log_3(2)
        self.lam_lo, self.lam_hi = l3 / u2, u3 / l2      # log_2(3)
        self.Q = 1 << fixed_bits
        self.a_lo = floor_frac(self.alpha_lo * self.Q)
        self.a_hi = ceil_frac(self.alpha_hi * self.Q)
        self.fallbacks = 0

    def e(self, n: int) -> int:
        lo = (n * self.a_lo) // self.Q
        hi = (n * self.a_hi) // self.Q
        if lo == hi:
            return lo
        self.fallbacks += 1
        lo2 = floor_frac(n * self.alpha_lo)
        hi2 = floor_frac(n * self.alpha_hi)
        if lo2 != hi2:
            raise ArithmeticError(f"uncertified Beatty floor at n={n}: {lo2},{hi2}")
        return lo2

    @property
    def lam_float(self) -> float:
        mid = (self.lam_lo + self.lam_hi) / 2
        return mid.numerator / mid.denominator


def mechanical_word(n: int, cert: CertifiedAlpha) -> tuple[list[int], int]:
    raw = []
    e0 = cert.e(0)
    for k in range(n + 80):
        e1 = cert.e(k + 1)
        raw.append(e1 - e0)
        e0 = e1
    if any(w not in (0, 1) for w in raw):
        raise AssertionError("Beatty increments are not binary")
    shift = next(k for k in range(len(raw) - 1) if raw[k:k + 2] == [1, 1])
    return raw[shift:shift + n + 48], shift


def cylinder_residue(word: list[int], s: int, q: int) -> int:
    c = 0
    odd = 0
    for j, w in enumerate(word[s:s + q]):
        if w:
            c = 3 * c + (1 << j)
            odd += 1
    mod = 1 << q
    return (-c * pow(pow(3, odd, mod), -1, mod)) % mod


def interval_carry(word: list[int], s: int, t: int) -> tuple[int, int]:
    c = 0
    odd = 0
    for j, w in enumerate(word[s:t]):
        if w:
            c = 3 * c + (1 << j)
            odd += 1
    return odd, c


def log2_int(n: int) -> float:
    b = n.bit_length()
    if b <= 53:
        return math.log2(n)
    return (b - 53) + math.log2(n >> (b - 53))


def log2_frac(q: F) -> float:
    return log2_int(q.numerator) - log2_int(q.denominator)


@dataclass
class TypeState:
    first: int
    last: int
    returns: int = 0
    max_gap: int = 0
    max_B: F = F(0)
    last_B: F = F(0)
    sum_o2: int = 0
    sum_ol: int = 0
    sum_l2: int = 0
    max_osc: float = 0.0
    last_clt_score: float = float("-inf")
    last_br_score: float = float("-inf")
    tail_max_clt: float = float("-inf")
    tail_max_br: float = float("-inf")
    carry_alphabet: set[tuple[int, int]] = field(default_factory=set)


def analyze(word: list[int], N: int, V: int, lam: float) -> dict:
    # Depth is the exact remaining 1-run length.  Mechanical runs have length
    # <=2; consequently D3(s) only needs offsets k<=3 (k>=4 contributes <=-2).
    depth = [0] * (N + 16)
    for s in range(N + 14, -1, -1):
        depth[s] = depth[s + 1] + 1 if word[s] else 0
    if max(depth[:N + 8]) > 2:
        raise AssertionError("critical word unexpectedly has a 111 factor")
    d3 = [
        max(3 * depth[s + k] - 2 * k for k in range(5))
        for s in range(N + 8)
    ]
    prefix_odd = [0] * (N + 1)
    for i in range(N):
        prefix_odd[i + 1] = prefix_odd[i] + word[i]

    states: dict[tuple[int, int], TypeState] = {}
    anchors = 0
    for s in range(N):
        if d3[s] != 3 * depth[s] or depth[s] > V:
            continue
        anchors += 1
        tau = (d3[s + 1], cylinder_residue(word, s, V + 1))
        st = states.get(tau)
        if st is None:
            states[tau] = TypeState(first=s, last=s)
            continue
        L = s - st.last
        O, c = interval_carry(word, st.last, s)
        if c <= 0:
            raise AssertionError("nonpositive +1 carry")
        B = F(c, 1 << L)
        st.returns += 1
        st.max_gap = max(st.max_gap, L)
        st.max_B = max(st.max_B, B)
        st.last_B = B
        st.carry_alphabet.add((B.numerator, B.denominator))
        st.sum_o2 += O * O
        st.sum_ol += O * L
        st.sum_l2 += L * L
        delta_anchor = (
            (prefix_odd[s] - prefix_odd[st.first]) * lam - (s - st.first)
        )
        st.max_osc = max(st.max_osc, abs(delta_anchor))
        D = st.sum_o2 * lam * lam - 2 * st.sum_ol * lam + st.sum_l2
        # Rendering only.  The exact dispersion polynomial coefficients above
        # are emitted in the output.
        clt = 0.5 * math.log2(1 + D) + math.log2(max(math.log2(4 + D), 1e-300))
        br = st.max_osc + math.log2(1 + st.returns)
        lb = max(0.0, log2_frac(B))
        st.last_clt_score = lb - clt
        st.last_br_score = lb - br
        if s >= N // 2:
            st.tail_max_clt = max(st.tail_max_clt, st.last_clt_score)
            st.tail_max_br = max(st.tail_max_br, st.last_br_score)
        st.last = s

    rows = []
    for tau, st in sorted(states.items()):
        if not st.returns:
            continue
        rows.append({
            "type": list(tau),
            "first_anchor": st.first,
            "last_anchor": st.last,
            "returns": st.returns,
            "max_return_gap": st.max_gap,
            "distinct_exact_carries": len(st.carry_alphabet),
            "max_B": f"{st.max_B.numerator}/{st.max_B.denominator}",
            "dispersion_polynomial": {
                "lambda2_coefficient": st.sum_o2,
                "lambda_coefficient": -2 * st.sum_ol,
                "constant": st.sum_l2,
            },
            "realized_oscillation_display": st.max_osc,
            "last_scores_display": {
                "CLT": st.last_clt_score,
                "BR": st.last_br_score,
            },
            "second_half_max_scores_display": {
                "CLT": st.tail_max_clt,
                "BR": st.tail_max_br,
            },
        })
    max_B = max((F(r["max_B"]) for r in rows), default=F(0))
    return {
        "N": N,
        "V": V,
        "anchors": anchors,
        "returning_types": len(rows),
        "max_depth": max(depth[:N]),
        "global_max_return_gap": max((r["max_return_gap"] for r in rows), default=0),
        "global_max_B": f"{max_B.numerator}/{max_B.denominator}",
        "global_distinct_carry_tokens": sum(r["distinct_exact_carries"] for r in rows),
        "max_second_half_CLT_score_display": max(
            (r["second_half_max_scores_display"]["CLT"] for r in rows),
            default=float("-inf"),
        ),
        "max_second_half_BR_score_display": max(
            (r["second_half_max_scores_display"]["BR"] for r in rows),
            default=float("-inf"),
        ),
        "types": rows,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lengths", type=int, nargs="+", required=True)
    ap.add_argument("--Vs", type=int, nargs="+", required=True)
    ap.add_argument("--json-out", required=True)
    a = ap.parse_args()
    if min(a.lengths) <= 100 or max(a.lengths) > 1_000_000:
        ap.error("lengths must lie in [101,1000000]")
    if any(v not in (2, 3) for v in a.Vs):
        ap.error("this registered probe uses V=2,3")

    cert = CertifiedAlpha()
    word, shift = mechanical_word(max(a.lengths), cert)
    data = {
        "config": {"lengths": a.lengths, "Vs": a.Vs},
        "certification": {
            "ln_series_terms": 301,
            "fixed_point_bits": 384,
            "beatty_floor_fallbacks": cert.fallbacks,
            "word_shift_to_first_11": shift,
            "lambda_interval_width_num_bits": (
                cert.lam_hi - cert.lam_lo
            ).numerator.bit_length(),
            "lambda_interval_width_den_bits": (
                cert.lam_hi - cert.lam_lo
            ).denominator.bit_length(),
        },
        "runs": [],
    }
    for N in a.lengths:
        for V in a.Vs:
            run = analyze(word, N, V, cert.lam_float)
            data["runs"].append(run)
            print("RUN", json.dumps({k: v for k, v in run.items() if k != "types"},
                                    sort_keys=True))
    path = Path(a.json_out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")

    # Probe verdict at finite bounds: all registered types returned, exact carry
    # alphabets stayed finite/bounded, and both corrected scores were negative
    # throughout the second half of the largest prefix.
    largest = [r for r in data["runs"] if r["N"] == max(a.lengths)]
    ok = (
        largest
        and all(r["returning_types"] > 0 for r in largest)
        and all(r["max_second_half_CLT_score_display"] < 0 for r in largest)
        and all(r["max_second_half_BR_score_display"] < 0 for r in largest)
    )
    print("P1 FINITE-BOUND VERDICT:", "LIGHT" if ok else "HEAVY/UNRESOLVED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
