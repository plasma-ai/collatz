"""A guarded quarter source beyond the paired-return reserve ceiling."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
import sys
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from three_runs import replay, require, rho, vp
from arithmetic import affine, native_residue, controlled_replay
W = 'EOEEEOEEOOOOOOOOOOEEEOOOEOEEOEEOEEEEOEO'
V = 'EOEOOEOOOOOOOOOOOOEOEEEEEEEOEOEEOEOOOEE'

def fractions(q):
    return [q.numerator, q.denominator]

def price_table(word=W):
    full = word + 'O'
    rows = []
    for clock in range(len(word) + 1):
        A = full[:clock]
        a, c, denom = affine(A)
        p = A.count('O')
        D = c - a
        b = 0
        while full[clock + b] == 'E':
            b += 1
        F = D + (denom << b)
        require(F > 0, 'nonpositive forward shift offset')
        v = vp(F, 3)
        alpha = Fraction(2 ** v * a, 3 ** v * (denom << b))
        beta = Fraction(2 ** v * F, 3 ** v * (denom << b))
        H = D + denom
        odd = None
        if H > 0:
            u = vp(H, 3)
            if b == 0 or u > 0:
                odd = {'v': u, 'alpha': fractions(Fraction(2 ** u * a, 3 ** u * denom)), 'beta': fractions(Fraction(2 ** u * H, 3 ** u * denom))}
        else:
            require(clock == 0, 'unexpected zero odd-only offset')
        rows.append({'clock': clock, 'p': p, 'binary_order': b, 'D': D, 'F': F, 'v': v, 'alpha': fractions(alpha), 'beta': fractions(beta), 'odd_only': odd})
    threshold = None
    for i in range(3, 200):
        ok = True
        for row in rows:
            if i + row['p'] <= row['v'] or Fraction(*row['alpha']) * Fraction(3, 2) ** i < 1:
                ok = False
                break
            odd = row['odd_only']
            if odd and (i + row['p'] <= odd['v'] or Fraction(*odd['alpha']) * Fraction(3, 2) ** i < 1):
                ok = False
                break
        if ok:
            threshold = i
            break
    require(threshold is not None, 'no finite coefficient threshold')
    return (rows, threshold)

def fixture(i, w, rows):
    R = 2 ** i * w
    U = 3 ** i * w
    Q = R // 4
    path = replay(U - 1, W)
    other = replay(U // 9 - 1, V)
    require(path[-1] == other[-1], 'quarter merger')
    require(replay(Q - 1, 'O' * (i - 2) + V)[-1] == path[-1], 'canonical quarter')
    require(Q < R and Q % 2 == 0 and Q % 3 and (rho(Q - 1) == Q), 'quarter price')
    require(all((x != y for x in path[:-1] for y in other[:-1])), 'an earlier mutual meeting was omitted')
    require(path[-1] % 2, 'extra endpoint guard')
    ordinary = []
    odd_only = []
    for row, z in zip(rows, path):
        require(vp(z, 2) == row['binary_order'], 'binary order table')
        val = Fraction(*row['alpha']) * U + Fraction(*row['beta'])
        require(val == rho(z), 'forward price table')
        ordinary.append([row['clock'], int(val)])
        k = vp(z + 1, 3)
        q = 2 ** k * ((z + 1) // 3 ** k)
        if q % 2 == 0:
            if row['clock'] == 0:
                require(q == R, 'initial odd-only source')
            else:
                spec = row['odd_only']
                require(spec is not None, 'missing odd-only row')
                value = Fraction(*spec['alpha']) * U + Fraction(*spec['beta'])
                require(value == q, 'odd-only price table')
            odd_only.append([row['clock'], q])
    require(all((v > R for _, v in ordinary)), 'earlier ordinary payment')
    require(all((v >= R for _, v in odd_only)), 'earlier odd-only payment')
    return {'i': i, 'w': w, 'R': R, 'U': U, 'Q': Q, 'meeting': path[-1], 'minimum_forward': min((v for _, v in ordinary)), 'minimum_odd_only': min((v for _, v in odd_only))}

def main():
    aw, cw, den = affine(W)
    av, cv, denv = affine(V)
    require(den == denv == 2 ** 39 and aw == 3 ** 20 and (av == 3 ** 22), 'word coefficients')
    require(cw - aw == cv - av == 628706819653, 'equal shifted carry')
    residue, modulus = native_residue(W)
    stronger, strong_modulus = native_residue(W + 'O')
    vr, vm = native_residue(V)
    require((9 * (vr + 1) - (residue + 1)) % modulus == 0, 'quarter guard compatibility')
    require((stronger + 1) % modulus == residue + 1, 'guard projection')
    rows, threshold = price_table()
    fixtures = [fixture(14, 50912252195, rows)]
    for i in [threshold, threshold + 1, 23, 31, 50, 101]:
        w = (stronger + 1) * pow(3 ** i, -1, strong_modulus) % strong_modulus
        while w % 3 == 0:
            w += strong_modulus
        fixtures.append(fixture(i, w, rows))
    controls = []
    for mult, constant in [(3, -1), (5, 1)]:
        original = controlled_replay(fixtures[0]['U'] - 1, W, mult, constant)
        incoming = controlled_replay(fixtures[0]['U'] // 9 - 1, V, mult, constant)
        require(not (original['native'] and incoming['native'] and (original['states'][-1] == incoming['states'][-1])), 'changed-map fixture merger survives')
        controls.append({'multiplier': mult, 'constant': constant, 'original': original, 'incoming': incoming})
    old_guard = 8680203
    old_mod = 2 ** 28
    require((residue + 1) % old_mod != old_guard, 'same guard as old L5282')
    data = {'W': W, 'V': V, 'coefficients': {'original': aw, 'incoming': av, 'denominator': den, 'physical_carries': [cw, cv], 'shifted_carry': cw - aw}, 'original_U_guard': [residue + 1, modulus], 'incoming_U_guard': [vr + 1, vm], 'strengthened_U_guard': [stronger + 1, strong_modulus], 'nonpayment_threshold': threshold, 'prices': rows, 'fixtures': fixtures, 'controls': controls, 'old_L5282_guard_disjoint': True}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(data, indent=2) + '\n')
    print(json.dumps({k: v for k, v in data.items() if k not in ['prices', 'controls']}, indent=2))
if __name__ == '__main__':
    main()
