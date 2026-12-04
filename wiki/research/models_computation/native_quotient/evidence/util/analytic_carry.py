"""Exact native rational-approximation and Hankel-minor witnesses.

Finite lifts do not assert infinite survival. The q=2 infinite control
uses its full-domain proof. No saved success output is consumed.
"""
from fractions import Fraction as F
from .calibrations import controls
from .cells import rank_data
from .common import need


def value(coeffs, z):
    out = F(0)
    for c in reversed(coeffs):
        out = out*z+c
    return out


def word(x, n):
    bits = []
    for _ in range(n):
        bits.append(str(x % 2))
        x = (3*x+1)//2 if x % 2 else x//2
    return ''.join(bits), x


TARGETS = (
    dict(name='GE_9_8', p=9, q=8, c0=0, scale=2, shift=-5,
         blocks=('110', '101')),
    dict(name='GE_bin', p=243, q=128, c0=106, scale=36, shift=31,
         blocks=('1110110', '1101110')),
    dict(name='GE_2187_2048', p=2187, q=2048, c0=0, scale=128, shift=-17,
         blocks=('11110111000', '11110110100')),
)


def positive_lift(target, bits):
    p, q, c0 = (target[k] for k in ('p', 'q', 'c0'))
    carry, pp, qq = 0, 1, 1
    for b in bits:
        carry = p*carry+qq*(c0+b)
        pp *= p
        qq *= q
    u = (-carry*pow(pp, -1, qq)) % qq
    while u <= 0 or target['scale']*u+target['shift'] <= 0:
        u += qq
    states, digits, native = [u], [], []
    for bit in bits:
        c = c0+bit
        need((p*u+c) % q == 0, 'lifted exact division')
        up = (p*u+c)//q
        x = target['scale']*u+target['shift']
        w, y = word(x, len(target['blocks'][bit]))
        need(w == target['blocks'][bit], 'every actual shortcut letter')
        need(y == target['scale']*up+target['shift'], 'native endpoint and block clock')
        need(up > u > 0, 'one ordinary positive expanding original')
        states.append(up)
        digits.append(c)
        native.append(w)
        u = up
    return states, digits, native


def pade_at(p, q, states, digits, n, record=True):
    """One type-(n-1,1) approximant with exact negative value at q/p."""
    need(2 <= n <= len(digits) and digits[n-1] > 0, 'positive final carry')
    initial, a, b, c = states[0], states[n-1], states[n], digits[n-1]
    need(q*b == p*a+c, 'last native recurrence')
    theta = F(q, p)
    root = F(a, b)
    Q = [a, -b]
    P = [a*digits[i]-(b*digits[i-1] if i else 0) for i in range(n)]
    # These are exactly the first n coefficients of Q*D, not an
    # approximation to unverified future digits.
    need(value(Q, theta) == -F(c, p), 'denominator at the special point')
    need(value(P, theta) == c*initial, 'positive numerator at the special point')
    need(value(P, theta)/value(Q, theta) == -p*initial, 'rational value matches q-adic target')
    need(F(0) < root < theta < 1, 'real pole lies before evaluation point')
    need(theta-root == F(c, p*b), 'exact pole distance')
    need(value(P, root) == c*a*root**(n-1) > 0, 'genuine pole, no cancellation')
    residue = -c*root**n
    need(value(P, root)/Q[1] == residue, 'exact residue')
    S = [F(digits[k])-c*root**(n-1-k) for k in range(n-1)]
    for z in (F(0), F(1, 3), theta):
        need(value(P, z)/value(Q, z) == value(S, z)+residue/(z-root),
             'subtracting the exact principal part')
    correction = p*a*root**(n-1)
    need(value(S, theta) == -p*initial+correction, 'pole removal changes exact value')
    need(correction > 0 and value(S, theta) != -p*initial, 'lost arithmetic value after repair')
    # Bernoulli gives a quantitative convergence bound for an assumed
    # infinite nonnegative bounded-carry continuation.
    cmax = max(digits)
    eta_lower = a*theta**(n-1)
    eta_upper = eta_lower+F(cmax, p-q)*theta**(n-1)
    gap_bound = F(cmax, p-q)*theta**(n-1)+eta_lower*(n-1)*F(c, p*a+c)
    need(0 <= eta_lower-a*root**(n-1) <= gap_bound, 'finite pole-defect estimate')
    if not record:
        return dict(n=n, final_carry=c, passed=True)
    return dict(n=n, final_carry=c, u_previous=a, u_final=b,
                theta=str(theta), pole=str(root), pole_distance=str(theta-root),
                denominator_value=str(value(Q, theta)), numerator_value=str(value(P, theta)),
                rational_value=str(-p*initial),
                residue=str(residue), repaired_value=str(value(S, theta)),
                removed_defect=str(correction), eta_interval=[str(eta_lower), str(eta_upper)],
                asymptotic_gap_bound=str(gap_bound))


