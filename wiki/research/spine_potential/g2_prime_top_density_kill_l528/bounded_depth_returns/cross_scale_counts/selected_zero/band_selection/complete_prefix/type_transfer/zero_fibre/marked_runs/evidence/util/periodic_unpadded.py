"The requested m-bit periodic lifting test, separate from guarded m+4 bits."

import os


def need(ok, message):
    if not ok:
        raise AssertionError(message)


from itertools import product
import json
from math import log2
from pathlib import Path
from guarded_runs import affine, trace

HERE = Path(os.environ["P5_MARKED_RUN_OUTPUT"])


def main():
    best = {"internal_cost": None, "exit_cost": None}
    violations = []
    tests = 0
    endpoint_failures = 0
    for length in range(1, 9):
        for p in product((2, 3), repeat=length):
            j, k, e = affine(p)
            den = 3**k - 2**j
            for r in range(1, 33):
                m = r * j
                modulus = 2**m
                least = -e * pow(den, -1, modulus) % modulus
                if least < 4:
                    least += modulus
                lower = 2 ** ((m + 1) // 2)
                forced = least + max(0, (lower - least + modulus - 1) // modulus) * modulus
                for kind, y in (("least", least), ("forced", forced)):
                    row = trace(y, cap=m + 10000)
                    need(
                        row["word"][: length * r] == list(p) * r,
                        "row['word'][:length * r] == list(p) * r",
                    )
                    need(row["exit_cost"] >= m, "row['exit_cost'] >= m")
                    need((den * y + e) % modulus == 0, "(den * y + e) % modulus == 0")
                    endpoint_failures += row["internal_cost"] < m
                    for metric in best:
                        score = row[metric] / log2(y)
                        if best[metric] is None or score > best[metric]["ratio"]:
                            best[metric] = dict(
                                period=p,
                                repetitions=r,
                                kind=kind,
                                y=y,
                                prefix_cost=m,
                                value=row[metric],
                                ratio=score,
                                trace=row,
                            )
                    if 2 ** row["exit_cost"] >= y * y:
                        violations.append(dict(period=p, repetitions=r, kind=kind, y=y, trace=row))
                    tests += 1
    result = dict(
        periods=510,
        repetitions=[1, 32],
        candidate_tests=tests,
        precision="m, no terminal padding",
        best=best,
        endpoint_failures=endpoint_failures,
        exit_ratio_at_least_two=violations,
    )
    (HERE / "periodic_unpadded.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    need(not violations, "not violations")


if __name__ == "__main__":
    main()
