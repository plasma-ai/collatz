"""Exact periodic-product polynomials: normality, numerator projection and mod-2 private modes."""
from kernel_common import require
import math
from flint import fmpz, fmpz_poly, nmod_poly, fmpz_mat

def substitute(coeffs, step):
    out = [0] * ((len(coeffs) - 1) * step + 1)
    for j, a in enumerate(coeffs):
        out[j * step] = int(a)
    return out

def primes_from(start, count):
    out = []
    n = start
    while len(out) < count:
        if fmpz(n).is_prime():
            out.append(n)
        n += 1
    return out

def check_product(name, q, periods, ell):
    r = len(periods)
    t = r
    require(t % 2 == 1 and all((p > 1 and p % 2 and (math.gcd(p, t) == 1) for p in periods)), 't % 2 == 1 and all((p > 1 and p % 2 and (math.gcd(p, t) == 1) for p in periods))')
    require(all((math.gcd(periods[i], periods[j]) == 1 for i in range(r) for j in range(i))), 'all((math.gcd(periods[i], periods[j]) == 1 for i in range(r) for j in range(i)))')
    require(fmpz(ell).is_prime() and ell % 4 == 1 and (ell > 9) and (math.gcd(ell, t * math.prod(periods)) == 1), 'fmpz(ell).is_prime() and ell % 4 == 1 and (ell > 9) and (math.gcd(ell, t * math.prod(periods)) == 1)')
    S = 1 + sum((p - 1 for p in periods))
    R = t * S
    D = R * ell
    M = D - 1
    J = 2 * M
    pairs_ok = min((periods[i] * periods[j] for i in range(r) for j in range(i)), default=10 ** 99) > 2 * S
    ir_cert = r >= 2 * q - 2 and min(ell, *periods) > 2 * q - 2 and pairs_ok
    chi = [0] + [1 if pow(i, (ell - 1) // 2, ell) == 1 else -1 for i in range(1, ell)]
    a = next((i for i in range(1, ell) if chi[i] == -1))
    aa = [(1 + chi[i] + int(i == 0) + 2 * int(i == a)) // 2 for i in range(ell)]
    C = fmpz_mat([[aa[(i - j) % ell] for j in range(ell)] for i in range(ell)])
    sol = C.solve(fmpz_mat([[int(i == 0)] for i in range(ell)]))
    Dc = math.lcm(*(int(sol[i, 0].denominator) for i in range(ell)))
    require(Dc ** 3 >= abs(int(C.det())), 'Dc ** 3 >= abs(int(C.det()))')
    require(nmod_poly(aa, 2).gcd(nmod_poly([-1] + [0] * (ell - 1) + [1], 2)).degree() == 1, 'nmod_poly(aa, 2).gcd(nmod_poly([-1] + [0] * (ell - 1) + [1], 2)).degree() == 1')
    g = fmpz_poly([1, -1])
    for p in periods:
        g *= fmpz_poly([1] * p)
    Q = fmpz_poly(substitute(list(g), t * ell))
    require(Q.degree() == D and Q[0] == 1, 'Q.degree() == D and Q[0] == 1')

    def digit(n):
        i = n % t
        k = n // t
        return aa[n % ell] * int(k % periods[i] == 0)
    w = [digit(n) for n in range(2 * D)]
    product = (Q * fmpz_poly(w)).truncate(2 * D)
    N = product.truncate(D)
    require(all((product[i] == 0 for i in range(D, 2 * D))), 'all((product[i] == 0 for i in range(D, 2 * D)))')
    b = sum((math.prod(periods) // p for p in periods))
    folded = [0] * ell
    for i, coef in enumerate(N):
        folded[i % ell] += int(coef)
    require(folded == [b * v for v in aa], 'folded == [b * v for v in aa]')
    mod = 65537
    require(nmod_poly(list(Q), 65537).gcd(nmod_poly(list(N), 65537)).degree() == 0, 'nonzero modular resultant at 65537')
    Q2 = nmod_poly(list(Q), 2)
    N2 = nmod_poly(list(N), 2)
    gg = Q2.gcd(N2)
    den, rem = divmod(Q2, gg)
    require(not rem, 'not rem')
    D2 = den.degree()
    require(D2 < M, 'D2 < M')
    for p in periods:
        numerator = nmod_poly(substitute([1] * p, t * ell), 2)
        denominator = nmod_poly(substitute([1] * p, t), 2)
        factor, rem = divmod(numerator, denominator)
        require(not rem, 'not rem')
        require(not den % factor, 'not den % factor')
    if D <= 100:
        H = fmpz_mat([[digit(i + j) for j in range(D)] for i in range(D)])
        require(H.det() != 0, 'H.det() != 0')
        rhs = fmpz_mat([[int(i == D - 1)] for i in range(D)])
        y = H.solve(rhs)
        s = math.lcm(*(int(y[i, 0].denominator) for i in range(D)))
        require(s % Dc == 0, 's % Dc == 0')
    result = {'name': name, 'q_filter': q, 'periods': periods, 'ell': ell, 'R': R, 'D': D, 'M': M, 'J': J, 'D_mod2': D2, 'no_delta_below_q_certified': ir_cert, 'modular_normality_prime': mod, 'paley_order_bits': Dc.bit_length(), 'source_word_length': 3 * M - 1, 'fixed_recurrence_l1': str(sum((abs(int(a)) for a in g)))}
    return result

def run():
    rows = [check_product('small', 1, [3], 13), check_product('cutoff2', 2, [7, 11, 13], 17), check_product('cutoff3', 3, [17, 19, 23, 29, 31], 13), check_product('composite', 2, [13, 25, 37], 17), check_product('cutoff8', 8, primes_from(61, 15), 17)]
    require(all((row['no_delta_below_q_certified'] for row in rows)), 'all finite relation-cutoff hypotheses')
    return rows
