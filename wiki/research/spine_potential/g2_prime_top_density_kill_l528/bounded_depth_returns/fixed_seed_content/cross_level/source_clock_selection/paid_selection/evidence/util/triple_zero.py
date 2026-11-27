"""Same-source paid triple zeros at the two literal binary macro types.

Author exact checks.  Selection prices are constructive, not global minima.
"""
from shared import OUTPUT, need
import json
import sys
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs, block, form, record

def construct(n, T, N, supplied_target=None):
    z = n + 1
    pref = pairs(z, T + 20)
    a, E, y = pref[T]
    e, power, b, K, _, _ = block(y)
    need(e in (2, 3) and K == 1, 'e in (2, 3) and K == 1')
    word = ''.join(('0' if v[2] % 2 else '1' for v in pref[T:T + 7]))
    need(word == ('1101110' if e == 2 else '1110110'), "word == ('1101110' if e == 2 else '1110110')")
    seed = [0] * 7
    seed[0] = 1 + power * b
    seed[e + 1] = -b
    j = 3 if e == 2 else 0
    circuit = [0] * 7
    circuit[j] = 3
    circuit[j + 1] = -1
    local = pref[T:]
    roots = [form(seed, local, k) for k in range(4)]
    defects = [form(circuit, local, k) for k in range(4)]
    need(roots[:3] == [(3 ** k * a, -3 ** k * a * z) for k in range(3)], 'roots[:3] == [(3 ** k * a, -3 ** k * a * z) for k in range(3)]')
    need(defects[:3] == [(0, 0)] * 3, 'defects[:3] == [(0, 0)] * 3')
    floor = T + j + 3
    R, delta = (roots[3], defects[3])
    rv, dv = (R[0] * z + R[1], delta[0] * z + delta[1])
    need(rv % 2 ** floor == dv % 2 ** floor == 0, 'rv % 2 ** floor == dv % 2 ** floor == 0')
    H, M = (rv // 2 ** floor, dv // 2 ** floor)
    need(M % 2 and R[0] % 2 and (delta[0] % 2 == 0), 'M % 2 and R[0] % 2 and (delta[0] % 2 == 0)')
    determinant = R[0] * M - delta[0] * H
    need(determinant % 2, 'determinant % 2')
    if e == 2:
        bnext = (9 * b + 1) // 16
        need((9 * b + 1) % 16 == 0 and bnext % 2, '(9 * b + 1) % 16 == 0 and bnext % 2')
        need(R[0] == 9 * a * (1 - 18 * b), 'R[0] == 9 * a * (1 - 18 * b)')
        need(H == (1 - 18 * b) * bnext, 'H == (1 - 18 * b) * bnext')
        need(M == 54 * bnext - 1, 'M == 54 * bnext - 1')
        need(determinant == 9 * a * (18 * b - 1), 'determinant == 9 * a * (18 * b - 1)')
    else:
        need(b % 16 == 5, 'b % 16 == 5')
        need(R[0] == 27 * a * (1 + 18 * b), 'R[0] == 27 * a * (1 + 18 * b)')
        need(H == 2 * b * (5 + 243 * b), 'H == 2 * b * (5 + 243 * b)')
        need(M == 54 * b - 1, 'M == 54 * b - 1')
        need(determinant == 27 * a * (16 * b - 1), 'determinant == 27 * a * (16 * b - 1)')
    need(record(z, *R)['precision'] == T + 6, "record(z, *R)['precision'] == T + 6")
    need(N >= floor, 'N >= floor')
    if supplied_target is None:
        near = 2 ** N // z
        p = min((j for j in range(max(1, near - 3), near + 5) if j % 2), key=lambda j: abs(j) + abs(2 ** N - z * j))
        target = (p, 2 ** N - z * p)
    else:
        target = supplied_target
    need(gcd(*target) == 1 and target[0] % 2, 'gcd(*target) == 1 and target[0] % 2')
    value = target[0] * z + target[1]
    need(value and value % 2 ** floor == 0, 'value and value % 2 ** floor == 0')
    h = value // 2 ** floor
    s = M * target[0] - delta[0] * h
    t = R[0] * h - H * target[0]
    need(s % 2, 's % 2')
    row = [s * x + t * d for x, d in zip(seed, circuit)]
    forms = [form(row, local, k) for k in range(7)]
    need(all((A % 2 and A * z + B == 0 for A, B in forms[:3])), 'all((A % 2 and A * z + B == 0 for A, B in forms[:3]))')
    need(forms[3] == tuple((determinant * x for x in target)), 'forms[3] == tuple((determinant * x for x in target))')
    need(gcd(*forms[3]) == abs(determinant), 'gcd(*forms[3]) == abs(determinant)')
    rowgcd = gcd(*row)
    need(rowgcd == gcd(s, t), 'rowgcd == gcd(s, t)')
    need(rowgcd % 2 and determinant % rowgcd == 0, 'rowgcd % 2 and determinant % rowgcd == 0')
    reduced = [c // rowgcd for c in row]
    reduced_forms = [form(reduced, local, k) for k in range(4)]
    need(all((A % 2 and A * z + B == 0 for A, B in reduced_forms[:3])), 'all((A % 2 and A * z + B == 0 for A, B in reduced_forms[:3]))')
    need(reduced_forms[3] == tuple((determinant // rowgcd * x for x in target)), 'reduced_forms[3] == tuple((determinant // rowgcd * x for x in target))')
    rec = record(z, *forms[3])
    need(rec['precision'] == N, "rec['precision'] == N")
    return dict(n=n, z=z, T=T, prefix=(a, E), y=y, word=word, e=e, b=b, seed=seed, circuit=circuit, roots=roots, defects=defects, floor=floor, H=H, M=M, determinant=determinant, N=N, target=target, s=s, t=t, row=row, forms=forms, row_gcd=rowgcd, reduced_row=reduced, full_price=sum(map(abs, row)), reduced_price=sum(map(abs, reduced)), record=rec)

def main():
    n = 695043993217074413482397858526745179
    out = []
    for T in (126, 133):
        for N in (136, 140, 300) if T == 126 else (140, 300):
            r = construct(n, T, N)
            out.append(r)
            print('anchor', T, 'word', r['word'], 'floor', r['floor'], 'N', N, 'Q', r['record']['Q'], 'Q<z', r['record']['Q'] < n + 1, 'reduced price', r['reduced_price'])
    (HERE / 'triple_zero.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    pp = pairs(n + 1, 150)
    need(all((2 ** j * pp[j][2] % 2 ** 139 == 0 for j in range(136, 151))), 'all((2 ** j * pp[j][2] % 2 ** 139 == 0 for j in range(136, 151)))')
    print('PASS two literal types, five complete same-row triple-zero lifts;')
    print('the T=133 delay-three clock has floor139, so precision136 is inadmissible')
if __name__ == '__main__':
    main()
