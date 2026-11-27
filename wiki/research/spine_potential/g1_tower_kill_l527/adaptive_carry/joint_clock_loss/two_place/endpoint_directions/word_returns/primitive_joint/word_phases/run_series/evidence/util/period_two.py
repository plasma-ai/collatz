"""Exact algebra and parameter checks for the two-phase published application.

The program checks the application, not Rochev's published theorem itself.
"""
from checks import OUT, ROOT, require
from fractions import Fraction as F
from pathlib import Path
import json, sys
from hankel_pade import coeffs

def main():
    u = F(2, 3)
    rows = []
    for a, b, D in ((3, 4, 3), (3, 3, 1), (5, 9, 2), (20, 3, 7), (1, 1, 1)):
        runs = [(a if l % 2 == 0 else b) + D * (l // 2) for l in range(60)]
        c, sig = coeffs(runs)
        Q = u ** (-2 * D)
        z0 = 4 * u ** (a + b + D)
        z1 = 4 * u ** (a + b + 2 * D)
        C0 = u ** a
        C1 = 2 * u ** (a + b)
        for t in range(30):
            require(c[2 * t] == C0 * z0 ** t * Q ** (-t * (t - 1) // 2), 'period_two: c[2 * t] == C0 * z0 ** t * Q ** (-t * (t - 1) // 2)')
            require(c[2 * t + 1] == C1 * z1 ** t * Q ** (-t * (t - 1) // 2), 'period_two: c[2 * t + 1] == C1 * z1 ** t * Q ** (-t * (t - 1) // 2)')
        require(z1 / z0 == u ** D, 'period_two: z1 / z0 == u ** D')
        require(all((z1 / z0 != Q ** k for k in range(-10, 11))), 'period_two: all((z1 / z0 != Q ** k for k in range(-10, 11)))')
        rows.append({'a': a, 'b': b, 'D': D, 'terms_checked': 60, 'Q': str(Q), 'z0': str(z0), 'z1': str(z1), 'c0': str(C0), 'c1': str(C1)})
    alpha = F(5, 24)
    beta = F(7, 54)
    threshold_lower = (F(2, 3) + alpha) / (F(2, 3) - beta)
    gamma_upper = beta + F(7, 324) + F(1, 96)
    threshold_upper = (F(2, 3) + alpha) / (F(2, 3) - gamma_upper)
    require(threshold_lower == F(189, 116) > F(8, 5), 'period_two: threshold_lower == F(189, 116) > F(8, 5)')
    require(3 ** 5 < 2 ** 8, 'period_two: 3 ** 5 < 2 ** 8')
    require(gamma_upper < F(11, 48) and threshold_upper < 2, 'period_two: gamma_upper < F(11, 48) and threshold_upper < 2')
    require(5 > 2 ** 2, 'period_two: 5 > 2 ** 2')
    out = {'collapse_checks': rows, 'threshold_lower': str(threshold_lower), 'threshold_upper': str(threshold_upper), 'published_theorem_proof_checked': False}
    print(json.dumps(out, indent=1))
    (OUT / 'period_two.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
