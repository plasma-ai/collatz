"""Complete literal inverse-price round trips for the depth potential.

The proof supplies a known-convergent all-parameter family without expanding
its enormous powers of two.  These checks also retain small ordinary roots,
their exact full envelopes, all inverse guards, and the complete source cost.
No finite test is treated as a cofinal supplier.
"""

from fractions import Fraction as F
from pathlib import Path
import json

from depth_forest_arithmetic import exponent, valuation, full_depth
from depth_forest_potential import phi, need


HERE = Path(__file__).resolve().parent.parent/"output"
THETA = F(9, 10)


def even_count(r):
    e = 0
    lam = 2*F(2, 3)**(r+4)
    while 2*lam <= THETA:
        e += 1
        lam *= 2
    need(THETA/2 < lam <= THETA, 'return price window')
    return e, lam


def small_root(r):
    modulus = 3**r
    h0 = pow(2048, -1, modulus)
    for j in range(96):
        h = h0+j*modulus
        if not h % 2 or valuation(2048*h-1, 3) != r:
            continue
        u = 5184*h-1
        if full_depth(u) == 18:
            return u, h, j
    raise ValueError('finite small-root search needs more input')


def check_word(u, r, e):
    x, D, d, price = u, 18, 6, F(1)
    states = [(x, D, d, price)]
    for letter in 'O'*4+'E'+'O'*r+'E'*e:
        if letter == 'O':
            need(x % 3 == 2, 'missing literal inverse odd guard')
            y = (2*x-1)//3
            DD, dd = max(3*d+3, D-2), d+1
            new_price = price*F(2, 3)
        else:
            y = 2*x
            DD, dd = D-2, 0
            new_price = 2*price
        reconstructed = (3*y+1)//2 if y % 2 else y//2
        need(y > 0 and reconstructed == x, 'literal forward reconstruction')
        need(DD > 15, 'path left the high-depth forest')
        need(valuation(y+1, 2) == dd, 'depth-state mismatch')
        need(new_price <= 1, 'an expensive price peak was hidden')
        x, D, d, price = y, DD, dd, new_price
        states.append((x, D, d, price))
    return states


def one(r):
    e, lam = even_count(r)
    u, h, search_lift = small_root(r)
    need(valuation(u+1, 3) == 4, 'fixed root content')
    eventual, convergence_steps = u, 0
    while eventual != 1 and convergence_steps < 20000:
        eventual = (3*eventual+1)//2 if eventual % 2 else eventual//2
        convergence_steps += 1
    need(eventual == 1, 'small ordinary control has no checked convergence')
    states = check_word(u, r, e)
    m, D, d, price = states[-1]
    need(price == lam and D == 3*r-2*e and d == 0,
         'complete-word endpoint')
    need(full_depth(m) == D, 'independent full endpoint envelope')
    source_cost = lam*(u+1)
    defect = 2**e*(1+F(2, 3)**r)-1
    need(m+1 == source_cost-defect, 'complete original affine carry')
    need(m+1 <= source_cost < u+1, 'strict original-source payment')
    value, P, previous_K = m, F(1), F(m+1)
    for _ in range(len(states)-1):
        if value % 2:
            value = (3*value+1)//2
            P *= F(3, 2)
        else:
            value //= 2
            P /= 2
        K = F(value+1)/P
        need(previous_K <= K <= source_cost, 'prefix completion budget')
        previous_K = K
    need(value == u and previous_K == source_cost, 'original word completion')
    # A running reciprocal-price bank repairs bounded-depth potential
    # accounting, but pays with the running price ceiling explicitly.
    # These rational inequalities avoid floating-point logarithms.
    A, R = F(6, 5), F(3, 2)
    need(A**15 < R**7 and A**4 > 2, 'exact exponent comparisons')
    C0 = max(R**6*A**18, R**15)
    H = max(s[3] for s in states)
    reciprocal_sum = F(0)
    for xx, DD, dd, pp in states:
        reciprocal_sum += 1/pp
        Q = (pp/H)**3*phi(DD, dd)
        need(Q**10 <= C0**10*(H*reciprocal_sum)**9,
             'whole-word inverse-price credit estimate')
    need(reciprocal_sum < 4*u+2, 'complete affine reciprocal-price budget')
    g_end = 3**valuation(m+1, 3)
    raw_gain = phi(D, 0)*g_end/(81*phi(18, 6))
    paid_gain = lam**3*raw_gain
    lower_gain = (THETA/2)**3*phi(D, 0)/(81*phi(18, 6))
    need(paid_gain > lower_gain, 'uniform price-window lower bound')
    if r >= 40:
        need(lower_gain > 1, 'complete-price contraction survived this control')
    # The all-parameter convergent family uses K in an exact exponent class.
    # Only modular exponentiation is needed, even when K itself is enormous.
    K = exponent(r, depth=10)
    target = 3**10-2**11
    residue = (pow(2, K+11, 3**(r+11))-target) % (3**(r+11))
    need(residue % (3**(r+10)) == 0 and residue != 0,
         'known-convergent exact recharge valuation')
    need((pow(2, K, 3**11)+1) % (3**10) == 0 and
         (pow(2, K, 3**11)+1) % (3**11) != 0,
         'known-convergent root content')
    return dict(r=r, e=e, root=str(u), h=str(h), search_lift=search_lift,
                source=str(m), root_bits=u.bit_length(), source_bits=m.bit_length(),
                root_steps_to_one=convergence_steps,
                inverse_word=f'O^4 E O^{r} E^{e}', full_D_root=18,
                full_D_source=D, source_depth=d, minimum_D=min(s[1] for s in states),
                full_price=str(lam), maximum_prefix_price=str(max(s[3] for s in states)),
                full_source_cost=str(source_cost), carry_defect=str(defect),
                endpoint_content=str(g_end), raw_gain=str(raw_gain),
                cubic_price_gain=str(paid_gain), uniform_gain_lower_bound=str(lower_gain),
                shifted_height_ratio=str(F(m+1, u+1)),
                reciprocal_price_sum=str(reciprocal_sum),
                depth_credit_constant=str(C0),
                credit_inequality_checked_vertices=len(states),
                known_convergent_power_exponent=str(K),
                known_convergent_root_formula='64*(2^K+1)/729-1')


def main():
    rows = [one(r) for r in (10, 12, 16, 24, 32, 40, 64, 96, 128)]
    report = dict(theta=str(THETA), rows=rows,
                  scope='Ordinary finite convergent family and exact source-paid words; '
                        'no fixed source across r, no no-exit counterexample.')
    (HERE/'depth_price_roundtrip.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps([dict(r=row['r'], e=row['e'], bits=row['root_bits'],
                           D=row['full_D_source'], min_D=row['minimum_D'],
                           price=float(F(row['full_price'])),
                           cubic_gain=float(F(row['cubic_price_gain'])))
                      for row in rows]))


if __name__ == '__main__':
    main()
