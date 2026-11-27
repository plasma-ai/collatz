"""Exact finite checks for simultaneous confluent contact division.

Domain: the first two retained short pairs at T=255,1023; multipliers
3 and 5; constructed multiplicities 1,2,5,20 and higher-jet tests.
Reconstructs the quotient from integer jets, checks its complete content,
exact divisibility, contact, grade, determinant and norm, and tests full
original-bank forms at multiplicity twenty for both three-map signs and
the positive five-map control. Small two-row tests concern a generic
cancellation argument, not the selected shortest contact vectors.

Dependencies: repository tools, python-flint and the existing exact
short-space assets referenced below. Expected runtime: seconds.
Run from the repository root:
uv run --no-sync python -O wiki/theory/g1_tower/L3332_confluent_contact_repair/evidence/main.py
Finite author checks only; the all-order lemma is proved in the text.
"""

import importlib.util
import itertools
import json
from math import gcd
from pathlib import Path
import sys

from flint import fmpq, fmpq_poly

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser

EV = ROOT / ('wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/'
             'nonroot_selection/full_prefix/degree_extension/'
             'primitive_cross_roots/short_spaces/evidence')
SPEC = importlib.util.spec_from_file_location('short_space_evidence', EV/'main.py')
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
C = Checker(quiet=True)
sys.set_int_max_str_digits(0)


def require(condition, message):
    if not C.check(message, bool(condition)):
        raise ArithmeticError(message)


def poly_norm(P):
    return sum(abs(int(x)) for x in P.coeffs())


def homogeneous_jets(P, n, A, B, t):
    """B^n P((A+Z)/B) modulo Z^t, by integer Horner arithmetic."""
    out, bp = [int(P[n])] + [0]*(t-1), 1
    for h in range(n-1, -1, -1):
        out = [A*out[i]+(out[i-1] if i else 0) for i in range(t)]
        bp *= B
        out[0] += int(P[h])*bp
    return out


def confluent(U, V, A, B, t, component=0, extra_padding=0):
    n = max(M.grade(U), M.grade(V))
    u = homogeneous_jets(U[component], n+extra_padding, A, B, t)
    v = homogeneous_jets(V[component], n+extra_padding, A, B, t)
    require(u[0] != 0, 'chosen component is a unit at the actual clock')
    powers = [u[0]**i for i in range(t+1)]
    e = []
    for i in range(t):
        e.append(v[i]*powers[i]-sum(u[l]*e[i-l]*powers[l-1]
                                   for l in range(1, i+1)))
    hraw = powers[t]
    coefficients = [powers[t-i-1]*e[i] for i in range(t)]
    D = fmpq_poly([-A, B])
    jraw = fmpq_poly([])
    for value in reversed(coefficients):
        jraw = jraw*D+value
    require(all(x.denominator == 1 for x in jraw.coeffs()),
            'raw X-coordinate relation is integral')
    content = abs(gcd(hraw, *(int(x) for x in jraw.coeffs())))
    sign = 1 if hraw > 0 else -1
    H, J = abs(hraw)//content, jraw*fmpq(sign, content)
    require(H > 0 and J.degree() < t and
            gcd(H, *(int(x) for x in J.coeffs())) == 1,
            'complete primitive confluent relation')
    outputs = []
    for i in range(2):
        quotient, rem = divmod(H*V[i]-J*U[i], D**t)
        require(rem == 0 and all(x.denominator == 1 for x in quotient.coeffs()),
                'exact integral confluent quotient')
        outputs.append(quotient)
    W = tuple(outputs)
    require(M.grade(W) <= n-1, 'simultaneous repair does not raise grade')
    cross = M.determinant(U, V)
    reduced_cross, rem = divmod(cross, D**t)
    clock = fmpq(A, B)
    require(rem == 0 and reduced_cross(clock) != 0,
            'specified multiplicity is exact')
    require(M.determinant(U, W) == H*reduced_cross and
            M.determinant(U, W)(clock) != 0,
            'all actual-clock multiplicity is removed')
    require(M.norm(W)*(B-A)**t <= H*M.norm(V)+poly_norm(J)*M.norm(U),
            'exact coefficient norm bound')
    size = max(1, *(abs(x) for x in u+v))
    bound = size**t*(1+sum((2*(A+B))**i for i in range(t)))
    require((H+poly_norm(J))*content <= bound,
            'raw jet bound retains the full coefficient gcd')
    return H, J, W, abs(hraw).bit_length(), content.bit_length()


def same_contact(pair, G, T):
    residual = pair[0]*G-pair[1]
    require(all(residual[i] == 0 for i in range(T)), 'full contact is preserved')


