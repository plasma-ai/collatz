"""Remove the unnecessary mixed-junction price using a canonical K=1 root row."""
from shared import OUTPUT, need
import json
import sys
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs, block, form, record

def main():
    n = 695043993217074413482397858526745179
    z = n + 1
    out = []
    for T in (126, 133):
        P = pairs(z, T + 12)
        a, Et, y = P[T]
        e, b, t, K, k, w = block(y)
        need(e >= 2 and K == 1, 'e >= 2 and K == 1')
        seed = [0] * (e + 2)
        seed[0] = 1 + b * t
        seed[e + 1] = -t
        circuit = [0] * len(seed)
        circuit[e - 2] = 3
        circuit[e - 1] = -1
        local = P[T:]
        roots = [form(seed, local, j) for j in range(3)]
        need(roots[0] == (a, -a * z) and roots[1] == (3 * a, -3 * a * z), 'roots[0] == (a, -a * z) and roots[1] == (3 * a, -3 * a * z)')
        need(all((A * z + B == 0 for A, B in roots)), 'all((A * z + B == 0 for A, B in roots))')
        need(form(circuit, local, 0) == form(circuit, local, 1) == (0, 0), 'form(circuit, local, 0) == form(circuit, local, 1) == (0, 0)')
        R = roots[2]
        delta = form(circuit, local, 2)
        floor = T + e
        h = (R[0] * z + R[1]) // 2 ** floor
        M = (delta[0] * z + delta[1]) // 2 ** floor
        need(M == 2 * b * t - 1 and M % 2 and (delta[0] % 2 == 0), 'M == 2 * b * t - 1 and M % 2 and (delta[0] % 2 == 0)')
        determinant = R[0] * M - delta[0] * h
        need(determinant % 2, 'determinant % 2')
        rows = []
        for N in (136, 300):
            near = 2 ** N // z
            p = min((j for j in range(max(1, near - 3), near + 5) if j % 2), key=lambda j: abs(j) + abs(2 ** N - z * j))
            target = (p, 2 ** N - z * p)
            H = 2 ** (N - floor)
            s = M * p - delta[0] * H
            v = R[0] * H - h * p
            need(s % 2, 's % 2')
            c = [s * x + v * d for x, d in zip(seed, circuit)]
            Fs = [form(c, local, j) for j in range(3)]
            need(Fs[0] == tuple((s * x for x in roots[0])) and Fs[1] == tuple((s * x for x in roots[1])), 'Fs[0] == tuple((s * x for x in roots[0])) and Fs[1] == tuple((s * x for x in roots[1]))')
            need(Fs[2] == tuple((determinant * x for x in target)), 'Fs[2] == tuple((determinant * x for x in target))')
            need(all((A % 2 for A, B in Fs)) and all((A * z + B == 0 for A, B in Fs[:2])), 'all((A % 2 for A, B in Fs)) and all((A * z + B == 0 for A, B in Fs[:2]))')
            rec = record(z, *Fs[2])
            need(rec['precision'] == N and rec['primitive'] == list(target), "rec['precision'] == N and rec['primitive'] == list(target)")
            rowgcd = gcd(*c)
            need(rowgcd % 2 and abs(determinant) % rowgcd == 0, 'rowgcd % 2 and abs(determinant) % rowgcd == 0')
            price = sum((abs(x // rowgcd) for x in c))
            rows.append(dict(N=N, target=target, s=s, v=v, row=c, row_gcd=rowgcd, scalar=determinant, primitive_scalar=abs(determinant) // rowgcd, reduced_row=[x // rowgcd for x in c], price=sum(map(abs, c)), reduced_price=price, record=rec))
            print('canonical two-zero anchor', T, 'N', N, 'Q', float(rec['Q']), 'Q/z <1', rec['Q'] < z, 'reduced price', price)
        out.append(dict(n=n, z=z, T=T, e=e, t=t, y=y, seed=seed, circuit=circuit, roots=roots, delta=delta, floor=floor, M=M, determinant=determinant, rows=rows))
    (HERE / 'canonical_two_zero.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('PASS simple paid two-zero image repair, exact full scalar, row content and original height; no cofinal gain')
if __name__ == '__main__':
    main()
