"""Exact finite checks of the complete sparse-reset polynomial supplier.

Seven windows and two dense-past variants check all Taylor coefficients,
full translated coefficient contents, nonzero values and primitive prices.
Three Taylor ties and sixty translated-annihilator boundary rows are also
checked. Exact arithmetic uses python-flint and the retained polynomial
clock helpers. The asymptotic theorem has a separate mathematical proof.
Run from the repository root with uv run --no-sync python -O and this path.
Expected runtime: about two minutes; four GiB is ample. No private input,
network, cached success or Lean build is required.
"""
from fractions import Fraction as F
from math import comb, gcd, lcm
from pathlib import Path
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
HERE = Path(__file__).resolve().parent
POLY = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence'
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(POLY))
from flint import fmpq, fmpq_poly
from tools import Checker, evidence_parser
from util.checks import polynomial_det, perturbed_states, moment_order
from util.windows import fast_residue


def vp(n, p):
    n = abs(int(n))
    if not n:
        raise ArithmeticError('a finite valuation needs a nonzero value')
    if p == 2:
        return (n & -n).bit_length() - 1
    ans = 0
    while n % p == 0:
        ans += 1
        n //= p
    return ans


def order(c, p):
    c = F(c)
    return vp(c.numerator, p) - vp(c.denominator, p)


def evaluate(coeff, x, bits):
    out, modulus = 0, 1 << bits
    for c in reversed(coeff):
        out = (out * x + int(c)) % modulus
    return out


def primitive(coeff):
    den = lcm(*(c.denominator for c in coeff))
    vals = [int(c * den) for c in coeff]
    content = gcd(*vals)
    return [x // content for x in vals], F(content, den)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)

    def require(ok, message):
        if not checker.check(message, bool(ok)):
            raise ArithmeticError(message)

    bits = 200000
    q, alpha1, alpha2 = F(243, 64), F(512, 6561), F(128, 2187)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    try:
        root0 = fast_residue(bits, lambda i: 0)
        states = perturbed_states(100, lambda i: 0)
        windows = [(8, 4), (16, 8), (32, 16), (8, 6), (12, 9), (16, 12), (20, 15)]
        rows = []
        for M, h, dense in [(M, h, False) for M, h in windows] + [(8, 6, True), (12, 9, True)]:
            W, stats = polynomial_det(M + 1, h, states)
            rawscale = stats['raw_v2_scale'] + 13 * h * (M + h)
            val0 = vp(evaluate(W, root0, bits), 2)
            require(val0 + rawscale == moment_order(h, M), 'base offset moment order')
            exponents = []
            for k in range(h + 1):
                derivative = [comb(j, k) * W[j] for j in range(k, len(W))]
                measured = vp(evaluate(derivative, root0, bits), 2) + rawscale
                predicted = moment_order(h-k, M) + k - 6 * sum(comb(M+2*r+1, 2) for r in range(h-k, h))
                require(measured == predicted, 'every exact mixed-minor Taylor order')
                exponents.append(predicted)
            rho = exponents[0] - exponents[1]

            def epsilon(i):
                if dense and 1 <= i <= M:
                    return 1
                if i % M:
                    return 0
                k = i // M
                while k > 1 and k % 3 == 0:
                    k //= 3
                return int(k == 1)

            root = fast_residue(bits, epsilon)
            shift = sum((alpha1**k / q**comb(k+1, 2) / 4 for k in range(1, M+1) if epsilon(k)), F(0))
            modulus = 1 << bits
            shifted = (root + shift.numerator * pow(shift.denominator, -1, modulus)) % modulus
            tail = vp((root0 - shifted) % modulus, 2)
            require(tail == 27*M*M + 36*M - 2 and tail > rho, 'exact ratio-three tail and strict stability')
            require(order(shift, 3) == -8*M-5*comb(M+1, 2), 'complete past denominator')
            P = fmpq_poly(W)(fmpq_poly([fmpq(shift.numerator, shift.denominator), 1]))
            rational = [F(int(c.p), int(c.q)) for c in P]
            V, content = primitive(rational)
            value = vp(evaluate(V, root, bits), 2)
            require(vp(evaluate(W, shifted, bits), 2) == val0, 'nonzero translated binary value')
            require(len(V)-1 == h and gcd(*V) == 1, 'whole primitive polynomial and degree')
            ls = [i // 3 for i in range(h)]
            B = 5*(M+h-1)*sum(ls)-F(15, 2)*sum(x*x for x in ls)-8*h*(M+h-1)-5*sum(ls)
            measured3 = stats['raw_v3_content']-8*h*(M+h-1)+order(content, 3)
            require(measured3 >= B, 'all translated coefficients obey the ternary bound')
            A = sum(comb(M+2*i+1, 2) for i in range(h))
            require(B-5*A < 0, 'direction of the rational logarithm bound')
            lower = F(moment_order(h, M)+6*A)+F(8, 5)*(B-5*A)-5*h-h*(h-1).bit_length()
            margin = value-sum(abs(c) for c in V).bit_length()
            require(margin+1 >= lower, 'entire primitive price satisfies the proved lower bound')
            if (M, h) in [(8, 4), (16, 8), (32, 16)] and not dense:
                tied = vp(evaluate(W, root0-(1 << rho), bits), 2)+rawscale
                require(tied > moment_order(h, M), 'binary tie cancels the two least terms')
            rows.append(dict(M=M, h=h, dense_past=dense, taylor_orders=exponents,
                             tail=tail, rho=rho, translated_nu3=measured3,
                             content_lower=str(B), primitive_margin=margin, lower=str(lower)))
            print('WINDOW', M, h, 'dense' if dense else 'single', margin, flush=True)

        values = [fmpq_poly([0, 2])]
        for n in range(1, 25):
            forcing = 4*alpha1**n-3*alpha2**n
            values.append(values[-1]*fmpq(q.numerator, q.denominator)**n
                          + fmpq(forcing.numerator, forcing.denominator))
        count = 0
        for M in range(1, 7):
            shift = sum((alpha1**k/q**comb(k+1, 2)/4 for k in range(1, M+1)), F(0))
            translation = fmpq_poly([fmpq(shift.numerator, shift.denominator), 1])
            for L in range(5):
                op = fmpq_poly([1])
                for ell in range(L):
                    for alpha in (alpha1, alpha2):
                        beta = alpha*q**ell
                        op *= fmpq_poly([1, -fmpq(beta.numerator, beta.denominator)])
                for n in (3*L+M, 3*L+M+1):
                    transformed = sum((op[t]*values[n-t](translation) for t in range(len(op))), fmpq_poly())
                    measured = min(order(F(int(c.p), int(c.q)), 3) for c in transformed if c)
                    require(measured >= 5*L*n-F(15, 2)*L*L-8*n-5*L,
                            'translated row bound at the complete past threshold')
                    count += 1
        require(count == 60 and len(rows) == 9, 'declared boundary and polynomial domain')
        (output / 'checks.json').write_text(json.dumps(rows, indent=2) + '\n')
    except Exception as exc:
        checker.check('complete declared domain', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
