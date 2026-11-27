"""Exact author checks: CF necessity, native-content repair, and dead-root control.

No cached certificate is a premise of these tests. The dead-window application
additionally consumes the separately regenerated exhaustive continued-fraction certificate.
All local rows use the fixed C_a=1,C_v=2,c=1/2,C_J=1,eta=15/16.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def vp(n, p):
    need(n > 0, 'positive valuation input')
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def non6(n):
    n = abs(n)
    return n // (2 ** vp(n, 2) * 3 ** vp(n, 3))


def cf(n, d):
    out = []
    while d:
        a, n, d = n // d, d, n % d
        out.append(a)
    return out


def convergents(aa):
    p0, p1, q0, q1 = 0, 1, 1, 0
    for a in aa:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        yield p1, q1


def triple_cf(R, S):
    need(R != S and gcd(R, S) == 1, 'primitive distinct ratio')
    H = max(R, S)
    x, w = min(R, S), abs(R - S)
    eps = F(non6(R) * non6(S) * non6(R - S), H)
    need(eps < F(1, 2), 'small normalized price')
    p = 2 if H % 2 == 0 else 3
    pp = 6 // p
    need(H % p == 0 and H % pp != 0, 'one native prime in maximum')
    if x % pp:
        x, w = w, x
    a, b = vp(H, p), vp(x, pp)
    need(a > 0 and b > 0 and gcd(w, 6) == 1, 'other-prime placement')
    zc, xc = H // p**a, x // pp**b
    need(gcd(zc, xc) == 1, 'reduced convergent')
    need(F(xc * w, p**a) == eps, 'exact normalized price')
    aa = cf(pp**b, p**a)
    cv = list(convergents(aa))
    need((zc, xc) in cv, 'Legendre convergent')
    k = cv.index((zc, xc))
    need(k + 1 < len(aa), 'nonterminal approximant')
    c = aa[k + 1]
    need(c > 1 / eps - 2, 'strict large-next-quotient bound')
    mm = cf(max(pp**b, p**a), min(pp**b, p**a))
    need(c in mm[1:], 'non-leading convention after reciprocity')
    return dict(p=p, a=a, pp=pp, b=b, xc=xc, zc=zc, w=w,
                next_pq=c, eps=str(eps))


def orbit(n, cap=100000):
    xx = [n]
    while xx[-1] != 1 and len(xx) <= cap:
        x = xx[-1]
        xx.append((3 * x + 1) // 2 if x % 2 else x // 2)
    need(xx[-1] == 1, 'convergent control reaches one')
    return xx


def local(n, q, t, xx):
    s = sum(x % 2 for x in xx[:t])
    return q * F(3**s, 2**t)


def check_edge(n, q, qp, t, next_t, xx):
    X = xx[t]
    y, yp = local(n, q, t, xx), local(n, qp, t, xx)
    R, S = (qp / q).as_integer_ratio()
    CS = non6(R) * non6(S) * non6(R - S)
    J = y * CS / S
    for z in (y, yp):
        need(z.denominator**2 <= X**3 and 0 < z <= 2 * X,
             'complete current body')
    need(max(y, yp) >= F(X, 2), 'large value')
    need(J**16 <= X**15 and 4 * J < X, 'both complete price bounds')
    z = local(n, qp, next_t, xx)
    need(z.denominator**2 <= xx[next_t]**3 and 0 < z <= 2 * xx[next_t],
         'terminal transport')
    need(non6(q.numerator) % non6(S) == 0, 'same incoming numerator divisor')
    return dict(X=X, y=str(y), yp=str(yp), Jstar=str(J),
                leadings=[y.denominator, yp.denominator],
                terminal_leading=z.denominator, ratio=str(qp/q),
                cf=triple_cf(R, S))


def check_native_price(xx, t, u):
    x, y = xx[t], xx[u]
    L = u - t
    O = sum(z % 2 for z in xx[t:u])
    if not O:
        return False
    need(y % 3 != 0, 'an odd step removes all endpoint ternary content')
    r, rp = vp(x, 2), vp(y, 2)
    s = vp(x, 3)
    a, b = (x >> r)//3**s, y >> rp
    g = gcd(a, b)
    C = 2**L * y - 3**O * x
    need(L > r and C > 0, 'first odd step exists after initial halvings')
    need(vp(C, 2) == r and C % 3 != 0, 'exact native content of affine carry')
    need(C >= 2**r * 3**(O-1), 'first-odd contribution')
    G = gcd(3**O * x, 2**L * y)
    need(G == 2**r * g, 'complete primitive content')
    R, S = 2**L * y // G, 3**O * x // G
    CS = non6(R) * non6(S) * non6(R-S)
    exact_J = F(G, 2**L) * CS
    formula_J = F(a*b*C, 2**L*g*g)
    need(exact_J == formula_J, 'native-adjusted canonical price')
    need(exact_J >= F(3**O*x*b, 3**(s+1)*2**L*g*g), 'native-adjusted price floor')
    return True


def canonical_checks():
    # Canonical two-return witness. It is 3-free, actual, and full depth-two H2.
    v = (2**54 - 1) // 81
    n = 85*v
    xx = orbit(n)
    need(''.join(str(x % 2) for x in xx[:6]) == '110110', 'two actual return blocks')
    need(xx[6] == 85*2**48 and len(xx)-1 == 62, 'explicit convergent tail')
    need(max(vp(x+1, 2) for x in xx) == 2, 'all future odd runs have length at most two')
    need(gcd(n, 3) == gcd(xx[6], 3) == 1, '3-free endpoints')
    need(n % 3 == 1, 'integral ordinary preimage for after-first-odd variant')
    preimage = (4*n-1)//3
    need(preimage % 2 == 1 and (3*preimage+1)//2 == 2*n,
         'ordinary preimage reaches endpoint after two steps')
    q, qp = F(n), F(85*2**54, 81)
    birth = check_edge(n, q, qp, 6, 7, xx)
    g = gcd(n, xx[6])
    M = birth['cf']['next_pq']
    raw_threshold = F(M*3**4*n, 3*2**6)
    need(g == 85 and g*g < raw_threshold, 'counterexample to raw ordinary-gcd requirement')
    birth.update(source=n, endpoint=xx[6], ordinary_gcd=g, raw_required_lower_bound=str(raw_threshold),
                 full_pd_depth=2, first_descent=7, clocks_to_one=62)

    # All small actual source pairs, including all-even boundaries and native endpoints.
    native_checked = 0
    native_general_checked = 0
    for n0 in range(1, 301):
        xs = orbit(n0)
        for t in range(min(25, len(xs)-1)):
            for u in range(t+1, min(t+17, len(xs))):
                good = check_native_price(xs, t, u)
                native_general_checked += good
                native_checked += good and xs[t] % 3 != 0

    need(native_general_checked == 63764 and native_checked == 61307, 'complete actual-pair domain')
    return dict(native_counterexample=birth, full_native_checks=native_general_checked,
                three_free_native_checks=native_checked)


def history_checks():
    # Same current scale, homogeneous multiplier, incoming q and entire future;
    # different actual accumulated-difference support at the acquisition cut.
    histories = [orbit(z) for z in (132, 133)]
    need(histories[0][:4] == [132, 66, 33, 50], 'first actual support history')
    need(histories[1][:4] == [133, 200, 100, 50], 'second actual support history')
    need(histories[0][3:] == histories[1][3:], 'identical actual future')
    common_pair = []
    for source0, history in zip((132, 133), histories):
        need(sum(x % 2 for x in history[:3]) == 1, 'same P=3/8')
        need(F(108) <= 2*source0, 'same initial q is paid at zero')
        common_pair.append(check_edge(source0, F(108), F(320, 3), 3, 4, history))
    need(common_pair[0] == common_pair[1], 'same exact paid pair and future body')
    need(all((histories[0][j]-histories[0][i]) % 5 for j in range(1,4) for i in range(j)),
         'first source has no observed difference divisible by five')
    need((histories[1][1]-histories[1][2]) % 5 == 0, 'second source supplies five')
    need(non6(108) == 1 and non6(F(320,3).numerator) == 5,
         'new support cannot be charged to the initial numerator')

    return dict(sources=[132,133], prefixes=[h[:4] for h in histories],
                incoming_q=108,outgoing_q='320/3',payment=3,terminal=4,
                pair=common_pair[0],new_prime=5)


def dead_root_checks():
    # A fixed original with no first paid edge, despite full H2 and a long
    # prefix minimum. Its entire trajectory is checked, not an H2 prefix proxy.
    r, m = 114, 7
    source = (2**(4*r)*m-19)//11
    need(11*source == 2**456*7-19, 'integer source')
    zz = orbit(source)
    need(''.join(str(x % 2) for x in zz[:456]) == '1110'*114, 'actual expanding prefix')
    first_descent = next(i for i,z in enumerate(zz) if z < source)
    last_paid = max(i for i,z in enumerate(zz) if 2**(2*i) <= z**3)
    need(first_descent == 956 and last_paid == 730 and len(zz)-1 == 3177,
         'exact control timing')
    paid = [i for i,z in enumerate(zz) if 2**(2*i) <= z**3]
    need(paid == list(range(731)), 'all and only cuts zero through730 pay the root')
    need(all(2**450 <= zz[i] < 2**601 for i in paid), 'every root-paid cut in certified empty window')
    need(max(3*vp(z+1, 2)-2*i for i,z in enumerate(zz)) == 9, 'full pd at source')
    # After reaching 1 the cycle has states 1 and 2; the denominator of the
    # same odd q=source stays 2^t, so it can never become body-paid again.
    need(source % 2 == 1 and 2**(2*(len(zz)-1)) > 2**3, 'no post-cycle revival')
    dead = dict(source=str(source), formula='(7*2^456-19)/11',
                full_pd_depth=3, first_descent=first_descent, last_body_paid=last_paid,
                clocks_to_one=len(zz)-1, maximum=str(max(zz)),
                max_bits=max(zz).bit_length(), root_paid_cuts=paid,
                every_root_paid_cut_in_empty_window=True)

    return dead


def cf_controls():
    checked = 0
    for R in range(2, 601):
        for S in range(1, R):
            if gcd(R, S) != 1:
                continue
            CS = non6(R)*non6(S)*non6(R-S)
            if 2*CS < R:
                triple_cf(R, S)
                checked += 1

    need(checked == 46, 'complete primitive-triple sample')
    need(3**306 < 2**485, 'upward-rounded time glide constants')
    need(3**653 < 2**1035, 'upward-rounded height glide constant')
    return dict(primitive_triples=checked)
