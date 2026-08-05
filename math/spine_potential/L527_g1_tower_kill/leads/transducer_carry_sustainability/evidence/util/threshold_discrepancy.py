#!/usr/bin/env python3
"""Exit-determining leg for the threshold-discrepancy theorem (N15) and the
theta-interior lemma: the realized offset test `delta = 1 iff y >= n_(k-1)`
and the ideal rotation test `delta = 1 iff y >= M r^(k-1)` disagree at
exactly one even source per length class, `x = 2 n_(k-1)`, always in the
direction realized-1/ideal-2; and `0 < theta_k < 1` for every `k`, via the
exact 2-adic predictions (first odd boundary index at `k + v_2(n_k)`, first
even at `k + v_2(n_k + 1)`).

The ideal test is decided by a Fraction `M`-sandwich (`n_K/r^K <= M <=
n_K/r^K + r^(-K)` at `K = 300`), independently of the lemma, so the two
predicates do not feed each other. All arithmetic is Fraction/int; no float
enters any exit-determining test. The default run re-checks both predicates
and then launches each mutation in an isolated subprocess: the mutated run
must exit nonzero AND print its expected predicate as FAIL by name.
"""
from fractions import Fraction
import json
import subprocess
import sys

R = Fraction(3, 2)
NS = [0, 1]
while len(NS) <= 720:
    NS.append((3 * NS[-1] + 1) // 2)

K = 300
MLO = Fraction(NS[K], 1) / R ** K
MHI = MLO + R ** (-K)

MUTATION_EXPECTED = {
    "widen_jitter_band": "U5_THRESHOLD_DISCREPANCY",
    "shift_first_odd": "THETA_INTERIOR",
}

FAILS = []


def check(name: str, ok: bool, **content) -> None:
    print(f"{name}=" + ("PASS" if ok else "FAIL"))
    print(json.dumps(content, indent=1, default=str))
    if not ok:
        FAILS.append(name)


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def check_u5(mutation: str | None) -> None:
    # ideal-threshold shift: 0 for the real object; the mutation widens the
    # jitter band by one integer, rebuilding the disagreement scan under it
    shift = 1 if mutation == "widen_jitter_band" else 0
    per_class = {}
    undecided = []
    direction_ok = True
    for k in range(2, 29):
        lo_th = MLO * R ** (k - 1) + shift
        hi_th = MHI * R ** (k - 1) + shift
        dis = []
        start = NS[k] if NS[k] % 2 == 0 else NS[k] + 1
        for x in range(start, NS[k + 1], 2):
            y = x // 2
            realized = y >= NS[k - 1]
            if Fraction(y, 1) >= hi_th:
                ideal = True
            elif Fraction(y, 1) < lo_th:
                ideal = False
            else:
                undecided.append(x)
                continue
            if realized != ideal:
                dis.append(x)
                if not (realized and not ideal):
                    direction_ok = False
        per_class[k] = dis
    one_per_class = all(len(v) == 1 for v in per_class.values())
    on_boundary = all(v == [2 * NS[k - 1]] for k, v in per_class.items())
    ok = one_per_class and on_boundary and direction_ok and not undecided
    check("U5_THRESHOLD_DISCREPANCY", ok,
          classes_scanned_whole="2..28",
          one_per_class=one_per_class,
          every_set_exactly_2nk1=on_boundary,
          direction_realized1_ideal2=direction_ok,
          undecided_by_M_enclosure=undecided,
          sample={k: per_class[k] for k in (2, 3, 4, 28)})


def check_theta(mutation: str | None) -> None:
    # predicted first odd boundary index; the mutation shifts the prediction
    bump = 1 if mutation == "shift_first_odd" else 0
    pred_ok = True
    witness = None
    for k in range(1, 401):
        fo = k
        while NS[fo] % 2 == 0:
            fo += 1
        fe = k
        while NS[fe] % 2 == 1:
            fe += 1
        if fo != k + v2(NS[k]) + bump or fe != k + v2(NS[k] + 1):
            pred_ok = False
            witness = {"k": k, "first_odd": fo, "predicted": k + v2(NS[k]) + bump}
            break
    enc_ok = True
    for k in range(1, 61):
        tlo = MLO * R ** k - NS[k]
        thi = MHI * R ** k - NS[k]
        if not (0 < tlo and thi < 1):
            enc_ok = False
    check("THETA_INTERIOR", pred_ok and enc_ok,
          predictions_exact_range="k<=400", first_failure=witness,
          enclosure_0_lt_theta_lt_1="k<=60 at K=300",
          enclosure_ok=enc_ok)


def run_mutations() -> None:
    for name, expected in MUTATION_EXPECTED.items():
        proc = subprocess.run(
            [sys.executable, __file__, "--mutate", name],
            capture_output=True, text=True)
        saw_fail = f"{expected}=FAIL" in proc.stdout
        ok = proc.returncode != 0 and saw_fail
        print(f"MUTATION_{name}=" + ("PASS" if ok else "FAIL")
              + f" exit={proc.returncode} expected={expected}")
        if not ok:
            FAILS.append(f"MUTATION_{name}")


def main() -> int:
    mutation = None
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        mutation = sys.argv[2]
        if mutation not in MUTATION_EXPECTED:
            print(f"unknown mutation: {mutation}")
            return 2
    check_u5(mutation)
    check_theta(mutation)
    if mutation is None:
        run_mutations()
    print("STATUS=" + ("PASS" if not FAILS else "FAIL"))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
