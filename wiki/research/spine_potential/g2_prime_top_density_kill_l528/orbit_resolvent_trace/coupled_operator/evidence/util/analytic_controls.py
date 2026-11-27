"""Exact finite pair controls and numerical contour/endpoint examples.

Called by the evidence entry point; no cached outputs are read or written.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
import random

import mpmath as mp


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


@dataclass(frozen=True)
class CQ:
    re: Q = Q(0)
    im: Q = Q(0)

    def __add__(self, other):
        if not isinstance(other, CQ):
            other = CQ(Q(other))
        return CQ(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return CQ(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if not isinstance(other, CQ):
            other = CQ(Q(other))
        return CQ(self.re * other.re - self.im * other.im,
                  self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def conjugate(self):
        return CQ(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im


def orbit(n, a, c, length):
    values = [n]
    for _ in range(length):
        x = values[-1]
        values.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return values


def kernel(x, y, q):
    difference = abs(x - y)
    if not difference:
        return Q(0)
    depth = (difference & -difference).bit_length() - 1
    return q ** depth


def finite_pair(values, s, length):
    q = s.norm2()
    powers = [CQ(Q(1))]
    for _ in range(length):
        powers.append(powers[-1] * s)
    parity = [1 - 2 * (x % 2) for x in values]
    A = sum((parity[t] * powers[t] for t in range(length)), CQ())
    Z = sum(powers[:length], CQ())
    D = sum((powers[t] * powers[u].conjugate()
             * kernel(values[t + 1], values[u + 1], q)
             for t in range(length) if parity[t] == 1
             for u in range(length) if parity[u] == -1), CQ())
    R = sum((powers[t] * kernel(values[t], values[0], q)
             for t in range(1, length)), CQ())
    V = sum((powers[length] * powers[t].conjugate()
             * kernel(values[length], values[t], q)
             for t in range(1, length)), CQ())
    lhs = A.norm2() + 4 * q * D.re + 4 * R.re
    rhs = Z.norm2() + 4 * V.re
    require(lhs == rhs, (values[:length + 1], s, length, lhs, rhs))
    return {"n": values[0], "N": length,
            "terminal_nonzero": bool(V.re),
            "omitted_terminal_residual": str(lhs - Z.norm2())}


def parity_residue(bits, a=3, c=1):
    residue = 0
    for t, bit in enumerate(bits):
        current = orbit(residue, a, c, t)[-1]
        if current % 2 != bit:
            residue += 1 << t
        require(orbit(residue, a, c, t)[-1] % 2 == bit,
                "parity residue lift")
    return residue


def relaxed_values(bits, n=3, a=3, c=1):
    h = Q(n)
    out = [h]
    for bit in bits:
        h = h / 2 if not bit else (a * h + c) / 2
        out.append(h)
    return out


def contour_atom(x, a, c):
    gamma = mp.mpf(c) / (a - 1)
    X = mp.mpf(x) + gamma
    period = 2 * mp.pi
    tau = mp.exp(-2j * mp.pi * gamma)
    # Substitution t=X*z makes the radial quadrature well conditioned.
    K = mp.quad(lambda t: (mp.exp(-t) - mp.exp(-a*t))
                / (t + 1j*period*X), [0, 1, mp.inf])
    # Independent imaginary-axis integral, split at oscillation scales.
    subdivisions = max(16, int(mp.ceil(2 * a * X)))
    def integrand(y):
        if y == 0:
            return 1j * (a - 1) * X
        return (mp.exp(-1j*X*y) - mp.exp(-1j*a*X*y)) / y
    edges = [period * j / subdivisions for j in range(subdivisions + 1)]
    V = mp.quad(integrand, edges)
    residual = V - (mp.log(a) - tau*K)
    require(abs(residual) < mp.mpf('1e-35'), (x, a, c, residual))
    bound = (1 - mp.mpf(1)/a) / (period*X)
    require(abs(K) <= bound * (1 + mp.mpf('1e-35')), "contour bound")
    return {"x": x, "a": a, "c": c,
            "residual": float(abs(residual)), "correction": float(abs(K)),
            "bound": float(bound)}


def relaxed_contour_atom():
    """The exact common phase fails, but the O(1/X) estimate survives."""
    X = mp.mpf(13)
    a = 3
    period = 2*mp.pi
    top = mp.quad(lambda t: (mp.exp(-2j*mp.pi*X)*mp.exp(-t)
                            - mp.exp(-2j*mp.pi*a*X)*mp.exp(-a*t))
                  / (t + 1j*period*X), [0, 1, mp.inf])
    def integrand(y):
        if y == 0:
            return 1j*(a-1)*X
        return (mp.exp(-1j*X*y)-mp.exp(-1j*a*X*y))/y
    edges = [period*j/160 for j in range(161)]
    V = mp.quad(integrand, edges)
    require(abs(V - (mp.log(a)-top)) < mp.mpf('1e-35'), 'relaxed contour identity')
    bound = (1+mp.mpf(1)/a)/(period*X)
    require(abs(top) <= bound, 'relaxed contour estimate')
    return {'X': str(X), 'correction': float(abs(top)), 'bound': float(bound),
            'residual': float(abs(V-(mp.log(a)-top)))}


def scale_kernel(X, Y, a=3):
    return mp.log(1 + (a-1)**2 * X*Y / (a*(X+Y)**2))


def zero_mass_polynomial(L):
    # f_L(u) = L^-1 sum (u^(2^j) - u^(2^j+1)).
    # f_L(1)=0, f_L(-1)=2. Its gauged parity transform is a
    # positive average of 2L exponentials, each with half-integer exponent.
    exponents = [mp.mpf(2**j) + shift for j in range(1, L+1)
                 for shift in [mp.mpf('0.5'), mp.mpf('1.5')]]
    energy = sum(scale_kernel(X, Y) for X in exponents for Y in exponents)/L**2
    energy2 = sum(scale_kernel(X, Y, 2) for X in exponents for Y in exponents)/L**2
    return {"L": L, "mass_at_1": 0, "parity_at_minus1": 2,
            "radial_energy": float(energy), "L_times_energy": float(L*energy),
            "dyadic_energy": float(energy2),
            "L_times_combined_energy": float(L*(energy+energy2))}


def run_checks():
    mp.mp.dps = 45
    results = {}
    lengths = [1, 2, 3, 5, 9, 17]
    parameters = [CQ(Q(1, 2)), CQ(Q(2, 5), Q(1, 3)), CQ(Q(-3, 5), Q(1, 5))]
    cases = [(1, 3, 1), (27, 3, 1), (5, 3, -1), (17, 3, -1), (7, 5, 1)]
    cases += [((4**j - 1)//3, 3, 1) for j in range(1, 7)]
    cases += [(8**k - 5, 3, 1) for k in range(1, 7)]
    exact = []
    for n, a, c in cases:
        values = orbit(n, a, c, max(lengths))
        for s in parameters:
            for N in lengths:
                row = finite_pair(values, s, N)
                row.update(a=a, c=c)
                exact.append(row)
    require(any(row['terminal_nonzero'] for row in exact),
            'finite endpoint negative control not exercised')
    results['finite_pair'] = {'checks': len(exact),
                             'nonzero_terminal_checks': sum(r['terminal_nonzero'] for r in exact),
                             'omission_witness': next(r for r in exact if r['terminal_nonzero'])}

    # A forced prefix of a Bernoulli(.7) tail exhibits the split source.
    rng = random.Random(51027)
    bits = [1, 1, 1] + [int(rng.random() < .7) for _ in range(61)]
    model = relaxed_values(bits)
    r3 = parity_residue(bits[:3])
    require(r3 == 7 and Q(3) % 8 == 3, 'split source witness')
    require(model[:4] == [Q(3), Q(5), Q(8), Q(25, 2)], 'affine prefix')
    results['model'] = {'prefix': bits[:12], 'heights': [str(x) for x in model[:8]],
                        'dyadic_seed_mod_8': r3, 'radial_seed': 3,
                        'literal_parity_first_failure': 2,
                        'integer_frequency_first_failure': 3}
    # Check the raw branch-selected dilation identity coefficientwise.
    # This identity is valid even after literal parity or integrality fails.
    z = mp.mpf('0.07')
    raw_error = 0
    for t in range(len(bits)):
        h = mp.mpf(model[t].numerator)/model[t].denominator
        hp = mp.mpf(model[t+1].numerator)/model[t+1].denominator
        sign = 1 - 2*bits[t]
        left = sign*(mp.exp(-h*z) - mp.exp(-(3*h+1)*z))
        right = 2*mp.exp(-2*hp*z)-mp.exp(-h*z)-mp.exp(-(3*h+1)*z)
        raw_error = max(raw_error, abs(left-right))
    require(raw_error < mp.mpf('1e-40'), 'relaxed dilation coefficient')
    results['model']['raw_dilation_error'] = float(raw_error)
    results['contour'] = [contour_atom(x, a, c)
                          for a, c in [(3, 1), (3, -1), (5, 1)]
                          for x in [1, 2, 3, 5, 8, 12]]
    # Half-integer height at t=3 breaks the anti-periodic contour reduction.
    h = mp.mpf('12.5')
    X = h + mp.mpf('.5')
    D = mp.exp(-X*z) - mp.exp(-3*X*z)
    shifted_D = mp.exp(-X*(z+2j*mp.pi)) - mp.exp(-3*X*(z+2j*mp.pi))
    require(abs(shifted_D + D) > mp.mpf('.1'), 'model contour defect absent')
    results['model']['contour_defect_at_t3_abs'] = float(abs(shifted_D+D))
    results['relaxed_contour'] = relaxed_contour_atom()
    results['zero_mass_polynomials'] = [zero_mass_polynomial(L) for L in [4, 8, 16, 32, 64]]
    results['scope'] = 'Finite exact identities and numerical first tests only; L528 is open.'
    return results
