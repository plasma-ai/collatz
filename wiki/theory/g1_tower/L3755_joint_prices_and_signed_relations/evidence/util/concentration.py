"""Full exact norms for concentrating a real-small even toll in Haar phase.

One fixed source 41, all rows through cuts 8 and 10, both multiplier and
graph-product norms.  No numerical integration or truncated product norm.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json

from sympy import Matrix


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def multiply(p, q):
    out = defaultdict(F)
    for (t, r), c in p.items():
        for (u, s), d in q.items():
            out[t+u, r*s] += c*d
    return {k:v for k,v in out.items() if v}


def norm(p):
    return sum((c*c for c in p.values()), F(0))


def graph(n, N):
    x, out = n, {}
    for t in range(N):
        out[t, F(x+1)] = F(1)
        x = (3*x+1)//2 if x%2 else x//2
    return out


def main():
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    # Joint columns: time, nu_2, nu_3, nu_7, nu_61.
    w = Matrix([1, -1, 1, 0, 0])
    tau = Matrix([0, 6, -2, -1, 0])       # 64/63
    eta1 = Matrix([2, 4, -1, -1, 0])     # s^2*(32/42)
    eta2 = Matrix([8, 0, -1, -1, 1])     # s^8*(122/42)
    require(Matrix.hstack(w, tau, eta1, eta2).rank() == 4, 'joint character independence')
    h0 = {(0,F(1)):F(1), (1,F(3,2)):F(-2,3), (3,F(27,8)):F(-1,3)}
    rho, r = F(62,63), F(64,63)
    rows = []
    for N, base in ((8,F(52,9)), (10,F(68,9))):
        Z = graph(41, N)
        require(norm(h0) + norm(multiply(h0,Z)) == base, 'exact base full energy')
        for degree in (0,1,2,8,16):
            k = {(0,r**j):rho**j for j in range(degree+1)}
            h = multiply(h0,k)
            energy = norm(h) + norm(multiply(h,Z))
            expected = base * sum((rho**(2*j) for j in range(degree+1)), F(0))
            require(energy == expected, 'exact full concentrated energy')
            rows.append(dict(N=N, degree=degree, energy=str(energy),
                             h_support=len(h), product_support=len(multiply(h,Z))))
    # Exact optimum for the analytic single independent phase at fixed norm.
    energy_factor = 1/(1-rho*rho)
    error_ratio = 2*(1-rho)
    require(energy_factor == F(3969,125), 'limiting norm factor')
    require(error_ratio == F(2,63), 'limiting normalized error')
    require(1/energy_factor == error_ratio-error_ratio**2/4, 'sharp concentration tradeoff')
    require(F(52,9)*energy_factor == F(22932,125), 'cut-eight energy')
    require(F(68,9)*energy_factor == F(29988,125), 'cut-ten energy')
    (Path(__file__).resolve().parents[1] / 'output' / 'real_phase_kernel.json').write_text(json.dumps(dict(
        source=41, real_toll=str(r), rho=str(rho), trials=rows,
        limiting_norm_factor=str(energy_factor),
        limiting_normalized_phase_error=str(error_ratio),
        limiting_energies={'8':str(F(22932,125)), '10':str(F(29988,125))}),
        indent=2)+'\n')
    print('exact complete kernel norms:', len(rows), 'passed')
    print('limiting energies:', F(22932,125), F(29988,125))

    return True


if __name__ == '__main__':
    main()
