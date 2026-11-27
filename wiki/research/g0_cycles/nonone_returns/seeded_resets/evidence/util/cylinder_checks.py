"""Literal ordinary replays of the compressed cylinder certificates."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from cylinders import GO, H, cover
from outputs import output_path


def req(test, message):
    if not test:
        raise RuntimeError(message)


def v2(n):
    req(n > 0, "positive native numerator")
    return (n & -n).bit_length() - 1


def replay(C, e, p, q0=3):
    cert = cover(e, C, p, retain=True, max_depth=40, q0=q0)
    if (q0, C, e, p) == (1, 4, 6, 1):
        req(not cert["complete"], "known R0 loop must remain unclosed")
        return 0
    req(cert["complete"], "complete certificate")
    count = 0
    for leaf in cert["certificate"]:
        for h in (1, 2, 7):
            X = leaf["r"] + h * 2 ** (leaf["A"] + 1)
            numerator = 2**e * (17 * X - C) - H[q0]
            req(numerator > 0 and numerator % 17 == 0, "positive ordinary paired input")
            Y = numerator // 17
            xx = X
            for ch in leaf["word"]:
                a = int(ch)
                req(v2(3 * xx + 1) == a, "literal left cylinder")
                xx = (3 * xx + 1) // 2**a
            q = q0
            t = 0
            while True:
                b = v2(3 * Y + 1)
                if (q, b) not in GO:
                    break
                Y = (3 * Y + 1) // 2**b
                q = GO[q, b]
                t += 1
                req(
                    t <= cert["accepted_pair_rows_bound"], "literal replay length guard"
                )
            req(
                t == leaf["stop"]["rows"] and q == leaf["stop"]["phase"],
                "literal forbidden row",
            )
            count += 1
    return count


def main():
    total = 0
    cases = 0
    for q, C, base, ps in [
        (3, 1, 4, (1, 2)),
        (3, 4, 10, (1, 2)),
        (3, 19, 11, (2,)),
        (3, 2, 11, (0, 3)),
        (1, 1, 8, (1, 2)),
        (1, 4, 6, (1, 2)),
        (1, 2, 7, (0, 3)),
        (2, 7, 12, (1, 2)),
        (0, 7, 7, (1, 2)),
    ]:
        for r in range(12):
            for p in ps:
                total += replay(C, base + 8 * r, p, q0=q)
                cases += 1
    result = {"parameter_phase_cases": cases, "ordinary_certificate_lifts": total}
    output_path("cylinder_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
