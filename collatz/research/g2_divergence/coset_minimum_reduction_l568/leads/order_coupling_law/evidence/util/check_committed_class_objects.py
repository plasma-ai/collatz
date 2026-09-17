#!/usr/bin/env python3
"""Law-check the individual local-prime objects exposed in committed output.

This parses, but does not regenerate, the factor-aware route's calibration
transcript held under ../assets/.  Its `p=p^e` rows display orders modulo p (not p^e);
this driver independently certifies exactly those displayed orders and
the two coupling divisibilities.  The transcript exposes 20 local blocks; it
does not expose the requested 115-class census rows.
"""

import argparse
import json
import re
from math import gcd, isqrt


HEADER = re.compile(r"^=== .*Delta=(\d+) S=(\d+)")
BLOCK = re.compile(r"^  p=(\d+)\^(\d+):.*ord2=(\d+) ord3=(\d+)")


def prime_divisors(n: int) -> list[int]:
    out = []
    if n % 2 == 0:
        out.append(2)
        while n % 2 == 0:
            n //= 2
    d = 3
    while d <= isqrt(n):
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 2
    if n > 1:
        out.append(n)
    return out


def exact_order_certificate(base: int, m: int, order: int) -> bool:
    return pow(base, order, m) == 1 and all(
        pow(base, order // q, m) != 1 for q in prime_divisors(order)
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    Delta = S = None
    rows = []
    with open(args.input, encoding="utf-8") as fh:
        for raw in fh:
            if match := HEADER.match(raw):
                Delta, S = map(int, match.groups())
                continue
            if match := BLOCK.match(raw):
                assert Delta is not None and S is not None
                p, e, P, R = map(int, match.groups())
                prime_power = p**e
                # The factor multiplicity is checked against the conductor,
                # while the transcript's ord2/ord3 columns are modulo p.
                assert (pow(3, Delta, prime_power) - pow(2, S, prime_power)) % prime_power == 0
                assert exact_order_certificate(2, p, P)
                assert exact_order_certificate(3, p, R)
                g = gcd(P, R)
                pp, rr = P // g, R // g
                assert S % pp == 0 and Delta % rr == 0
                rows.append({
                    "Delta": Delta, "S": S, "p": p, "e": e,
                    "prime_power_dividing_conductor": prime_power,
                    "order_modulus": p, "ord2": P, "ord3": R, "g": g,
                    "p_reduced": pp, "r_reduced": rr,
                    "p_reduced_divides_S": True,
                    "r_reduced_divides_Delta": True,
                    "orders_minimality_certified": True,
                })
    assert len(rows) == 20, len(rows)
    payload = {
        "probe": "PR-1a exposed committed calibration objects",
        "objects_checked": len(rows),
        "all_pass": True,
        "scope": "20 local prime rows printed in calibration_out.txt; multiplicities checked against the conductor, displayed orders certified modulo p; not the absent 115-class runtime JSON",
        "rows": rows,
    }
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("PASS PR-1a exposed subset: 20/20 printed local-prime rows have certified displayed orders and obey both divisibilities")


if __name__ == "__main__":
    main()
