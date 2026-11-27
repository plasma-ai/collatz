"""Exact source-divisor return witnesses and retained native controls."""

from fractions import Fraction as F
from itertools import product
from util.common import require


def word_data(w, q=3):
    c, a = 0, 0
    for b in w:
        c = q * c + 2**a
        a += b
    return c, a, 2**a - q**len(w)


def row(n, q=3, d=1):
    top = q * n + d
    require(top != 0 and top % 2 == 0, "nonzero even top")
    a = (abs(top) & -abs(top)).bit_length() - 1
    return top // 2**a, a


def orbit(n, q=3, d=1, end=None):
    states, w, seen = [], [], set()
    while n not in seen:
        require(len(states) < 1000, "fixture runaway")
        seen.add(n)
        states.append(n)
        n, a = row(n, q, d)
        w.append(a)
        if end is not None and n == end:
            return states + [n], w
    return states + [n], w


def decode(c, length, total, q=3):
    out = []
    while length > 1:
        r = c - q**(length - 1)
        if r <= 0:
            return None
        a = (r & -r).bit_length() - 1
        if a < 1 or a > total - length + 1:
            return None
        out.append(a)
        c, length, total = r >> a, length - 1, total - a
    return out + [total] if c == 1 and total > 0 else None


def primes(n):
    n = abs(n)
    out, p = set(), 2
    while p * p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def exact_block(x, w, q=3, d=1):
    xs = [x]
    for a in w:
        y, actual = row(xs[-1], q, d)
        require(a == actual, "not a literal exponent")
        xs.append(y)
    return xs


def point_defect(x, y, u, v, p, q=3, d=1):
    cu, au, _ = word_data(u, q)
    cv, av, _ = word_data(v, q)
    slope = (F(q**len(v), 2**av) - F(q**len(u), 2**au)) / p
    constant = d * (F(cv, 2**av) - F(cu, p * 2**au))
    require(y * p == x and slope * x + constant == 0, "point match")
    require(slope != 0, "changed clock defect")
    return [str(slope), str(constant)]


