"""Paid multiple-return repairs and finite residue/mantissa calibration."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, log2
from pathlib import Path
import json
import sys
from sympy import Matrix
from multiple_returns import image, out, quality

def paid_test(z, S, n):
    st, P, tape, K, H, d = image(z, S, n)
    basis = [list(map(int, r)) for r in Matrix(K).lll().tolist()]
    if not all((out(P, v, i)[0] * z + out(P, v, i)[1] == 0 for v in basis for i in range(n))):
        raise AssertionError('exact arithmetic obligation failed at source line 15')
    best = None
    genuine = 0
    for scalar in product(range(-2, 3), repeat=len(basis)):
        c = [sum((s * r[j] for s, r in zip(scalar, basis))) for j in range(S + 1)]
        root = out(P, c, 0)
        if root[0] % 2 == 0:
            continue
        F = out(P, c, n)
        val = F[0] * z + F[1]
        if not val:
            continue
        genuine += 1
        B = sum(map(abs, c))
        q = Q(quality(F, z))
        key = (q, -B)
        if best is None or key > best[0]:
            best = (key, dict(c=c, price=B, root=root, F=F, content=gcd(*F), evaluation=val, Q=str(q)))
    if not best is not None:
        raise AssertionError('exact arithmetic obligation failed at source line 34')
    selected = best[1]['c']
    if not all((out(P, selected, i)[0] * z + out(P, selected, i)[1] == 0 for i in range(n))):
        raise AssertionError('exact arithmetic obligation failed at source line 36')
    return dict(z=z, S=S, n=n, C_runs_max=max(map(len, tape.split('E'))), root_conductor=d, search_dimension=len(basis), genuine_tested=genuine, selected=best[1])

def trajectory(z):
    out = []
    for _ in range(10000):
        out.append(z)
        if z == 2:
            return out
        z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
    raise AssertionError('finite trajectory did not reach the retained tail')

def mutual_information(table):
    N = sum(map(sum, table))
    if not N:
        return None
    a = list(map(sum, table))
    b = list(map(sum, zip(*table)))
    return sum((c / N * log2(c * N / (a[i] * b[j])) for i, row in enumerate(table) for j, c in enumerate(row) if c))

def mantissa_test():
    seeds = (28, 704, 77032, 837800, 670617280, 9780657631)
    states = {}
    paths = []
    for seed in seeds:
        zz = trajectory(seed)
        depths = [(z & -z).bit_length() - 1 for z in zz]
        suffix = -10 ** 9
        for t in range(len(zz) - 1, -1, -1):
            score = 3 * depths[t] - 2 * t
            pd = score >= suffix
            suffix = max(suffix, score)
            if pd and depths[t] in (1, 2) and (zz[t] >= max(seed, 256)):
                states[zz[t]] = depths[t]
        paths.append(dict(seed=seed, length=len(zz) - 1, maximum=max(zz)))
    panels = []
    for depth in (1, 2):
        for bits in (3, 5):
            table = [[0] * 8 for _ in range(2 ** bits)]
            for z, d in states.items():
                if d != depth:
                    continue
                h = z.bit_length() - 1
                mantissa = (z - 2 ** h) * 8 // 2 ** h
                table[z % 2 ** bits][mantissa] += 1
            panels.append(dict(depth=depth, residue_bits=bits, N=sum(map(sum, table)), table=table, empirical_MI_bits=mutual_information(table)))
    return dict(paths=paths, deduplicated_states=len(states), panels=panels, scope='Finite exploratory distributions; neither independence nor a rigidity theorem is inferred.')

def main():
    result = dict(paid_tests=[paid_test(61356, 7, n) for n in (2, 3, 4)], residue_mantissa=mantissa_test())
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(paid_tests=result['paid_tests'], residue_mantissa_panels=[{k: v for k, v in p.items() if k != 'table'} for p in result['residue_mantissa']['panels']]), indent=2))
if __name__ == '__main__':
    main()
