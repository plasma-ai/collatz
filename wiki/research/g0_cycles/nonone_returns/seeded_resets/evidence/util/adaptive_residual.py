"""First adaptive test on the first unresolved normalized parameter branch."""

from outputs import output_path
import sys, json
from cylinders import cover
from normalized_interface import parameter_case


def main():
    first = parameter_case(1, 3, retain=True)
    if first["complete"] or first["unresolved_v"] != [25]:
        raise RuntimeError("declared normalized unresolved branch")
    rows = []
    for t in (1, 17, 33, 49):
        for n in (3, 35, 67):
            m = n << t
            j = (t + 5) // 2
            p = 0 if j % 2 == 0 else 3
            cv = cover(24 * m + 3, 2, p, max_depth=j + 30, cap=100000, retain=True)
            if not cv["complete"]:
                raise RuntimeError(("next first test incomplete", t, n))
            leaves = [l for l in cv["certificate"] if l["word"].find("1") == j]
            Q = max(sum(l["stop"]["tail"]) - 1 - 2 * j for l in leaves)
            if not 11 * (24 * m + 3) - 5 * Q > 80:
                raise RuntimeError("next first test unpaid")
            rows.append(
                {
                    "t": t,
                    "n": n,
                    "j": j,
                    "normalized_bits": max(l["A"] - 2 * j for l in leaves),
                    "maximum_Q": Q,
                    "leaves": len(leaves),
                }
            )
    output_path("adaptive_residual.json").write_text(
        json.dumps({"first_unresolved": first, "tests": rows}, indent=2) + "\n"
    )
    print("first unresolved class t=1 mod16, n=3 mod32, v=25 mod32")
    print(
        "first tests",
        len(rows),
        "maximum normalized bits",
        max(r["normalized_bits"] for r in rows),
        "maximum Q",
        max(r["maximum_Q"] for r in rows),
    )


if __name__ == "__main__":
    main()
