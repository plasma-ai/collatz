"""Affine templates for arbitrarily deep, fully paid noncyclic refunds.

All computations here are exact finite first tests. The general family is
proved in L7821_deep_interval_refunds/_proof.md, not inferred from samples.
"""
from fractions import Fraction as F
from .clipped_records import require
from .shifted_refund import shifted_donors



def inverse_template(z0, cap=100000):
    stack = [(z0, 0, 0, 0, '')]
    rows, blocked = [], []
    while stack:
        require(len(rows) < cap, 'finite diagnostic template within declared cap')
        y, m, o, b, word = stack.pop()
        require(y > 0 and 3**o*y == (1 << m)*z0-b, 'actual integral model ancestor')
        rows.append({'m': m, 'o': o, 'b': b, 'word': word, 'model_source': y})
        options = [(2*y, m+1, o, 2*b, word+'0')]
        if y % 3 == 2:
            options.append(((2*y-1)//3, m+1, o+1, 2*b+3**o, word+'1'))
        for yy, mm, oo, bb, ww in options:
            if (1 << mm) > 3**oo:
                blocked.append({'m': mm, 'o': oo, 'b': bb, 'word': ww,
                                'threshold': str(F(bb, (1 << mm)-3**oo))})
            else:
                stack.append((yy, mm, oo, bb, ww))
    K = 1+max(r['o'] for r in rows)
    mass = sum((F(3**(2*r['o']), 1 << (2*r['m'])) for r in rows), F(0))
    threshold = max([F(r['threshold']) for r in blocked]+[F(z0)])
    return {'model': z0, 'rows': rows, 'blocked': blocked, 'K': K,
            'mass': str(mass), 'threshold': str(threshold)}


def dyadic_shift(z0, K):
    """Hensel-lift 4^q = -1/z0 mod 3^K, using three choices per digit."""
    target = -pow(z0, -1, 3**K) % (3**K)
    q, period = 0, 1
    for j in range(1, K):
        modulus = 3**(j+1)
        choices = [q+t*period for t in range(3)
                   if pow(4, q+t*period, modulus) == target % modulus]
        require(len(choices) == 1, 'unique ternary lift of the dyadic exponent')
        q = choices[0]
        period *= 3
    ell = 2*(q if q else period)
    require((pow(2, ell, 3**K)*z0+1) % (3**K) == 0, 'complete transplanted congruence')
    return ell


def actual_below(z):
    """All first-hit sources whose entire path is at most z."""
    stack = [(z, 0, 0, 0)]
    seen, out = set(), []
    while stack:
        y, m, o, b = stack.pop()
        if y > z or y in seen:
            continue
        seen.add(y)
        require(3**o*y == (1 << m)*z-b, 'full transplanted affine identity')
        out.append((y, m, o, b))
        stack.append((2*y, m+1, o, 2*b))
        if y % 3 == 2:
            stack.append(((2*y-1)//3, m+1, o+1, 2*b+3**o))
    return out


def test_template(r):
    z0 = 3**r-1
    template = inverse_template(z0)
    K = template['K']
    ell = dyadic_shift(z0, K)
    # A manageable positive power of two in the required class.  This tests
    # the complete transferred tree; the much larger refund family is proved
    # uniformly by valuation and a lower bound, without generating its digits.
    modulus_order = 2*3**(K-1)
    t = (3**(K-1)-ell) % modulus_order
    if t < 2:
        t += modulus_order
    while (1 << t) <= F(template['threshold']):
        t += modulus_order
    require(t < 100000, 'finite first-test exponent kept small')
    z = 1 << t
    require(z > F(template['threshold']), 'all affine boundary guards are strict')
    actual = actual_below(z)
    predicted = {(((1 << p['m'])*z-p['b'])//3**p['o'], p['m'], p['o'], p['b'])
                 for p in template['rows']}
    require(set(actual) == predicted, 'exact complete positive-interval transplant')
    require(sum((F(3**(2*o), 1 << (2*m)) for y,m,o,b in actual), F(0))
            == F(template['mass']), 'complete unaged source mass')
    ancestor = (1 << r)*((z+1)//3**r)-1
    x = ancestor
    for j in range(r):
        require(x & 1, 'actual inherited all-odd source cohort')
        nx = (3*x+1)//2
        require(nx > x, 'each inherited step is an actual running record')
        x = nx
    require(x == z, 'old cohort reaches the chosen noncyclic power of two')
    require(F(template['mass']) >= F(9, 4)**r, 'unbounded inherited mass lower bound')
    return {'records': r, 'model_endpoint': z0, 'template_sources': len(actual),
            'K': K, 'ell': ell, 'power_two_exponent_tested': t,
            'mass': template['mass'], 'mass_decimal': float(F(template['mass'])),
            'template': template}


def shifted_first_tests():
    out = []
    for ell, k in ((2, 12), (6, 16), (6, 32), (12, 32), (18, 48)):
        # Choose the smallest a coprime to 3 making the endpoint integral.
        den = 1 << ell
        a = pow(3**k, -1, den)
        while a % 3 == 0:
            a += den
        z = (a*3**k-1)//den
        contribution, terms, found = shifted_donors(z, ell)
        require(found == k and len(terms) >= k-1, 'at most one first-hit exclusion')
        lower = F(k-1, 3*4**ell)*(1-F(1, 1 << k))**2
        require(contribution >= lower, 'uniform shifted-donor budget lower bound')
        out.append({'ell': ell, 'k': k, 'z': z, 'families': len(terms),
                    'contribution': str(contribution), 'lower': str(lower)})
    # A real large integer endpoint with a guaranteed deep reset. Its full
    # inverse tree has four vertices. No convergence claim is made for it.
    ell, k = 6, 131072
    z = (3**k-1)//64
    require(64*z+1 == 3**k, 'exact large endpoint and full ternary valuation')
    actual = actual_below(z)
    U = sum((F(3**(2*o), 1 << (2*m)) for y,m,o,b in actual), F(0))
    require(len(actual) == 4 and U == F(613, 64), 'complete large endpoint ancestry')
    lower = F(4, 3)+F(k-1, 3*4**ell)*(1-F(1, 1 << k))**2
    require(lower-F(1,z) > U, 'finite interval refund resets every incoming discount choice')
    # The base sources are below 128*z. Their dyadic families are infinite;
    # omitted tails are bounded by z^2/Y <= 1/z, not declared to lie inside Y.
    require(z*z >= 128, 'all shifted base sources lie in the proposed interval')
    # Complete guards for selected original sources, checked algebraically.
    selected = []
    oddpart_z = z//(z & -z)
    for j in (1, 2, 17, k//2, k):
        u = (1 << j)*3**(k-j)-1
        m = max(0, (64*z).bit_length()-u.bit_length())
        if u << m < 64*z:
            m += 1
        y = u << m
        require(64*z <= y < 128*z, 'complete source-conditioned physical interval')
        require(u & 1 and (u+1) % (1 << j) == 0 and ((u+1) >> j) & 1,
                'exact odd-run length in the full word')
        b = (1 << m)*(3**j-(1 << j))
        require((1 << (m+j+ell))*z == 3**j*y+b, 'large full affine guard')
        require(u != oddpart_z, 'selected original donor does not hit early')
        selected.append({'j': j, 'm': m, 'source_bits': y.bit_length()})
    return out, {'ell': ell, 'k': k, 'endpoint_bits': z.bit_length(),
                 'source_count': len(actual), 'U': str(U),
                 'refund_lower_decimal': float(lower),
                 'finite_interval_lower_decimal': float(lower-F(1,z)),
                 'selected_full_guards': selected}