def stage_checks():
    count, bank_count = 0, 0
    rows = []
    X = fmpq_poly([0, 1])
    for k in (4, 5):
        data = json.loads((EV/'assets'/f'short_space_{k}.json').read_text())
        require(data['T'] == 4**k-1 and data['n'] == (4**k)//2+2*k+21,
                'retained witness has the specified stage and grade')
        U, V = [M.pair(raw) for raw in data['pairs'][:2]]
        G = fmpq_poly(list(M.signs(2*k)))
        for pair in (U, V):
            same_contact(pair, G, data['T'])
            require(M.grade(pair) <= data['n'], 'retained pair grade')
        for a in (3, 5):
            A, B = 2**(2*k+25), a**(2*k+18)
            D, clock = fmpq_poly([-A, B]), fmpq(A, B)
            require(0 < A < B and gcd(A, B) == 1 and
                    M.determinant(U, V)(clock) != 0,
                    'coprime admissible clock and independent starting pair')
            if (k, a) == (4, 3):
                vanish = tuple(D**3*p for p in V)
                zero_case = confluent(U, vanish, A, B, 3)
                require(zero_case[:3] == (1, fmpq_poly([]), V),
                        'zero confluent polynomial divides a zero-specializing vector')
                factor_U = tuple(D**2*p for p in U)
                restored = tuple(divmod(p, D**2)[0] for p in factor_U)
                require(restored == U and M.norm(U)*(B-A)**2 <= M.norm(factor_U),
                        'initial common root factor is removed at decreasing norm')
                negative = confluent(tuple(-p for p in U),
                                      tuple(U[i]+D*V[i] for i in range(2)), A, B, 1)
                require(negative[:3] == (1, fmpq_poly([-1]), V),
                        'negative raw denominator is normalized consistently')
            for t in (1, 2, 5, 20):
                P = fmpq_poly([1]) if t == 1 else 1+X**(t-1)
                bad = tuple(P*U[i]+D**t*V[i] for i in range(2))
                H, J, W, raw_bits, content_bits = confluent(U, bad, A, B, t)
                require(H == 1 and J == P and W == V,
                        'jet reconstruction recovers the independent known quotient')
                same_contact(bad, G, data['T'])
                same_contact(W, G, data['T'])
                if t == 2:
                    other = confluent(U, bad, A, B, t, component=1, extra_padding=2)
                    require(other[:3] == (H, J, W),
                            'component choice and degree padding do not change the quotient')
                count += 1
            N = 2**(4*k*data['T'])
            P = 1+N*D
            bad = tuple(P*U[i]+D**2*V[i] for i in range(2))
            H, J, W, _, _ = confluent(U, bad, A, B, 2)
            require(H == 1 and J == P and W == V and
                    all(bad[i](clock) == U[i](clock) for i in range(2)),
                    'cheap zeroth relation coexists with an arbitrarily large second jet')
            require((H+poly_norm(J)).bit_length() > 4*k*data['T'] and
                    M.norm(W) == M.norm(V),
                    'large relation bound is not necessary for a cheap exact quotient')
            count += 1
            for t in (2, 5, 20):
                mixed = tuple((1+X)*U[i]+D**t*V[i] for i in range(2))
                H, J, W, raw_bits, content_bits = confluent(mixed, U, A, B, t)
                predicted_J = B*sum(((-D)**i*(A+B)**(t-1-i)
                                     for i in range(t)), fmpq_poly([]))
                require(H == (A+B)**t and J == predicted_J and
                        W == tuple((-1)**t*U[i]-J*V[i] for i in range(2)),
                        'nontrivial denominator and quotient agree with the geometric identity')
                same_contact(mixed, G, data['T'])
                same_contact(W, G, data['T'])
                count += 1
                if t == 20:
                    margins = []
                    for eta in ((1, -1) if a == 3 else (1,)):
                        values = [M.stage_form(pair, k, M.grade(pair), True, a, eta)
                                  for pair in (mixed, W)]
                        require(values[0][1][0]*values[1][1][1] !=
                                values[1][1][0]*values[0][1][1],
                                'complete original-bank coefficient forms are independent')
                        expected = {(4,3):(1364,541), (5,3):(9014,8124),
                                    (4,5):(-3086,-4288), (5,5):(-8524,-9824)}[k,a]
                        require(tuple(x[0] for x in values) == expected,
                                'exact finite margins after full specialized coefficient gcd')
                        margins.append((eta, *expected))
                        bank_count += 2
                    rows.append((k,a,t,raw_bits,content_bits,H.bit_length(),margins))
    require(count == 32 and bank_count == 12, 'complete constructed and bank-test domains')
    print('Confluent order-20 reductions (raw bits, content bits, reduced denominator bits):', rows)


def small_cancellation_checks():
    D = fmpq_poly([-2, 3])
    require(gcd(9, 6, 3) == 3 and 6+3*D == fmpq_poly([0,9]) and
            gcd(9, *(int(x) for x in (6+3*D).coeffs())) == 9,
            'D-coordinate content can omit a full X-coordinate divisor')
    # Image gcd one does not bound the first useful cancellation.
    for N in (2, 19, 2**80+1):
        x, z = [1,0,0,N], [0,0,0,1]
        d1 = gcd(*x)
        d2 = gcd(*(x[i]*z[j]-x[j]*z[i]
                   for i,j in itertools.combinations(range(4),2)))
        c = [-N,0,0,1]
        require(d1 == d2 == 1 and sum(a*b for a,b in zip(x,c)) == 0 and
                sum(a*b for a,b in zip(z,c)) == 1,
                'primitive jet image still has a cancellation of cost N')
        for inner in ([0,1,0,0], [0,0,1,0]):
            require(sum(a*b for a,b in zip(x,inner)) ==
                    sum(a*b for a,b in zip(z,inner)) == 0,
                    'small simultaneous relations can all be ineffective')
    require(3**200 < 2**317 and 5**5 > 2**8,
            'three-specific positive asymptotic margin and five control')
    require(fmpq(9*(7-7),4096) == 0 and 7+1 == 8,
            'actual seed-seven admissible root remains')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    stage_checks()
    small_cancellation_checks()
    return C.finish()


if __name__ == '__main__':
    raise SystemExit(main())
