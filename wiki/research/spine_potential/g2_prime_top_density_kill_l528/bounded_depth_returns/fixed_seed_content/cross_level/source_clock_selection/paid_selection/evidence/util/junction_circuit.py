"""Paid head-circuit repair of the first binary mixed-junction double zero."""
from shared import OUTPUT, need
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from junction_two_zero import main as generate
from arithmetic import pairs, form, record, val

def main():
    generate()
    base = json.loads((HERE / 'junction_two_zero.json').read_text())
    z = base['z']
    c = base['row']
    anchor = base['inputs'][0]['j']
    e = base['inputs'][0]['paid']['e']
    need(e >= 2, 'e >= 2')
    circuit = [0] * len(c)
    circuit[anchor + e - 2] = 3
    circuit[anchor + e - 1] = -1
    P = pairs(z, len(c) + 5)
    need(form(circuit, P, 0) == form(circuit, P, 1) == (0, 0), 'form(circuit, P, 0) == form(circuit, P, 1) == (0, 0)')
    delta = form(circuit, P, 2)
    floor = anchor + e
    delta_value = delta[0] * z + delta[1]
    M = delta_value // 2 ** floor
    need(M % 2 and delta_value == 2 ** floor * M, 'M % 2 and delta_value == 2 ** floor * M')
    original = form(c, P, 2)
    value = original[0] * z + original[1]
    need(value % 2 ** floor == 0, 'value % 2 ** floor == 0')
    h = value // 2 ** floor
    determinant = original[0] * M - delta[0] * h
    need(determinant % 2, 'determinant % 2')
    saturated = []
    for N in (136, 300):
        nearest = 2 ** N // z
        p = min((a for a in range(max(1, nearest - 3), nearest + 5) if a % 2), key=lambda a: abs(a) + abs(2 ** N - z * a))
        target = (p, 2 ** N - z * p)
        w = 2 ** (N - floor)
        seed_scale = M * p - delta[0] * w
        circuit_scale = original[0] * w - h * p
        need(seed_scale % 2, 'seed_scale % 2')
        row = [seed_scale * x + circuit_scale * y for x, y in zip(c, circuit)]
        Fs = [form(row, P, i) for i in range(3)]
        need(all((x[0] % 2 for x in Fs)), 'all((x[0] % 2 for x in Fs))')
        need(all((a * z + b == 0 for a, b in Fs[:2])), 'all((a * z + b == 0 for a, b in Fs[:2]))')
        need(Fs[2] == tuple((determinant * x for x in target)), 'Fs[2] == tuple((determinant * x for x in target))')
        need(gcd(*Fs[2]) == abs(determinant), 'gcd(*Fs[2]) == abs(determinant)')
        rec = record(z, *Fs[2])
        need(rec['precision'] == N and rec['primitive'] == list(target), "rec['precision'] == N and rec['primitive'] == list(target)")
        rowgcd = gcd(*row)
        need(rowgcd % 2, 'rowgcd % 2')
        saturated.append(dict(N=N, target=target, seed_scale=seed_scale, circuit_scale=circuit_scale, scalar=determinant, row=row, row_gcd=rowgcd, price=sum(map(abs, row)), reduced_price=sum((abs(x // rowgcd) for x in row)), record=rec))
        print('saturated double-zero precision', N, 'Q', float(rec['Q']), 'Q/z', float(rec['Q'] / z))
    rows = []
    for N in [135, 136, 142, 150, 200, 300, 500, 800, 1200]:
        period = 2 ** (N - floor + 1)
        residue = (2 ** (N - floor) - h) * pow(M, -1, period) % period
        candidates = {residue, residue - period}
        for component, step in zip(original, delta):
            if step:
                center = (-component - residue * step) // (period * step)
                candidates.update((residue + period * k for k in range(center - 2, center + 3)))
        tested = []
        for t in candidates:
            row = [x + t * y for x, y in zip(c, circuit)]
            Fs = [form(row, P, i) for i in range(3)]
            need(Fs[:2] == [tuple(base['forms'][0]), tuple(base['forms'][1])], "Fs[:2] == [tuple(base['forms'][0]), tuple(base['forms'][1])]")
            need(all((a % 2 for a, b in Fs)), 'all((a % 2 for a, b in Fs))')
            need(Fs[2] == tuple((x + t * y for x, y in zip(original, delta))), 'Fs[2] == tuple((x + t * y for x, y in zip(original, delta)))')
            rec = record(z, *Fs[2])
            need(rec['precision'] == N and rec['value'], "rec['precision'] == N and rec['value']")
            rowgcd = gcd(*row)
            need(rowgcd % 2, 'rowgcd % 2')
            rec.update(t=t, row=row, row_gcd=rowgcd, price=sum(map(abs, row)), reduced_price=sum((abs(x // rowgcd) for x in row)))
            tested.append(rec)
        best = max(tested, key=lambda r: r['Q'])
        rows.append(dict(N=N, residue=residue, period=period, tested=len(tested), best=best))
        print('circuit target precision', N, 'tested', len(tested), 'best Q', float(best['Q']))
    (HERE / 'junction_circuit.json').write_text(json.dumps(dict(n=base['n'], z=z, anchor=anchor, e=e, floor=floor, M=M, circuit=circuit, delta=delta, original=original, determinant=determinant, saturated=saturated, rows=rows), indent=2, default=str) + '\n')
    print('PASS cost-four polynomial-zero circuit; full actual precision, gcd, original height and price at every tested row; no optimality claim')
if __name__ == '__main__':
    main()
