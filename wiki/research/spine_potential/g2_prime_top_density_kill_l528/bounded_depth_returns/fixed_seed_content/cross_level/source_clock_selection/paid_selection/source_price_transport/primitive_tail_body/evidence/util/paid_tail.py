"""Complete normalization of the real-tail functional on literal root rows.

Actual integer prefixes are extended only FORMALLY by (EEC)^infinity to
define a finite real tail. No extension is asserted to remain integral.
"""
from fractions import Fraction as F
from math import gcd
from itertools import combinations
import json


def need(ok, message):
    if not ok:
        raise AssertionError(message)


result = {}
for p in (3, 5):
    checked = 0
    nonzero = 0
    content_changes = 0
    row_content_changes = 0
    determinant_checks = 0
    raw_not_feasible = None
    for x0 in (1, 3, 7, 27, 97, 871, 61355, 77671, 837799):
        z = (p-2)*x0+1
        zs, a, e = [z], [1], [0]
        H = 70
        for t in range(H):
            if zs[-1] % 2 == 0:
                zs.append(p*zs[-1]//2)
                a.append(p*a[-1])
                e.append(p*e[-1])
            else:
                zs.append((zs[-1]+1)//2)
                a.append(a[-1])
                e.append(e[-1]+2**t)
            need(a[-1]*z+e[-1] == 2**(t+1)*zs[-1], "whole prefix")
        # Formal EEC tail: R_H = 4/(p*p-8).
        cinf = F(e[-1], a[-1])+F(2**H, a[-1])*F(4, p*p-8)
        L = z+cinf
        phi = [a[t]*cinf-e[t] for t in range(H+1)]
        K = [a[t+1]+e[t+1] for t in range(H)]
        vals = [a[t]*z+e[t] for t in range(H+1)]
        for T in range(H-3):
            D = phi[T+1]/K[T]
            originals = []
            need(D > 0, "strictly positive tail budget")
            need(all(0 <= phi[j+1]/K[j] <= D for j in range(T, H)),
                 "complete all-later weighted dual slabs")
            if D > 1 and raw_not_feasible is None:
                raw_not_feasible = {"x0": x0, "T": T, "normalized_slab_ratio": str(D)}
            for U in sorted({T+2, min(H-1, T+9), H-1}):
                inds = (T, T+1, U)
                v0, v1, v2 = [vals[i] for i in inds]
                g01, g02 = gcd(v0, v1), gcd(v0, v2)
                c = (v1//g01+2*(v2//g02), -v0//g01, -2*(v0//g02))
                need(sum(ci*vals[i] for i, ci in zip(inds, c)) == 0, "literal root")
                A = sum(ci*a[i+1] for i, ci in zip(inds, c))
                B = sum(ci*e[i+1] for i, ci in zip(inds, c))
                G = gcd(A, B)
                if not G:
                    continue
                h = gcd(*c)
                need(G % h == 0, "row content separately divides full content")
                content_changes += G > 1
                row_content_changes += h > 1
                fA, fB = A//G, B//G
                target_phi = fA*cinf-fB
                actual_phi = sum(ci*phi[i+1] for i, ci in zip(inds, c))/G
                need(target_phi == actual_phi, "primitive original tail identity")
                weighted = F(sum(abs(ci)*K[i] for i, ci in zip(inds, c)), G)
                endpoint = F(K[U]*sum(abs(ci) for ci in c), G)
                endpoint_D = max(phi[j+1] for j in range(T, U+1))/K[U]
                need(abs(target_phi) <= D*weighted, "weighted price charge")
                need(abs(target_phi) <= endpoint_D*endpoint, "endpoint price charge")
                need(endpoint_D <= D, "endpoint and weighted normalization")
                need(abs(fA) <= weighted/F(1+F(e[T+1], a[T+1])),
                     "leading-coefficient price slab")
                originals.append((fA, fB, weighted, target_phi))
                # Local signed translation, including all primitive content.
                t = T+1
                raw_alpha, raw_beta = 2**t*fA, a[t]*fB-fA*e[t]
                hloc = gcd(raw_alpha, raw_beta)
                if hloc:
                    alpha, beta = raw_alpha//hloc, raw_beta//hloc
                    Rt = phi[t]/2**t
                    # Pullback is a_t*2^t/hloc times (fA,fB).
                    factor = F(a[t]*2**t, hloc)
                    need(factor*target_phi == 2**t*(alpha*Rt-beta),
                         "complete local tail transport")
                checked += 1
                nonzero += fA*z+fB != 0
            for (A1, B1, J1, phi1), (A2, B2, J2, phi2) in combinations(originals, 2):
                det = A1*B2-A2*B1
                if not det or not A1 or not A2:
                    continue
                need(det == A2*phi1-A1*phi2, "signed determinant identity")
                cfirst = F(e[T+1], a[T+1])
                need(abs(det) <= 2*D*J1*J2/(1+cfirst),
                     "complete paid determinant bound")
                need(J1*J2 >= (1+cfirst)/(2*D), "integer determinant lower bound")
                determinant_checks += 1
    result[str(p)] = {"root_rows": checked, "nonzero_evaluations": nonzero,
                      "nontrivial_complete_content": content_changes,
                      "nontrivial_row_content": row_content_changes,
                      "independent_pair_determinants": determinant_checks,
                      "raw_tail_slab_failure": raw_not_feasible}
print(json.dumps(result, indent=2))
