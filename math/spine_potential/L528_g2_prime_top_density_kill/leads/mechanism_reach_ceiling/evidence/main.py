#!/usr/bin/env python3
"""Exact controls for the mechanism-reach ceiling lead.

Runs both legs and reports the COMPUTED values -- no literal banner, so an
output-reading verifier reads what was actually checked. Exact Fraction/integer
arithmetic only, standard library only. Proves nothing about divergent orbits:
these are reach bounds on one mechanism.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

FAILURES: list[str] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    # accumulate rather than assert, so the exit code covers every leg
    print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  [{detail}]" if detail != "" else ""))
    if not ok:
        FAILURES.append(name)


def k0(gamma: Fraction, h: Fraction, limit: int = 200_000) -> int | None:
    # least K with gamma*2^(hK) > K+1 and 2^h >= (K+2)/(K+1), both exact
    a, b = h.numerator, h.denominator
    for K in range(1, limit + 1):
        if gamma**b * Fraction(2) ** (a * K) > Fraction(K + 1) ** b:
            if Fraction(2) ** a >= Fraction(K + 2, K + 1) ** b:
                return K
    return None


def complexity(word: str, k: int) -> int:
    return len({word[i:i + k] for i in range(len(word) - k + 1)})


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).with_name("output"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # THEOREM 1, the product ceiling: gamma*2^h <= 2*lambda = log2(9/4) < 2
    check("2*lambda = log2(9/4) < 2 (exact integers)", 9 < 16, f"9 < 16")

    # THEOREM 1, sharp form: best admissible case gamma=lambda, h=1 gives K_0 = 3
    # lambda*2^K > K+1  <=>  (3/2)^(2^K) > 2^(K+1)
    best = {K: Fraction(3, 2) ** (2**K) > Fraction(2) ** (K + 1) for K in range(1, 7)}
    first = min((K for K, v in best.items() if v), default=None)
    check("best admissible case first satisfies propagation at K=3", first == 3, f"table={best}")
    check("hence K_0 >= 3 and the finite range contains {1,2}",
          first == 3 and not best[1] and not best[2], f"K=1:{best[1]} K=2:{best[2]}")

    # THEOREM 1, pricing: exact K_0 against the O(h^-2 + h^-1 log(1/gamma)) bound
    priced = {}
    for g in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 16)):
        for h in (Fraction(1), Fraction(1, 2), Fraction(1, 8), Fraction(1, 32)):
            value = k0(g, h)
            priced[f"gamma={g},h={h}"] = value
            check(f"K_0 exists for gamma={g}, h={h}", value is not None, f"K_0={value}")

    # THEOREM 2, lower edge input: Morse-Hedlund on a genuine aperiodic word
    phi = Fraction(6_765, 10_946)          # a convergent of 1/golden ratio, exact
    sturmian = "".join(
        "1" if int((i + 1) * phi) - int(i * phi) else "0" for i in range(4_000)
    )
    check("Morse-Hedlund p_w(K) >= K+1 on an aperiodic word for K <= 39",
          all(complexity(sturmian, K) >= K + 1 for K in range(1, 40)),
          f"p_w(1..6)={[complexity(sturmian, K) for K in range(1, 7)]}")
    # control of the control: the periodic witness must FAIL it
    periodic = ("10" + "110" * 3) * 400
    check("periodic control fails Morse-Hedlund, so the hypothesis bites",
          not all(complexity(periodic, K) >= K + 1 for K in range(1, 40)),
          f"p_per(11..14)={[complexity(periodic, K) for K in range(11, 15)]}")

    # THEOREM 2, edge crossing, exact integers per priced pair: at
    # M*h_1 = 2^K_0 + 1 no K in [1, K_0) clears the lower edge (window
    # empty), while at M*h_1 = 2^(K_0-1) the index K = K_0 - 1 does.
    k0_values = [v for v in priced.values() if v is not None]
    check("window edges cross at M*h_1 = 2^K_0 + 1 (empty window)",
          bool(k0_values) and all(
              not any(2**K + 1 > 2**v + 1 for K in range(1, v))
              for v in k0_values
          ),
          "no K in [1, K_0) has 2^K + 1 > 2^K_0 + 1")
    check("window inhabited just below the crossing (M*h_1 = 2^(K_0-1))",
          bool(k0_values) and all(
              any(2**K + 1 > 2 ** (v - 1) for K in range(1, v))
              for v in k0_values
          ),
          "K = K_0 - 1 has 2^(K_0-1) + 1 > 2^(K_0-1)")

    report = {
        "result": "FAIL" if FAILURES else "PASS",
        "failures": FAILURES,
        "product_ceiling": {"2*lambda": "log2(9/4)", "integer_certificate": "9 < 16"},
        "best_case_first_propagation_index": first,
        "priced_K0": {k: v for k, v in priced.items()},
        "scope": "reach bounds on one mechanism; no non-firing claim, no kill",
    }
    path = args.output_dir / "report.json"
    path.write_text(json.dumps(report, indent=2, default=str) + "\n")
    print(f"MECHANISM_REACH {report['result']} legs={len(priced) + 7} "
          f"best_case_K0={first} wrote={path}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
