# 4.8 CONVERGE new work (Claude Opus 5 seat): the mirror transport of Z-FLOOR.
#
# CLAIM UNDER TEST (mine, new at this seat).  The 4.7 Z-FLOOR brick transports
# to the 3n-1 twin in FORM and FAILS there for an exact group-theoretic sign
# reason:
#
#   plus  map T_+(x) = (3x+1)/2 on odd x, depth d_a = v2(x_a + 1):
#       Z^+[a, a+d_a) = d_a - popcount( u_a mod 2^{d_a} ),   u_a = 3^{-O_a},
#       so Z^+ = 0  <=>  3^{O_a} = -1 mod 2^{d_a}   -- IMPOSSIBLE for d_a >= 3
#                                                      (-1 not in <3>).
#
#   twin  map T_-(x) = (3x-1)/2 on odd x, depth d_a = v2(x_a - 1):
#       Z^-[a, a+d_a) = d_a - popcount( (-u_a) mod 2^{d_a} ),
#       so Z^- = 0  <=>  3^{O_a} = +1 mod 2^{d_a}   -- PERFECTLY POSSIBLE
#                                                      (the group identity).
#
# So the two costs ask the SAME 2-adic question with opposite targets: does -1
# lie in <3>, or does 1?  The plus floor is free because -1 never does; the
# mirror floor collapses because 1 always does.  The +1 carry is load-bearing
# at exactly this point.  Everything below is exact integer arithmetic; the
# mirror side is derived here from the mirror map, importing nothing.

import argparse
import json


def v2(x):
    return (x & -x).bit_length() - 1


def Tp(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def Tm(x):
    return (3 * x - 1) // 2 if x & 1 else x // 2


def carry(word, upto):
    """c_N = sum over one-positions j < upto of 3^{O_N - O_j - 1} 2^j."""
    O = sum(word[:upto])
    c, Oj = 0, 0
    for j in range(upto):
        if word[j]:
            c += 3 ** (O - Oj - 1) * 2 ** j
            Oj += 1
    return O, c


def run(sign, max_seed, steps):
    """One side's late-cell census: identity, floor, and the vanishing set."""
    step = Tp if sign > 0 else Tm
    cells = ident_fail = deep = deep_zero = run_fail = 0
    zero_witnesses, unit_at_zero = [], []
    for n in range(1, max_seed + 1, 2):                 # odd seeds only
        if sign < 0 and n == 1:
            continue                                    # T_- fixes 1
        xs, x = [], n
        for _ in range(steps + 64):
            xs.append(x)
            x = step(x)
        word = [v & 1 for v in xs]
        blen = n.bit_length()
        for a in range(steps):
            xa = xs[a]
            d = v2(xa + 1) if sign > 0 else v2(xa - 1)
            if d <= 0 or a < blen or a + d >= len(xs):
                continue
            # the descending run must be all-odd for s < d (both signs)
            if not all(word[a + s] == 1 for s in range(d)):
                run_fail += 1
            O, _ = carry(word, a)
            mod = 1 << (a + d)
            # both signs: 2^a x_a = 3^O n + sign*c_a and q_a = sign*(-c_a)/3^O
            # give the SAME predictor q_a = n + 2^a z_a with z_a = -u_a x_a;
            # the sign enters only through x_a's own form (2^d m -/+ 1).
            inv = pow(pow(3, O, mod), -1, mod)
            q = (n + 2 ** a * ((-inv * xa) % mod)) % mod
            Z = sum(((q >> (a + s)) & 1) ^ word[a + s] for s in range(d))
            u = pow(pow(3, O, 1 << d), -1, 1 << d)
            target = u if sign > 0 else (-u) % (1 << d)
            rhs = d - bin(target).count("1")
            cells += 1
            if Z != rhs:
                ident_fail += 1
            if d >= 3:
                deep += 1
                if Z == 0:
                    deep_zero += 1
                    if len(zero_witnesses) < 6:
                        zero_witnesses.append(
                            {"n": n, "a": a, "d": d, "O": O,
                             "3^O mod 2^d": pow(3, O, 1 << d)}
                        )
                        unit_at_zero.append(pow(3, O, 1 << d))
    return {
        "late_cells": cells,
        "identity_failures": ident_fail,
        "deep_cells_d_ge_3": deep,
        "deep_cells_with_Z_zero": deep_zero,
        "run_structure_failures": run_fail,
        "zero_witnesses": zero_witnesses,
        "residues_3O_at_zero_cells": unit_at_zero,
    }


def group_targets(dmax):
    """The two 2-adic questions, side by side, for 3 <= d <= dmax."""
    rows = []
    for d in range(3, dmax + 1):
        mod = 1 << d
        # <3> mod 2^d has index 2; membership decided by reduction mod 8
        rows.append({
            "d": d,
            "minus_one_mod_2d": mod - 1,
            "minus_one_in_span_of_3": (mod - 1) % 8 in (1, 3),
            "plus_one_in_span_of_3": True,               # the identity
        })
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-seed", type=int, default=4001)
    ap.add_argument("--steps", type=int, default=48)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    print("4.8")
    plus = run(+1, args.max_seed, args.steps)
    minus = run(-1, args.max_seed, args.steps)

    print(f"PLUS  late cells={plus['late_cells']} identity_failures="
          f"{plus['identity_failures']} run_failures={plus['run_structure_failures']} "
          f"deep(d>=3)={plus['deep_cells_d_ge_3']} deep_with_Z_zero="
          f"{plus['deep_cells_with_Z_zero']}   (floor holds iff this is 0)")
    print(f"TWIN  late cells={minus['late_cells']} identity_failures="
          f"{minus['identity_failures']} run_failures={minus['run_structure_failures']} "
          f"deep(d>=3)={minus['deep_cells_d_ge_3']} deep_with_Z_zero="
          f"{minus['deep_cells_with_Z_zero']}   (floor FAILS iff this is > 0)")
    print(f"TWIN  first zero-cost deep witnesses: {minus['zero_witnesses']}")
    print(f"TWIN  3^O mod 2^d at those cells: "
          f"{minus['residues_3O_at_zero_cells']}  (must all be 1)")

    g = group_targets(12)
    bad = [r for r in g if r["minus_one_in_span_of_3"]]
    print(f"GROUP -1 in <3> mod 2^d for any 3<=d<=12: "
          f"{'YES at ' + str(bad) if bad else 'NO (never)'};  "
          f"+1 in <3>: always (identity)")

    verdict = (
        plus["identity_failures"] == 0
        and minus["identity_failures"] == 0
        and plus["run_structure_failures"] == 0
        and minus["run_structure_failures"] == 0
        and plus["deep_cells_with_Z_zero"] == 0
        and minus["deep_cells_with_Z_zero"] > 0
        and all(r == 1 for r in minus["residues_3O_at_zero_cells"])
    )
    print("TWIN_SEPARATION_OF_Z_FLOOR_CONFIRMED" if verdict
          else "TWIN_SEPARATION_NOT_CONFIRMED")

    with open(args.output, "w") as fh:
        json.dump({"iter": "4.8", "plus": plus, "twin": minus,
                   "group": g, "confirmed": verdict}, fh, indent=2,
                  sort_keys=True)
        fh.write("\n")
    print(args.output)


if __name__ == "__main__":
    main()
