"""Exact retained finite evidence. No infinite H1 source is constructed."""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(value, label):
    if not CHECKER.check(label, bool(value)):
        raise AssertionError(label)


def ew(z, s=8):
    runs = sorted((len(x)-s for x in bin(z)[2:].split('0') if len(x)>s), reverse=True)
    if not runs:
        return F(0)
    return F(sum(x << (len(runs)-i-1) for i, x in enumerate(runs)), 1 << (len(runs)-1))


def fk(m, k, s=8):
    return ew((m << k)-1, s)-max(0, k-s)


def high_insert(m, k, s=8):
    """Exact H_k at high price 201/100; f_k<=log2(m)+alpha*a."""
    a, z, best, at = 0, m, F(0), 0
    while F(m.bit_length())-F(85*a, 200) >= best:
        val = fk(z, k, s)-F(201*a, 100)
        if val > best:
            best, at = val, a
        z *= 3
        a += 1
    check(F(m.bit_length())-F(85*a, 200) < best, 'high insertion tail certified')
    return best, at, a


def pd_certificate(seed):
    initial_depth = ((seed+1) & -(seed+1)).bit_length()-1
    x, worst = seed, -10**20
    # Each retained fixture terminates before this finite abort limit.
    # Reaching the limit fails; it never certifies an unseen future.
    for t in range(1, 20000):
        x = (3*x+1)//2 if x % 2 else x//2
        score = 3*(((x+1) & -(x+1)).bit_length()-1)-2*t
        worst = max(worst, score)
        check(score <= 3*initial_depth, 'global pd against the exact future')
        if x == 1:
            return {'pd': True, 'steps': t, 'max_later_score': worst}
    raise AssertionError('terminating-tail certificate not reached')


def case(h, L, next_d=None):
    d, d0 = h//2, h//8
    G = 3*d//2-d0
    D, g = next_d or d, 1
    q3, q2 = 3**d0, 1 << (g+D+1)
    r3 = ((pow(2, G, q3)-1)*pow(pow(2, G+d, q3), -1, q3)) % q3
    r2 = (((1 << (g+D))-(1 << g)+1)*pow(3**d, -1, q2)) % q2
    residue = r2+q2*((r3-r2)*pow(q2, -1, q3) % q3)
    modulus = q2*q3
    cap = (1 << L)//3**h
    m = residue+modulus*((cap-residue)//modulus)
    check(m>0 and m%2 == 1, 'two-sided positive odd CRT bank')
    A = (1 << G)-1
    B0 = (m << (G+d))-A
    check(B0%q3 == 0, 'incoming odd block integral')
    B1 = 3**d*m
    next_anchor = (B1-1) >> g
    check(((next_anchor+1)&-(next_anchor+1)).bit_length()-1 == D,
          'next depth exact')
    cert = pd_certificate(next_anchor)
    source = ((B0//q3) << d0)-1
    anchor_t, next_t, exit_t = d0+G, d0+G+d+g, d0+G+d
    # Global pd through next_t follows from certification at the next anchor.
    x, rows = source, []
    word = [1]*d0+[0]*G+[1]*d+[0]*g+[1]*D
    for t in range(next_t+1):
        check(x % 2 == word[t], 'exact prescribed parity before the third anchor')
        a = ((x+1)&-(x+1)).bit_length()-1
        rows.append((t, a, 3*a-2*t))
        if t == anchor_t:
            check(x == (m << d)-1, 'middle anchor is on source orbit')
        if t == next_t:
            check(x == next_anchor, 'third anchor is on source orbit')
        x = (3*x+1)//2 if x%2 else x//2
    best, pds = -10**20, []
    for t, a, score in reversed(rows):
        if score>=best:
            pds.append((t, a))
        best = max(best, score)
    min_pd = min(a for t, a in pds if t<=exit_t) if cert['pd'] else None
    middle_pd = (anchor_t, d) in pds and cert['pd']
    source_pd = (0, d0) in pds and cert['pd']
    high, at, stop = high_insert(m, G+d)
    tail_candidate = ew(3**h*m-1)-F(h,100)
    res = tail_candidate-high
    delta = F(A,B0)
    exponent = B0.bit_length()-A.bit_length()-1
    check(delta < F(1,1 << exponent), 'relative carry certificate')
    J = G+d-8+ew(3**h*m-1)-ew(3**h*B0-1)
    if L == 1024 and h == 256:
        check(min_pd == 13 and source_pd and middle_pd, 'retained full-interval pd scope')
        check(high == 0 and stop == 1457, 'retained exact high maximum and cutoff')
        check(res == F(10736,25) and exponent == 746, 'retained loss and carry size')
        check(ew(3**h*m-1) == 432 and ew(3**h*B0-1) == 433,
              'retained synchronized energies')
        check(ew((3**h*m << (G+d))-1) == 572, 'retained inserted energy')
        check(cert['pd'] and cert['steps'] == 4572, 'retained global pd certificate')
        check(cert['max_later_score'] == 379, 'complete future-score maximum')
        check(res > 10+(1 << 700)*delta, 'displayed local carry charge is false')
    return {'h':h,'L':L,'d':d,'d0':d0,'G':G,'next_d':D,'next_g':g,
            'm_bits':m.bit_length(),'source_bits':source.bit_length(),
            'third_pd':cert,'source_pd':source_pd,'middle_pd':middle_pd,
            'minimum_pd_depth_through_middle_exit':min_pd,
            'relative_carry_less_than_2_power':-exponent,
            'high_insertion':str(high),'high_phase':at,'high_stop':stop,
            'signed_consumption_residual_lower_bound':str(res),
            'synchronized_cost_at_candidate':str(J),
            'source_hex':hex(source),'m_hex':hex(m)}


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check(3**200 < 2**317, 'rational upper bound for log2 three')
    for length in (896, 1024, 1280):
        row = case(256, length)
        check(row['source_pd'] and row['middle_pd'], 'all selected anchors globally pd')
        check(row['minimum_pd_depth_through_middle_exit'] >= 13,
              'full deep pd scope through the middle exit')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
