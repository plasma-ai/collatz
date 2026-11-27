"""Open-block phase norm: preserve the actual endpoint seam exactly."""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_poly
from local_lifts import source, core
from algebra import F_of_word
from paths import OUTPUT, ASSETS
HERE = OUTPUT
sys.set_int_max_str_digits(100000)

def monomial_add(poly, exponent, coeff, k):
    q, r = divmod(exponent, k)
    poly[r] = poly.get(r, F(0)) + coeff * F(2) ** q
    if poly[r] == 0:
        del poly[r]

def norm(poly, k):
    den = math.lcm(*(v.denominator for v in poly.values()))
    vec = [int(poly.get(j, 0) * den) for j in range(k)]
    mod = fmpz_poly([-2] + [0] * (k - 1) + [1])
    return F(int(mod.resultant(fmpz_poly(vec))), den ** k)

def snorm(value, mu):
    if not value:
        return F(0)
    return F(core(value.numerator, (2, mu))[0], core(value.denominator, (2, mu))[0])

def block(word, start, k, mu=3, c=1):
    n, bits, D = source(word, mu, c)
    xs = [F(x, D) for x, bit in zip(n, bits) if bit]
    K = len(word)
    window = [word[(start + j) % K] for j in range(k)]
    a = sum(window)
    if not math.gcd(a, k) == 1:
        raise AssertionError('Failed exact obligation: math.gcd(a, k) == 1')
    b, root, end = (0, xs[start % K], xs[(start + k) % K])
    G = {}
    for j, e in enumerate(window):
        monomial_add(G, k * b - a * j, xs[(start + j) % K], k)
        b += e
    Fb = F_of_word(window, k)
    Z = {j: c * v for j, v in Fb.items()}
    monomial_add(Z, a, root - end, k)
    lhs = {}
    for j, v in G.items():
        monomial_add(lhs, j + a, v, k)
        monomial_add(lhs, j, -mu * v, k)
    if not lhs == Z:
        raise AssertionError('Failed exact obligation: lhs == Z')
    ng, nz, nf = (norm(G, k), norm(Z, k), norm(Fb, k))
    db = 2 ** a - mu ** k
    if not abs(nz) == abs(db * ng):
        raise AssertionError('Failed exact obligation: abs(nz) == abs(db * ng)')
    q = math.lcm(*(x.denominator for x in xs))
    cleared = ng * q ** k
    if not core(cleared.denominator, (2, mu))[0] == 1:
        raise AssertionError('Failed exact obligation: core(cleared.denominator, (2, mu))[0] == 1')
    if cleared:
        if not snorm(cleared, mu) >= 1:
            raise AssertionError('Failed exact obligation: snorm(cleared, mu) >= 1')
    return {'start_odd': start, 'k': k, 'a': a, 'word': window, 'mu': mu, 'c': c, 'source_minimum': str(min(xs)), 'endpoint_difference': str(root - end), 'block_D': str(db), 'naive_closed_norm': str(snorm(nf, mu) / abs(db)), 'actual_norm': str(snorm(ng, mu)), 'log2_actual_norm': math.log2(snorm(ng, mu).numerator) - math.log2(snorm(ng, mu).denominator) if ng else None, 'naive_strict': 0 < snorm(nf, mu) < abs(db), 'actual_strict': 0 < snorm(ng, mu) < 1, 'source_conductor_bits': q.bit_length(), 'clearing_degree': k, 'nonzero': bool(ng), 'literal_clearing_floor': True}

def main():
    data = json.loads((ASSETS / 'profiles.json').read_text())
    w = next((r['word'] for r in data if r['K'] == 306))
    starts = [i for i in range(len(w)) if sum((w[(i + j) % len(w)] for j in range(41))) == 65]
    chosen = [starts[0], next((i for i in starts if i >= starts[0] + 41))]
    results = [block(w, s, 41) for s in chosen]
    controls = []
    for name, word, mu, c in [('3x-1 through 5', [1, 2], 3, -1), ('3x-1 through 17', [1, 1, 1, 2, 1, 1, 4], 3, -1), ('negative 3x+1', [1, 1, 1, 2, 1, 1, 4], 3, 1), ('5x+1 through 13', [1, 1, 5], 5, 1), ('5x+1 through 17', [1, 3, 3], 5, 1), ('19/5 offset clearing', [1, 1, 3], 3, 5), ('5/7 offset clearing', [1, 3], 3, 7)]:
        for s in range(len(word)):
            k = min(2, len(word) - 1)
            while math.gcd(sum((word[(s + j) % len(word)] for j in range(k))), k) != 1:
                k -= 1
            rec = block(word, s, k, mu, c)
            rec['name'] = name
            if not not rec['actual_strict']:
                raise AssertionError("Failed exact obligation: not rec['actual_strict']")
            controls.append(rec)
    report = {'declared_source': 'retained 485/306 depth-one full-norm failure', 'windows': results, 'controls': controls}
    (HERE / 'blocks.json').write_text(json.dumps(report, indent=2))
    for row in results + controls:
        print({key: value for key, value in row.items() if key not in ['word', 'endpoint_difference', 'source_minimum', 'actual_norm']})
if __name__ == '__main__':
    main()
