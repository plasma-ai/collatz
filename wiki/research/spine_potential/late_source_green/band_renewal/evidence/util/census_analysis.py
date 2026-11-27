"""Analyze band_moments output: UM table, in-horizon exactness, FF ratios.
Usage: python analyze.py bm.txt KFFMAX out.json
"""
import json
import math
import sys


def load(path):
    S, N = {}, {}
    with open(path) as f:
        head = f.readline()
        for line in f:
            p = line.split()
            q, K = float(p[1]), int(p[2])
            vals = [float(v) for v in p[3:]]
            (S if p[0] == "S" else N)[(q, K)] = vals
    return head, S, N


def main():
    path, kff, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    head, S, N = load(path)
    qs = sorted({q for q, _ in S})
    kmax = max(K for _, K in S)
    res = {"header": head.strip(), "q": {}}
    for q in qs:
        kap = (1 + 3 ** q) / 2 ** (1 + q)
        u = {K: [s / 2 ** K for s in S[(q, K)]] for K in range(kmax + 1)}
        rows = []
        for K in range(kmax + 1):
            uk = u[K]
            tmax = max(range(len(uk)), key=lambda t: uk[t])
            inh = max(abs(uk[t] / kap ** t - 1) for t in range(K + 1))
            row = {"K": K, "U": uk[tmax], "t_at_U": tmax, "inhorizon_relerr": inh}
            if 1 <= K <= kff:
                nk = N[(q, K)]
                miss = sum(nk[kp] for kp in range(kmax + 1, len(nk)))
                if miss != 0:
                    raise RuntimeError('incomplete destination mixture')
                tot = sum(nk)
                best, sbest = 0.0, None
                for s in range(1, len(uk) - K):
                    lhs = uk[K + s]
                    rhs = sum(nk[kp] * u[kp][s] for kp in range(min(kmax + 1, len(nk)))) / 2 ** K
                    if rhs > 0 and lhs / rhs > best:
                        best, sbest = lhs / rhs, s
                row.update({"A": best, "s_at_A": sbest, "A_kappa_K": best * kap ** K,
                            "N_total_over_kappaK": tot / 2 ** K / kap ** K,
                            "N_missing_frac": miss / tot})
            rows.append(row)
        res["q"][str(q)] = {"kappa": kap, "rows": rows}
        print(f"q={q} kappa={kap:.6f}")
        for r in rows:
            s = f"  K={r['K']:2d} U={r['U']:.5f} (t={r['t_at_U']:3d}) inh_err={r['inhorizon_relerr']:.1e}"
            if "A" in r:
                s += f" A={r['A']:.4f} (s={r['s_at_A']}) A*kap^K={r['A_kappa_K']:.4f} miss={r['N_missing_frac']:.1e}"
            print(s)
    with open(out, "w") as f:
        json.dump(res, f, indent=1)


if __name__ == "__main__":
    main()