def actual_short(target, initial, cap):
    p, q, c0 = (target[k] for k in ('p', 'q', 'c0'))
    u, states, digits, native = initial, [initial], [], []
    for _ in range(cap):
        up = (p*u+q-1)//q
        c = q*up-p*u
        if c not in (c0, c0+1):
            break
        x = target['scale']*u+target['shift']
        w, y = word(x, len(target['blocks'][c-c0]))
        need(w == target['blocks'][c-c0] and y == target['scale']*up+target['shift'],
             'literal fixed-original blocks')
        digits.append(c)
        native.append(w)
        states.append(up)
        u = up
    need(len(digits) < cap, 'actual exit located without a time-cap inference')
    rows = [pade_at(p, q, states, digits, n) for n in range(2, len(digits)+1) if digits[n-1]]
    x0 = target['scale']*initial+target['shift']
    return dict(u0=initial, x0=x0, original_rank=rank_data(x0)['rank'],
                states=states, digits=digits, native_blocks=native,
                exit_boundary=len(digits), approximants=rows)


def determinant(matrix):
    """Integer Bareiss elimination, with explicit exact divisions."""
    a = [row[:] for row in matrix]
    n, sign, previous = len(a), 1, 1
    for k in range(n-1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pk = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                numerator = a[i][j]*pk-a[i][k]*a[k][j]
                need(numerator % previous == 0, 'exact Bareiss division')
                a[i][j] = numerator//previous
        for i in range(k+1, n):
            a[i][k] = 0
        previous = pk
    return sign*a[-1][-1]


def hankel_panel():
    result, total_blocks, total_pade = {}, 0, 0
    for target in TARGETS:
        rows = []
        for k in range(1, 25):
            bits = [0]*(k-1)+[1]+[0]*(k-1)
            states, digits, blocks = positive_lift(target, bits)
            H = [[digits[i+j] for j in range(k)] for i in range(k)]
            det = determinant(H)
            expected = (-1)**(k*(k-1)//2)*(1+target['c0']*k)
            need(det == expected and det % 2 == 1, 'arbitrarily large unit Hankel minor')
            total_blocks += len(bits)
            for n in range(2, len(bits)+1):
                if digits[n-1] and n in (k, len(bits)):
                    pade_at(target['p'], target['q'], states, digits, n, record=False)
                    total_pade += 1
            if k in (1, 2, 4, 8, 16, 24):
                x0 = target['scale']*states[0]+target['shift']
                rows.append(dict(k=k, u0=states[0], x0=x0, original_rank=rank_data(x0)['rank'],
                                 determinant=det, digits=digits, native_blocks=blocks,
                                 last_u=states[-1], physical_clock=len(''.join(blocks))))
        result[target['name']] = rows
    return dict(targets=result, sizes_tested=list(range(1, 25)),
                exact_native_blocks=total_blocks, pade_checks=total_pade)


def no_hole_control():
    # For p=3,q=2, residues 0 and 1 exhaust the domain. Every positive
    # integer has an infinite, strictly growing ordinary trajectory.
    p, q, u = 3, 2, 1
    states, digits = [u], []
    for _ in range(96):
        up = (p*u+q-1)//q
        c = q*up-p*u
        need(c in (0, 1) and up > u, 'full-domain infinite control')
        digits.append(c)
        states.append(up)
        u = up
    ns = [n for n in range(2, len(digits)+1) if digits[n-1]]
    selected = [n for n in ns if n < 12 or n in ns[-3:]]
    return dict(p=p, q=q, initial=1, state_prefix=states[:12],
                exact_prefix_length=len(digits), approximants=[pade_at(p, q, states, digits, n) for n in selected],
                infinite_reason='all integers are in residues 0 or 1 modulo 2; every positive state increases')


def run():
    short = actual_short(TARGETS[0], 56, 30)
    need(short['states'] == [56, 63, 71, 80, 90], 'unchanged u=56 native path')
    first = short['approximants'][0]
    need(first['n'] == 2 and first['pole'] == '63/71'
         and first['denominator_value'] == '-1/9'
         and first['numerator_value'] == '56'
         and first['rational_value'] == '-504'
         and first['repaired_value'] == '-63/71', 'small exact spurious-pole counterexample')
    need(determinant([[short['digits'][0], short['digits'][1]],
                      [short['digits'][1], short['digits'][2]]]) == -1,
         'positive-moment repair fails on actual carries')
    need(determinant([[short['states'][1], short['states'][2]],
                      [short['states'][2], short['states'][3]]]) == -1,
         'positive-moment repair also fails on actual states')
    retained = actual_short(TARGETS[0], 5545023, 30)
    need(retained['exit_boundary'] == 14 and retained['x0'] == 11090041,
         'earlier fourteen-block original retained without replacement')
    out = dict(short_fixed_original=short, fourteen_block_fixed_original=retained,
               unit_hankel=hankel_panel(), no_hole_infinite_control=no_hole_control(),
               positive_moment_failures=dict(carry_matrix=[[0, 1], [1, 1]],
                                             state_matrix=[[63, 71], [71, 80]], determinants=[-1, -1]),
               full_collatz_controls=controls(),
               scope='Finite positive lifts and exact identities only; all three GE exclusions remain open.')
    need(out['full_collatz_controls'] == 4, 'all four full comparison cycles retained')
    return out
