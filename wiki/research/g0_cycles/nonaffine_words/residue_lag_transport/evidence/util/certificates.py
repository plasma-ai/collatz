"""Replay complete finite cells from exact witnesses, without discovery floats."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import json

from checks import Cone, canonical, orbit, prefixes, primitive, require
from lag_smoothing import candidates, interpolate, native
from lap_lifting import lift, modq, signed_check, val

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'output'
TARGET = (3, 1, 1, 3, 1, 1, 3, 1, 1, 1) * 2


def cell():
    rows = json.loads((HERE / 'assets/cell_certificates.json').read_text())
    words = sorted({canonical(tuple(5 if j in pp else 1 for j in range(20)))
                    for pp in combinations(range(20), 3)})
    require(len(words) == 57, 'all necklaces in the specified cell')
    require([tuple(r['word']) for r in rows] == words,
            'one and only one certificate for every necklace')
    counts = Counter()
    result = []
    for row, w in zip(rows, words):
        require(len(primitive(w)) == 20, 'original source primitive period')
        d, X = native(w)
        require(all(x.denominator == 1 and x.numerator % 2 for x in X),
                'whole native source is an odd integer orbit')
        require(min(X) > 1, 'source avoids one')
        route = row['route']
        counts[route] += 1
        if route == 'lag':
            witness = interpolate(w, row['lag'], row['r'], 3, d)
            require(witness['integer'], 'full admission of the retained lag')
            f = tuple(witness['target'])
        else:
            require(not any(r['integer'] for r in candidates(w, 3, d)),
                    'carry examples fail every eligible two-clock lag')
            cone = Cone(w)
            cs = tuple(row['carries'])
            beta = cone.solve(TARGET, cs)
            if route == 'carry':
                require(min(beta) >= 0, 'nonnegative carry certificate')
                cone.admit(TARGET, cs, beta)
            else:
                require(route == 'signed' and min(beta) < 0,
                        'the last certificate genuinely uses signed coefficients')
            witness = signed_check(w, TARGET, cs, beta)
            f = TARGET
        Y = orbit(f, 3, d)
        period = len(primitive(f))
        require(all(y.denominator == 1 and y.numerator % 2 for y in Y),
                'every target phase integral and odd')
        require(min(Y) > 1 and (period, max(Y)) < (20, max(X)),
                'nontrivial target and lower original primitive rank')
        for j in range(20):
            require(3*X[j]+d == 2**w[j]*X[(j+1) % 20], 'literal source edge')
            require(3*Y[j]+d == 2**f[j]*Y[(j+1) % 20], 'literal target edge')
        result.append(dict(word=w, forcing=d, route=route, target=f,
                           source_min=str(min(X)), source_max=str(max(X)),
                           target_min=str(min(Y)), target_max=str(max(Y)),
                           target_period=period))
    require(dict(counts) == {'lag': 42, 'carry': 14, 'signed': 1},
            'all 57 exact certificates checked')
    return dict(counts=dict(counts), rows=result)


def higher_power_lifts():
    rows = json.loads((HERE / 'assets/lap_inputs.json').read_text())
    result = []
    for index, row in enumerate(rows):
        w, f = tuple(row['word']), tuple(row['target'])
        cone = Cone(w)
        base = tuple(row['base_carries'])
        N = gcd(cone.scale, cone.D)
        require(N == row['modulus'], 'exact image modulus')
        require(val(cone.scale, 5) > val(cone.D, 5),
                'test actually needs additional inverse-denominator digits')
        if index == 0:
            H = prefixes(f)
            coefficient = pow(3, base[0], 5) * pow(2, H(-base[0]), 5) % 5
            beta0 = (Q(coefficient),) + (Q(0),)*19
            require(any(gcd(b.denominator, cone.D) > 1 for b in cone.solve(f, base)),
                    'base rows fail before the higher-digit lift')
        else:
            # The retained integer residues are recoverable from an exact row
            # witness. No cached success flag or rounded coefficient is used.
            known = cone.solve(f, tuple(row['admitted_carries']))
            require(all(gcd(b.denominator, cone.D) == 1 for b in known),
                    'retained source of the modular witness is admissible')
            beta0 = tuple(Q(modq(b, N)) for b in known)
        new, beta, data = lift(cone, f, base, beta0)
        checked = signed_check(w, f, new, beta)
        result.append(dict(image_coefficients=[int(b) for b in beta0],
                           lift=data, checked=checked))
    require([r['lift']['modulus'] for r in result] == [5, 65],
            'both the higher-digit and two-prime controls ran')
    return result


def main():
    result = dict(cell=cell(), lifts=higher_power_lifts())
    (OUT / 'certificates.json').write_text(json.dumps(result, indent=2) + '\n')
    print('complete cell', result['cell']['counts'], flush=True)


if __name__ == '__main__':
    main()
