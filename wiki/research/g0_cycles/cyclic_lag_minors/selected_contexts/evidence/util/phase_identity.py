"""Check P6 through all actual-label coefficients, not only its resultant."""
import json
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source
from boundary_filters import multiply, poly_of_defect
HERE = OUTPUT

def check(a, k, word, mu=3, c=1):
    n, bits, d = source(word, mu, c)
    require((1 << a) - mu ** k == d > 0, '(1 << a) - mu ** k == d > 0')
    odd = [j for j, e in enumerate(bits) if e]
    B = 0
    defect = set()
    G = [0] * k
    for t, e in enumerate(word):
        depth = a * t // k - B
        require(depth in (0, 1), 'depth in (0, 1)')
        if depth:
            defect.add(a * t % k)
        ell = (a * t + k - 1) // k
        exponent = B - ell + 2
        require(exponent >= 0, 'exponent >= 0')
        G[-a * t % k] = n[odd[t]] * (1 << exponent)
        B += e
    P = poly_of_defect(k, defect)
    b = max(defect)
    op = [0] * k
    op[0] = -mu
    op[a % k] += 1 << a // k
    product = multiply(G, op, k)
    product = multiply(product, [-1, 1], k)
    monomial = [0] * k
    monomial[b] = 2
    product = multiply(product, monomial, k)
    require(product == [4 * d * c * v for v in P], 'product == [4 * d * c * v for v in P]')
    return {'A': a, 'K': k, 'mu': mu, 'c': c, 'all_K_actual_coefficients': True, 'label_coefficient_common_clearing': '4D', 'identity': 'cP=2 theta^b(theta-1)(theta^A-mu)G'}

def main():
    data = json.loads((HERE / 'boundary_filters.json').read_text())
    out = [check(r['A'], r['K'], r['word']) for r in data]
    out.append(check(7, 3, [1, 3, 3], 5, 1))
    (HERE / 'phase_identity.json').write_text(json.dumps(out, indent=2))
    print('Complete actual-label power-basis identities passed:', len(out))
if __name__ == '__main__':
    main()
