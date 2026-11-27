"""Exact tests of a local loss induction and its unchanged-residue repair.

No asymptotic assertion is inferred from a census.
"""
from checks import OUT, ASSETS, require
from pathlib import Path
import json
import math

def prefixes(runs):
    N = S = T = 0
    result = []
    for d, dp in zip(runs, runs[1:]):
        T = 3 ** d * T + 2 ** N
        S += d
        N += dp + 1
        mod = 2 ** (N + 1)
        rho = (2 ** N - T) * pow(pow(3, S, mod), -1, mod) % mod
        result.append((N, S, T, rho))
    return result

def finite_ladders():
    result = []
    for d in (4, 8, 16, 32, 64, 128, 256, 512, 1024):
        runs = [d, d + 1, d + 2]
        states = prefixes(runs)
        M = states[-1][3]
        banks = [M]
        for u, v in zip(runs, runs[1:]):
            z = 3 ** u * banks[-1] + 1
            require(z % 2 ** (v + 1) == 0, 'induction: z % 2 ** (v + 1) == 0')
            banks.append(z // 2 ** (v + 1))
            require(banks[-1] % 2 == 1 and banks[-1] % 3 != 0, 'induction: banks[-1] % 2 == 1 and banks[-1] % 3 != 0')
        require((3 ** runs[1] + 1) ** 5 < 2 ** (8 * runs[1]), 'induction: (3 ** runs[1] + 1) ** 5 < 2 ** (8 * runs[1])')
        lower = runs[2] + 1 - 2 * runs[1] / 5
        ell = math.log2(3 + runs[1] + runs[2])
        result.append(dict(d=d, source_bits=M.bit_length(), increment_lower=lower, log_charge=ell, lower_ratio=lower / ell))
    return result

def discrete_log9(u, k, square=9):
    """u=1 mod 8; return e<2^(k-3) with square^e=u mod 2^k.

    Both squares used here (9 and 25) satisfy v2(square-1)=3.
    """
    require(k >= 3 and u % 8 == 1, 'induction: k >= 3 and u % 8 == 1')
    require((square - 1) % 16 == 8, 'induction: (square - 1) % 16 == 8')
    e = 0
    for precision in range(4, k + 1):
        mod = 1 << precision
        if pow(square, e, mod) != u % mod:
            e += 1 << precision - 4
        require(pow(square, e, mod) == u % mod, 'induction: pow(square, e, mod) == u % mod')
    require(e < 1 << k - 3, 'induction: e < 1 << k - 3')
    return e

def persistent_tail(tail, base=3, toll=1, M=7):
    """One source M=7, with r0 chosen once, realizes this whole tail.

    Huge banks are defined symbolically, not expanded. Endpoint residues
    certify their exact positive integrality and oddness by triangular
    subtraction. This keeps large-exponent checks small and exact.
    """
    require(tail and min(tail) >= 3, 'induction: tail and min(tail) >= 3')
    require(all((3 * v < 5 * u + 2 for u, v in zip(tail, tail[1:]))), 'induction: all((3 * v < 5 * u + 2 for u, v in zip(tail, tail[1:])))')
    N = 0
    tail_sum = 0
    T = 0
    states = []
    for j, dp in enumerate(tail):
        if j == 0:
            T = toll
        else:
            T = base ** tail[j - 1] * T + toll * 2 ** N
            tail_sum += tail[j - 1]
        N += dp + 1
        states.append((N, tail_sum, T))
    k = N + 1
    mod = 1 << k
    u = ((1 << N) - T) * pow(M * pow(base, tail_sum, mod), -1, mod) % mod
    e = discrete_log9(u, k, base * base)
    r0 = 2 * e
    period = 1 << k - 2
    if r0 < max(4, tail[0]):
        r0 += period
    require(3 * tail[0] < 5 * r0 + 2, 'induction: 3 * tail[0] < 5 * r0 + 2')
    if base == 5:
        require((pow(2, r0, 3) * M - 1) % 3 == 0, 'induction: (pow(2, r0, 3) * M - 1) % 3 == 0')
    checks = []
    for Nj, sj, Tj in states:
        modj = 1 << Nj + 1
        Aj = pow(base, r0 + sj, modj)
        require((M * Aj + Tj) % modj == 1 << Nj, 'induction: (M * Aj + Tj) % modj == 1 << Nj')
        rho = ((1 << Nj) - Tj) * pow(Aj, -1, modj) % modj
        require(rho == M, 'induction: rho == M')
        checks.append(dict(N=Nj, source_residue=rho))
    credit_dominates = 8 * N < 3 * r0
    return dict(base=base, toll=toll, tail=tail, r0=str(r0), r0_bits=r0.bit_length(), K=k, M=M, persistence_prefixes=checks, initial_height_dominates_entire_window=credit_dominates)

def census(d0):
    bound = 1 << 28
    stack = [(0, 0, 0, [d0], 1, None)]
    count = longest = max_N = persistence = 0
    best = (-1000000000.0, None)
    worst_increment = (-1000000000.0, None)
    while stack:
        N, S, T, ds, product, oldrho = stack.pop()
        require(len(ds) < 1000, 'induction: len(ds) < 1000')
        d = ds[-1]
        for dp in range(4, (5 * d + 1) // 3 + 1):
            Nn = N + dp + 1
            Sn = S + d
            Tn = 3 ** d * T + 2 ** N
            mod = 2 ** (Nn + 1)
            rho = (2 ** Nn - Tn) * pow(pow(3, Sn, mod), -1, mod) % mod
            if rho >= bound:
                continue
            require(rho % 2 == 1, 'induction: rho % 2 == 1')
            prod = product * (3 + d + dp)
            require(2 ** Nn <= rho * prod ** 2, 'induction: 2 ** Nn <= rho * prod ** 2')
            count += 1
            longest = max(longest, len(ds))
            max_N = max(max_N, Nn)
            score = (Nn - math.log2(rho)) / math.log2(prod)
            if score > best[0]:
                best = (score, dict(M=rho, runs=ds + [dp], N=Nn))
            if oldrho == rho:
                persistence += 1
                local_ratio = (dp + 1) / math.log2(3 + d + dp)
                if local_ratio > worst_increment[0]:
                    worst_increment = (local_ratio, dict(M=rho, runs=ds + [dp]))
            stack.append((Nn, Sn, Tn, ds + [dp], prod, rho))
    return dict(d0=d0, count=count, longest=longest, max_N=max_N, best_ratio=best[0], best=best[1], persistence=persistence, worst_persistence_local_ratio=worst_increment[0], worst_persistence=worst_increment[1], C2_failures=0)

def main():
    result = dict(ladders=finite_ladders(), persistent=[persistent_tail([d] * q) for d, q in ((4, 2), (8, 4), (16, 8), (32, 8), (64, 8))], irregular=persistent_tail([8, 9, 8, 10, 12, 11, 13, 12]), controls=[persistent_tail([4, 5, 4, 6], 3, -1, 1), persistent_tail([4, 5, 4, 6], 5, 1, 7)], census=[census(d) for d in (4, 8, 16, 32)])
    require([row['count'] for row in result['census']] == [584, 926, 1015, 1005], "induction: [row['count'] for row in result['census']] == [584, 926, 1015, 1005]")
    (OUT / 'induction.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    main()
