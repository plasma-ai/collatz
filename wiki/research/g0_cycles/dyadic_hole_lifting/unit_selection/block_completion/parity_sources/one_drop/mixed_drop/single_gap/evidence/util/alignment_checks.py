from bootstrap import OUTPUT

"""Mixed-local aligned identity and native-cycle controls."""
from pathlib import Path
import json
import sys
import gmpy2 as g
import wrap_polynomials as press_poly
import gap_source as sgr

def main():
    rows = []
    for seed in (10, 27, 2473):
        word, _ = sgr.mixed_word(seed)
        src = sgr.literal(word)
        K = src['K']
        Q = g.mpz(1) << word[-1]
        t = g.mpz(1) << word[K - 2]
        T = {0: t, K - 2: g.mpz(3), K - 1: -(t + 3)}
        R = [g.mpq(9), g.mpq(-9, t)]
        C = [g.mpq(t + 3), g.mpq(-(t + 3), t)]
        press_poly.observe(src, T, R, C, K - 2, Q, ['aligned identity, not asserted original'])
        value = sum((c * src['n'][i] for i, c in T.items()))
        if not value == (t - Q) * src['n'][0]:
            raise ArithmeticError('exact obligation at source line 24')
        rows.append(dict(seed=seed, coefficients={str(i): str(c) for i, c in T.items()}, formula='T=(2^e_(K-2)-Q)*x0', verified=True))
    controls = []
    for q, c, states in ((3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]), (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])):
        exponents = []
        P, B, F = (g.mpz(1), g.mpz(0), 0)
        for x, y in zip(states, states[1:] + states[:1]):
            n = q * x + c
            odd, e = g.remove(g.mpz(n), 2)
            if not odd == y:
                raise ArithmeticError('exact obligation at source line 35')
            exponents.append(int(e))
            P *= q
            B = q * B + c * (g.mpz(1) << F)
            F += int(e)
        if not ((g.mpz(1) << F) - P) * states[0] == B:
            raise ArithmeticError('exact obligation at source line 38')
        controls.append(dict(q=q, c=c, states=states, exponents=exponents, full_cycle_fixed_point_identity=True))
    out = dict(aligned=rows, counts=dict(press_poly.stats), controls=controls)
    (OUTPUT / 'alignment.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)
