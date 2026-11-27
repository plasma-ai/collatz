"""Paid four evaluated zeros using two actual binary macroblocks.

Two genuine three-zero seeds are combined, then an evaluated boundary
circuit is kept with its original coordinates and all prices.  No global
minimum or useful infinite-source rate is asserted.
"""
from shared import OUTPUT, need
import json
import sys
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs, block, form, record

def canonical(local, offset, z, length):
    a, E, y = local[offset]
    e, power, b, K, _, _ = block(y)
    word = ''.join(('0' if r[2] % 2 else '1' for r in local[offset:offset + 7]))
    need(word == ('1101110' if e == 2 else '1110110') and K == 1, "word == ('1101110' if e == 2 else '1110110') and K == 1")
    row = [0] * length
    row[offset] = 1 + power * b
    row[offset + e + 1] = -b
    fs = [form(row, local, j) for j in range(5)]
    need(fs[:3] == [(3 ** j * a, -3 ** j * a * z) for j in range(3)], 'fs[:3] == [(3 ** j * a, -3 ** j * a * z) for j in range(3)]')
    return (row, e, fs)

def construct(n, T, Ns):
    z = n + 1
    pref = pairs(z, T + 32)
    local = pref[T:]
    length = 12
    r0, e0, fs0 = canonical(local, 0, z, length)
    r1, e1, fs1 = canonical(local, 7, z, length)
    h0 = (fs0[3][0] * z + fs0[3][1]) // 2 ** (T + 6)
    h1 = (fs1[3][0] * z + fs1[3][1]) // 2 ** (T + 13)
    need(h0 % 2 and h1 % 2, 'h0 % 2 and h1 % 2')
    need(fs0[3][0] * z + fs0[3][1] == 2 ** (T + 6) * h0, 'fs0[3][0] * z + fs0[3][1] == 2 ** (T + 6) * h0')
    need(fs1[3][0] * z + fs1[3][1] == 2 ** (T + 13) * h1, 'fs1[3][0] * z + fs1[3][1] == 2 ** (T + 13) * h1')
    U, V = (128 * h1, -h0)
    seed = [U * x + V * y for x, y in zip(r0, r1)]
    seed_forms = [form(seed, local, j) for j in range(5)]
    need(all((A % 2 and A * z + B == 0 for A, B in seed_forms[:4])), 'all((A % 2 and A * z + B == 0 for A, B in seed_forms[:4]))')
    R = seed_forms[4]
    need(R[0] % 2 and (R[0] * z + R[1]) % 2 ** (T + 14) == 0, 'R[0] % 2 and (R[0] * z + R[1]) % 2 ** (T + 14) == 0')
    lo = e0
    hi = 6 if e0 == e1 else 7 + e1
    following = [5 - e0, e1 if hi == 6 else 5 - e1]
    need(sorted(following) == [2, 3], 'sorted(following) == [2, 3]')
    M0, M1 = (2 * local[lo][2] - 1, 2 * local[hi][2] - 1)
    need(M0 % 2 and M1 % 2, 'M0 % 2 and M1 % 2')
    c0, c1 = ([0] * length, [0] * length)
    c0[lo - 1], c0[lo] = (3, -1)
    c1[hi - 1], c1[hi] = (3, -1)
    W, X = (2 ** (hi - lo) * M1, -M0)
    circuit = [W * x + X * y for x, y in zip(c0, c1)]
    circuit_forms = [form(circuit, local, j) for j in range(5)]
    need(circuit_forms[0] == circuit_forms[2] == circuit_forms[3] == (0, 0), 'circuit_forms[0] == circuit_forms[2] == circuit_forms[3] == (0, 0)')
    need(sum(circuit) % 2 == 0, 'sum(circuit) % 2 == 0')
    need(circuit_forms[1][0] * z + circuit_forms[1][1] == 0, 'circuit_forms[1][0] * z + circuit_forms[1][1] == 0')
    delta = circuit_forms[4]
    floor = T + hi + 3
    need(floor <= T + 13, 'floor <= T + 13')
    H = (R[0] * z + R[1]) // 2 ** floor
    M = (delta[0] * z + delta[1]) // 2 ** floor
    need(H % 2 == 0 and M % 2 and (delta[0] % 2 == 0), 'H % 2 == 0 and M % 2 and (delta[0] % 2 == 0)')
    need(delta[0] * z + delta[1] == 2 ** floor * M, 'delta[0] * z + delta[1] == 2 ** floor * M')
    J = R[0] * M - delta[0] * H
    need(J % 2, 'J % 2')
    out = []
    for N in Ns:
        need(N >= floor, 'N >= floor')
        near = 2 ** N // z
        p = min((p for p in range(max(1, near - 3), near + 5) if p % 2), key=lambda p: abs(p) + abs(2 ** N - z * p))
        target = (p, 2 ** N - z * p)
        h = 2 ** (N - floor)
        s, t = (M * p - delta[0] * h, R[0] * h - H * p)
        need(s % 2, 's % 2')
        row = [s * x + t * d for x, d in zip(seed, circuit)]
        fs = [form(row, local, j) for j in range(8)]
        need(all((A % 2 and A * z + B == 0 for A, B in fs[:4])), 'all((A % 2 and A * z + B == 0 for A, B in fs[:4]))')
        need(fs[4] == tuple((J * x for x in target)), 'fs[4] == tuple((J * x for x in target))')
        need(fs[4][0] * z + fs[4][1] != 0, 'fs[4][0] * z + fs[4][1] != 0')
        need(gcd(*target) == 1 and gcd(*fs[4]) == abs(J), 'gcd(*target) == 1 and gcd(*fs[4]) == abs(J)')
        rho = gcd(*row)
        need(rho % 2 and J % rho == 0, 'rho % 2 and J % rho == 0')
        reduced = [v // rho for v in row]
        f = record(z, *fs[4])
        need(f['precision'] == N and f['primitive'] == list(target), "f['precision'] == N and f['primitive'] == list(target)")
        need(all((form(reduced, local, j)[0] % 2 and form(reduced, local, j)[0] * z + form(reduced, local, j)[1] == 0 for j in range(4))), 'all((form(reduced, local, j)[0] % 2 and form(reduced, local, j)[0] * z + form(reduced, local, j)[1] == 0 for j in range(4)))')
        out.append(dict(N=N, target=target, s=s, t=t, row=row, forms=fs, scalar=J, row_gcd=rho, reduced_row=reduced, reduced_scalar=J // rho, full_price=sum(map(abs, row)), reduced_price=sum(map(abs, reduced)), record=f))
    return dict(n=n, z=z, T=T, e0=e0, e1=e1, prefix=local[0][:2], h0=h0, h1=h1, U=U, V=V, canonical0=r0, canonical1=r1, seed=seed, seed_forms=seed_forms, lo=lo, hi=hi, following=following, M0=M0, M1=M1, W=W, X=X, circuit=circuit, circuit_forms=circuit_forms, floor=floor, H=H, M=M, determinant=J, rows=out)

def main():
    n = 695043993217074413482397858526745179
    out = []
    for T in (84, 98, 112, 119, 126):
        rec = construct(n, T, (140, 300))
        out.append(rec)
        for r in rec['rows']:
            print('four-zero anchor', T, 'types', (rec['e0'], rec['e1']), 'floor', rec['floor'], 'N', r['N'], 'Q', r['record']['Q'], 'Q<z', r['record']['Q'] < n + 1, 'reduced price', r['reduced_price'])
    (HERE / 'four_zero.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    need({(r['e0'], r['e1']) for r in out} == {(2, 2), (2, 3), (3, 2), (3, 3)}, "{(r['e0'], r['e1']) for r in out} == {(2, 2), (2, 3), (3, 2), (3, 3)}")
    print('PASS ten literal four-zero lifts, all four two-block types on one original; full output and coefficient content retained')
if __name__ == '__main__':
    main()
