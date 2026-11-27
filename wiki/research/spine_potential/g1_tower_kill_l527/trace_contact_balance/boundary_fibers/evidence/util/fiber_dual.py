"""Exact phase-sensitive lower certificates for the two fixed top fibers.

LLL only finds dual witnesses.  No shortest-vector assertion is made.
The dual Cauchy bound applies to EVERY integral lift in the specified fiber.
"""
import json
import sys
from math import gcd, log2
from flint import fmpq, fmpz_mat
from attack_tests import HERE, load_basis, params, need
from top_fibers import babai_prepare, dot


def lognorm(squared):
    q = fmpq(squared)
    return .5 * (log2(int(q.numerator)) - log2(int(q.denominator))) if q else None


def main(k):
    T, r, c, b, h = params(k)
    P = fmpz_mat(load_basis(k))
    top = fmpz_mat([[P[i,h], P[i,2*h]] for i in range(P.nrows())])
    H, U = top.hnf(transform=True)
    UP = U * P
    B = fmpz_mat([[int(x) for x in UP.tolist()[i]] for i in range(H.nrows())
                  if all(H[i,j] == 0 for j in range(2))]).lll()
    rows = [[int(x) for x in row] for row in B.tolist()]
    n = B.nrows()
    G = B * B.transpose()
    determinant = int(G.det())
    adj = G.inv() * determinant
    need(all(x.denominator == 1 for row in adj.tolist() for x in row), "integral adjugate")
    adjinteger = fmpz_mat([[int(x) for x in row] for row in adj.tolist()])
    scaleddual = adjinteger * B
    reduceddual, transform = scaleddual.lll(transform=True)
    need(reduceddual * B.transpose() == determinant * transform, "complete exact dual pairing")
    need(reduceddual * reduceddual.transpose() == determinant * transform * adjinteger * transform.transpose(),
         "complete adjugate quadratic form including every denominator")
    dualrows = [[int(x) for x in row] for row in reduceddual.tolist()]
    norms = [dot(row,row) for row in dualrows]
    L, D = babai_prepare(rows)
    source = json.loads((HERE / f"top_fibers_{k}.json").read_text())
    reports = []
    for target in source["pairs"]:
        rcol = B * fmpz_mat([[int(x)] for x in target])
        acol = adjinteger * rcol
        need(reduceddual * fmpz_mat([[int(x)] for x in target]) == transform * acol,
             "complete adjugate phase character")
        order = determinant // gcd(determinant, *(int(acol[i,0]) for i in range(n)))
        t = [fmpq(dot(target,row)) for row in rows]
        for i in range(n):
            t[i] -= sum(L[i][j] * t[j] for j in range(i))
        e = [t[i]/D[i] for i in range(n)]
        need(all(abs(x) <= fmpq(1,2) for x in e), "output is in exact nearest-plane cell")
        rounding = sum(e[i]**2 * D[i] for i in range(n))
        real = fmpq(dot(target,target)) - rounding
        phases = []
        bounds = []
        for dual, squared in zip(dualrows,norms):
            remainder = dot(dual,target) % determinant
            distance_numerator = min(remainder, determinant - remainder)
            phases.append(distance_numerator)
            bounds.append(fmpq(distance_numerator**2, squared))
        best = max(range(n), key=lambda i: bounds[i])
        lower = bounds[best]
        need(real >= 0 and 0 < lower <= rounding, "certified affine-fiber interval")
        if k == 5:
            need(real + lower > 2**55 and dot(target,target) < 2**65,
                 "exact five-bit bracket for the complete fixed-fiber minimum")
        exactcover = sum(D)/4
        need(rounding <= exactcover, "uniform nearest-plane price")
        largest_gso = max(range(n), key=lambda i: D[i])
        out = {
            "lower_log_norm": lognorm(real + lower),
            "upper_log_norm": lognorm(dot(target,target)),
            "rounding_lower_log_norm": lognorm(lower),
            "rounding_upper_log_norm": lognorm(rounding),
            "squared_rounding_fraction_of_cover": str(rounding/exactcover),
            "rounding_fraction_of_cover": float(rounding/exactcover),
            "active_reduced_dual_rows": sum(bool(p) for p in phases),
            "dual_rank": n,
            "phase_character_order_log2": log2(order),
            "phase_character_order": str(order),
            "best_witness": best,
            "best_dual_log_norm": lognorm(fmpq(norms[best],determinant**2)),
            "best_phase_distance": float(fmpq(phases[best],determinant)),
            "largest_gso_error": float(abs(e[largest_gso])),
            "phase_distance_numerator": str(phases[best]),
            "phase_distance_denominator": str(determinant),
            "dual_scaled_squared_norm": str(norms[best]),
            "dual_integer_coordinates": [str(x) for x in transform.tolist()[best]],
            "rounding_lower_squared": str(lower),
            "rounding_upper_squared": str(rounding),
            "real_lift_squared": str(real),
        }
        reports.append(out)
    report = {"k": k, "T": T, "fibers": reports}
    (HERE / f"fiber_dual_{k}.json").write_text(json.dumps(report,indent=2)+"\n")
    detail = {"squared_rounding_fraction_of_cover", "phase_distance_numerator",
              "phase_distance_denominator", "dual_scaled_squared_norm", "dual_integer_coordinates",
              "phase_character_order",
              "rounding_lower_squared", "rounding_upper_squared", "real_lift_squared"}
    print(json.dumps({"k":k,"T":T,"fibers":[{x:y for x,y in p.items() if x not in detail}
                                               for p in reports]}),flush=True)


def toy_checks():
    # In rank one, the proposed phase quantity is exactly the point distance;
    # this includes arbitrarily small nontrivial phases, without an index cost.
    for den in (2, 7, 1024):
        for num in (1, den//2, den-1):
            phase = fmpq(min(num % den, (-num) % den), den)
            for m in range(1, 129):
                multiple = fmpq(min((m*num) % den, (-m*num) % den), den*m)
                need(multiple <= phase, "rank-one phase triangle bound")
    # The 2D model L=N Z x Z, w=(0,1/2) has nu=mu=1/2 for all N,
    # even though its unrestricted dual minimum is 1/N.
    for N in (1, 8, 256):
        for a in range(-8,9):
            for z in range(-8,9):
                if a or z:
                    squared = fmpq(a*a,N*N)+z*z
                    phase_squared = fmpq(z % 2,4)
                    need(phase_squared/squared <= fmpq(1,4), "inactive short modes do not set point price")


if __name__ == "__main__":
    toy_checks()
    for k in map(int,sys.argv[1:]):
        main(k)