def quotient_tests():
    u1, v1, u2 = [5, 1], [2, 4], [1, 5]
    source1 = exact_block(245, u1)
    target1 = exact_block(49, v1)
    source2 = exact_block(35, u2)
    require(source1 == [245, 23, 35], "first source fixture")
    require(target1 == [49, 37, 7], "first target fixture")
    require(source2 == [35, 53, 5], "second source fixture")
    c1, a1, d1 = word_data(u1)
    c2, a2, d2 = word_data(u2)
    require((c1, c2, d1, d2) == (35, 5, 55, 55), "return carries")
    require(decode(c1 // 5, 2, a1) == v1, "first carry decodes")
    require(decode(c2 // 5, 2, a2) is None, "second carry does not decode")
    c12, a12, _ = word_data(u1 + u2)
    require(c12 == 635 and decode(c12 // 5, 4, a12) is None,
            "coarsened carry does not decode")
    all_two_carries = [word_data([a, 6-a])[0] for a in range(1, 6)]
    require(all_two_carries == [5, 7, 11, 19, 35], "complete two-letter code")
    # H(x) = r*x/5+t, with integer r,t, integral on multiples of 5.
    # Each pair of code carries determines r,t, so no height cutoff is used.
    common = []
    for ca, cb in product(all_two_carries, repeat=2):
        r, t = F(ca-cb, 6), F(7*cb-ca, 330)
        if r > 0 and r.denominator == t.denominator == 1:
            common.append([int(r), int(t), ca, cb])
    require(common == [[5, 0, 35, 5]], "only common repair is identity")
    # Drop the integer-coefficient restriction entirely.  The final endpoint
    # H(5)=(9*ca-8*cb)/55 already eliminates all other affine maps.
    rational_common = []
    endpoint_residues = []
    for ca, cb in product(all_two_carries, repeat=2):
        end = F(9*ca-8*cb, 55)
        endpoint_residues.append([ca, cb, (9*ca-8*cb) % 55])
        if end.denominator == 1:
            rational_common.append([ca, cb, int(end)])
    require(rational_common == [[35,5,5]], "only rational affine match is identity")
    changed_v = [1, 1, 2, 3, 4]
    target2 = exact_block(7, changed_v)
    require(target2 == [7, 11, 17, 13, 5, 1], "changed-clock literal repair")
    require(target2[-1] * 5 == source2[-1], "second quotient endpoint")
    require(max(target2) < max(source2), "second strict peak decrease")
    full_source, full_w = orbit(245)
    source_support = set().union(*(primes(x) for x in full_source))
    missing1 = sorted(set().union(*(primes(x) for x in target1)) - source_support)
    missing2 = sorted(set().union(*(primes(x) for x in target2)) - source_support)
    require(full_source == [245, 23, 35, 53, 5, 1, 1], "full source path")
    require(missing1 == [37] and missing2 == [11, 13, 17], "unpaid support")
    # Choose a different paid factor of the same carry.  This packet has all
    # its states on the source path, but merely follows its downstream tail.
    paid_target = exact_block(35, [1, 5])
    require(paid_target == [35, 53, 5], "paid alternative factor")
    require(decode(c1 // 7, 2, a1) == [1, 5], "alternative quotient decode")
    require(max(paid_target) < max(source1), "paid alternative peak")
    require(set(paid_target) <= set(full_source), "paid alternative repeats source rows")
    require(exact_block(5, [4]) == [5, 1], "variable-divisor continuation")
    # An infinite local obstruction: for any a>=1, p=3+2**a, a source
    # multiple of p with first exponent a returns to p in two steps and
    # has carry exactly p.  Dividing by p leaves 1, below any two-step carry.
    # These five instances also give a complete family at total exponent 6.
    minimal_return_examples = []
    for a in range(1, 6):
        p = 3 + 2**a
        block = exact_block(7*p, [a, 6-a])
        require(block == [7*p, 21+2**(6-a), p], "minimal return family")
        require(word_data([a, 6-a])[0] == p, "minimal return carry")
        require(decode(1, 2, 6) is None, "unit quotient is not a two-step carry")
        minimal_return_examples.append(dict(divisor=p, source=block, word=[a,6-a]))
    # The changed-clock second packet is only a pointwise match.
    defect = point_defect(35, 7, u2, changed_v, 5)
    return dict(source_blocks=[source1, source2], target_blocks=[target1, target2],
                source_words=[u1, u2], target_words=[v1, changed_v],
                carries=[c1, c2, c12], quotient_carries=[c1//5, c2//5, c12//5],
                coarsened_decode=decode(c12//5, 4, a12),
                all_two_letter_carries=all_two_carries, common_integral_maps=common,
                common_rational_maps=rational_common, endpoint_residues=endpoint_residues,
                changed_clock_defect=defect, full_source=full_source,
                source_support=sorted(source_support), unpaid=[missing1, missing2],
                paid_alternative=dict(divisor=7, target=paid_target, word=[1,5]),
                minimal_return_examples=minimal_return_examples)


def control_tests():
    out = []
    for x, p, q, d in [(25, 5, 3, -1), (-25, 5, 3, 1),
                        (33, 11, 5, 1)]:
        xs, u = orbit(x, q, d)
        y = x // p
        ys, v = orbit(y, q, d)
        require(xs[-1] == x and ys[-1] == y, "closed control")
        cs, aa, ds = word_data(u, q)
        ct, bb, dt = word_data(v, q)
        require(d * cs == ds * x and d * ct == dt * y, "native conductors")
        require(cs % p == 0, "source pays quotient carry")
        src_s = set().union(*(primes(z) for z in xs))
        dst_s = set().union(*(primes(z) for z in ys))
        require(dst_s <= src_s, "closed controls are source-supported")
        paid_positions = [i for i, z in enumerate(xs[:-1]) if z % p == 0]
        returns = []
        for i, j in zip(paid_positions, paid_positions[1:] + [len(u)]):
            word = u[i:j]
            c, a, _ = word_data(word, q)
            require(c % p == 0, "each source prime return pays carry")
            returns.append(dict(source=xs[i:j+1], word=word, carry=c,
                                quotient_carry=c//p,
                                partner=decode(c//p, len(word), a, q)))
        out.append(dict(source=xs, target=ys, source_word=u, target_word=v,
                        q=q, d=d, p=p, clocks=[[len(u), aa], [len(v), bb]],
                        conductors=[ds, dt], carries=[cs, ct],
                        return_blocks=returns, point_defect=point_defect(x,y,u,v,p,q,d)))
    # M17's prime-return refinement is impossible at any target block length:
    # its boundary images include 5 and 11, but the orbit of 5 contains only 5,7.
    require(out[0]['source'] == [25,37,55,41,61,91,17,25], "M17 phase")
    require(out[0]['target'] == [5,7,5], "M5 phase")
    require(11 not in out[0]['target'], "first-return boundaries cannot match")
    positive1, w1 = orbit(1)
    require(positive1 == [1,1] and w1 == [2] and not primes(1), "positive1 control")
    # Minimal native controls: their only nontrivial prime divisors give the
    # base orbit, so the criterion does not falsely supply further descent.
    minimal = []
    for x,q,d in [(5,3,-1),(-5,3,1),(17,5,1)]:
        xs,u = orbit(x,q,d)
        require(xs[-1] == x, "minimal/control cycle fixture")
        minimal.append(dict(source=xs, word=u, q=q,d=d))
    return dict(changed_clock=out, minimal_controls=minimal,
                positive1=dict(source=positive1, word=w1))


def rational_identity_tests():
    # A nonpolynomial reciprocal is an exact intertwiner, but has a pole at X.
    X, Y, rho, c = F(319,13), F(2), F(243,256), F(5)
    for degree in [-3,-2,-1,1,2,3]:
        sigma = rho**degree
        for z in [F(1), F(2,3), F(-7,5)]:
            h = lambda x: Y+c*(x-X)**degree
            require(h(X+rho*z)-Y == sigma*(h(X+z)-Y), "monomial conjugacy")
    # Generic regular Möbius and integer-valued quadratic maps fail centered
    # scaling. For a regular Möbius, two z values already give distinct ratios.
    h = lambda x: (x+1)/(x+2)
    y = h(X)
    ratios = [(h(X+rho*z)-y)/(h(X+z)-y) for z in [F(1), F(2)]]
    require(ratios[0] != ratios[1], "regular non-affine Möbius fails identity")
    return dict(X=str(X), rho=str(rho), checked_degrees=[-3,-2,-1,1,2,3],
                mobius_centered_ratios=[str(r) for r in ratios])


def run():
    return dict(prime_returns=quotient_tests(), controls=control_tests(),
                rational_identities=rational_identity_tests())
