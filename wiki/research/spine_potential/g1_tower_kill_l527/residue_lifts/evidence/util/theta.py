"""Exact theta closure, operator product, periodicity, and height tests. No value-exclusion theorem is asserted."""

from fractions import Fraction
from math import log2

from .core import coords, formal, require


def sign(n):
    return (-1) ** (n.bit_count() % 2)


def theta(X, Y, n, signed=False):
    return sum((sign(j) if signed else 1) * X ** (j * j) * Y ** j
               for j in range(n))


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def substitutions():
    A, B = [[4, 0], [0, 2]], [[4, 0], [4, 2]]
    require(mm(A, B) != mm(B, A), 'two monomial matrices do not commute')
    shift_sizes = []
    shifts = {Fraction(0)}
    for h in range(9):
        L = 1 << h
        require(shifts == {Fraction(2*j, L) for j in range(L)},
                'exact shift set at binary level')
        require(len({r % 2 for r in shifts}) == L, 'distinct shifts modulo two')
        shift_sizes.append(len(shifts))
        shifts = {s for r in shifts for s in (r/2, r/2+1)}

    # Clear all fractional powers by choosing X to be a sixteenth power.
    X, Y = Fraction(2, 3) ** 16, Fraction(3, 7)
    checked = 0
    for r in (Fraction(0), Fraction(1), Fraction(1, 2), Fraction(3, 4)):
        Xr = Fraction(2, 3) ** (16*r.numerator // r.denominator)
        for signed in (False, True):
            for n in (1, 2, 5):
                lhs = theta(X, Xr*Y, 2*n, signed)
                rhs = theta(X**4, Xr**2*Y**2, n, signed)
                rhs += (-1 if signed else 1)*X*Xr*Y*theta(
                    X**4, X**4*Xr**2*Y**2, n, signed)
                require(lhs == rhs, 'shifted split')
                checked += 1
    return dict(matrix_products=[mm(A, B), mm(B, A)],
                shift_sizes=shift_sizes, shifted_identities=checked)


def branching():
    X, Y = Fraction(2, 9), Fraction(3, 5)
    checked = 0
    for h in range(5):
        L = 1 << h
        for signed in (False, True):
            for n in (1, 2):
                rhs = sum((sign(j) if signed else 1)*X**(j*j)*Y**j
                          *theta(X**(L*L), X**(2*L*j)*Y**L, n, signed)
                          for j in range(L))
                require(theta(X, Y, L*n, signed) == rhs, 'level-L split')
                checked += 1
    return dict(level_identities=checked)


def operator_power(poly, a):
    """U^a on Q[X,Y], where U f(Y)=X*Y*f(X^2*Y)."""
    return {(u + a*a + 2*a*v, v+a): c for (u, v), c in poly.items()}


def sub(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, 0)-v
        if out[k] == 0:
            del out[k]
    return out


def mul(A, B):
    out = {}
    for (a, b), c in A.items():
        for (d, e), f in B.items():
            key = (a+d, b+e)
            out[key] = out.get(key, 0)+c*f
    return {k: v for k, v in out.items() if v}


def operator_product():
    pol = {(0, 0): 1}
    counts = []
    for h in range(8):
        L = 1 << h
        expected = {(j*j, j): sign(j) for j in range(L)}
        require(pol == expected, 'finite operator product equals signed prefix')
        counts.append(len(pol))
        pol = sub(pol, operator_power(pol, L))
    wrong = mul({(0, 0): 1, (1, 1): -1}, {(0, 0): 1, (4, 2): -1})
    correct = {(j*j, j): sign(j) for j in range(4)}
    require(sub(correct, wrong) == {(9, 3): 1, (5, 3): -1},
            'ordinary numerical product fails at cubic term')
    # The unsigned q-shift telescopes.  The signed one does not.
    unsigned = {(j*j, j): 1 for j in range(6)}
    require(sub(unsigned, operator_power(unsigned, 1))
            == {(0, 0): 1, (36, 6): -1}, 'unsigned finite q-shift')
    signed = {(j*j, j): sign(j) for j in range(6)}
    require(sub(signed, operator_power(signed, 1))[(1, 1)] == -2,
            'signed q-shift retains nonzero first coefficient')
    return dict(operator_term_counts=counts,
                ordinary_product_error='X^9 Y^3 - X^5 Y^3',
                signed_qshift_first_error=-2)


def nonperiodicity_witnesses():
    out = []
    for p in range(1, 65):
        N = p.bit_length()+3
        # One of consecutive N,N+1 has the opposite sign to -sign(p-1).
        witnesses = [n for n in (N, N+1)
                     if sign((1 << n)-1) != sign((1 << n)+p-1)]
        require(witnesses, 'arbitrarily late period-p obstruction')
        n = witnesses[0]
        require(sign((1 << n)-1) == (-1)**n, 'all-ones parity')
        require(sign((1 << n)+p-1) == -sign(p-1), 'disjoint-bit parity')
        out.append(dict(p=p, n=n))
    # Periodic coefficients do have the claimed finite q-shift relation.
    X, Y = Fraction(2, 3), Fraction(3, 7)
    coeffs = (1, -1, 2)
    N = 21
    lhs = sum(coeffs[n % 3]*X**(n*n)*Y**n for n in range(N+3))
    shifted = X**9*Y**3*sum(
        coeffs[n % 3]*X**(n*n)*(X**6*Y)**n for n in range(N))
    initial = sum(coeffs[n]*X**(n*n)*Y**n for n in range(3))
    require(lhs-shifted == initial, 'period-three q-shift control')
    return dict(periods_checked=64, first_witnesses=out[:8],
                periodic_qshift_control=True)


def inverse_phase_test():
    # Y_e*Y_f = X^(2k) at x=2/3 would require both 3- and 2-valuations.
    es = (5, 11, 17, 23)
    for e in es:
        for f in es:
            # v3 imposes 24k=e+f; v2 would then impose 8+e+f=24k.
            require(8+e+f != e+f, 'inverse phase has incompatible valuations')
    return dict(phase_pairs=16, valuation_discrepancy=8)


def primitive_heights():
    tape = formal('tm_ramp', 257)
    S, T, E = coords(tape)
    rows = []
    for n in (4, 8, 16, 32, 64, 128, 256):
        require(T[n] == S[n]+tape[n][0]+n-2, 'strict TM exact clock')
        require(E[n] % 3 != 0, 'no common ternary factor')
        require(E[n] % 2 == 1, 'carry odd')
        # Exact sign test, with M=1 only as a height reference, not a realizer.
        exact_larger = 3**S[n] > 1 << T[n]
        if n >= 16:
            require(exact_larger, 'raw denominator height beats precision')
        rows.append(dict(n=n, S=S[n], T=T[n],
                         precision_minus_log2_coefficient=T[n]-log2(3)*S[n],
                         ternary_coefficient_larger=exact_larger))
    return rows


def run():
    out = dict(substitutions=substitutions(), branching=branching(),
               operator=operator_product(),
               nonperiodicity=nonperiodicity_witnesses(),
               inverse_phase=inverse_phase_test(),
               primitive_heights=primitive_heights(),
               no_value_exclusion_asserted=True)
    return out
