"""Exact ordinary-prefix evidence for original terminal-phase pairs.

Run from the repository root with uv run --no-sync python <this path>.
Integer and Fraction arithmetic only. The default checks the six stated
floor-prefix fixtures, odd sources 3..8191, named witnesses, literal
terminal paths, complete future pd labels, padding, ternary lifts and
native control maps. All horizons fail closed. Runtime is seconds to a
minute. These finite checks neither prove a cofinal supplier nor L528.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser

SOURCES = (27, 31, 111, 2815, 1109431399, 228422086992862187335987)


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def val(x, p):
    need(x != 0, "valuation requires a nonzero argument")
    x = abs(x)
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def step(x, p=3, sign=1):
    return (p * x + sign) // 2 if x % 2 else x // 2


def deposit(word, p=3, sign=1):
    c = 0
    for j, e in enumerate(word):
        if e:
            c = p * c + sign * 2**j
    return c


def orbit_envelope(n):
    xs, seen = [], {}
    x = n
    while x not in seen:
        need(len(xs) < 10000, "ordinary cycle not certified within limit")
        seen[x] = len(xs)
        xs.append(x)
        x = step(x)
    start = seen[x]
    cycle = xs[start:]
    depth = [val(x + 1, 2) for x in xs]
    envelope = [0] * len(xs)
    for i in range(start, len(xs)):
        envelope[i] = max(
            3 * val(cycle[(i - start + j) % len(cycle)] + 1, 2) - 2 * j
            for j in range(len(cycle))
        )
    for i in range(start - 1, -1, -1):
        envelope[i] = max(3 * depth[i], envelope[i + 1] - 2)
    return xs, depth, envelope


def clear(z, p=3, sign=1):
    word = []
    path = [z]
    while z.denominator != 1:
        need(len(word) < 10000, "rational clearing limit exhausted")
        e = z.numerator % 2
        word.append(e)
        z = (p * z + sign) / 2 if e else z / 2
        path.append(z)
    return int(z), tuple(word), path


@lru_cache(None)
def rows(n):
    xs, depths, envelopes = orbit_envelope(n)
    x, y, s, r, cu, ch = step(n), (n - 1) // 2, 1, 0, 1, 0
    result = []
    for t in range(1000):
        if x < n:
            return result
        need(t + 1 < len(xs), "floor prefix reached a cycle")
        need(x == xs[t + 1], "ordinary prefix indexing")
        a = s - r
        if a > 0:
            center = F(y) - F(x, 3**a)
            if center > 0:
                m, word, path = clear(center)
                k = len(word)
                cv = 3**a * ch + 2**t * deposit(word)
                g_const = 2 * cv - 3**s
                need(sum(word) == a and m > 0, "first-integer clearing")
                need(g_const == cu + 2**(t + k + 1) * m, "whole original row")
                need(3**s * n + cu == 2**(t + 1) * x, "actual affine prefix")
                need(cu % 2 == 1 and cu % 3 != 0, "prefix constant units")
                if k > val(x, 2):
                    need(val(3**s * n + g_const, 2) == t + 1 + val(x, 2),
                         "clearing loses the proposed extra precision")
                result.append(dict(t=t, N=t+1, X=x, Y=y, s=s, r=r,
                                   C=cu, K=t+k, k=k, M=m, word=word,
                                   center=center, peak=max(path),
                                   depth=depths[t+1], D=envelopes[t+1]))
        f, e = x % 2, y % 2
        if f:
            cu = 3 * cu + 2**(t + 1)
        if e:
            ch = 3 * ch + 2**t
        x, y, s, r = step(x), step(y), s + f, r + e
    raise ArithmeticError("first-descent limit exhausted")


@lru_cache(None)
def terminal(m):
    x, word, seen = m, [], set()
    while x != 1:
        need(x not in seen and len(word) < 10000, "terminal path to one not certified")
        seen.add(x)
        word.append(x % 2)
        x = step(x)
    return len(word), sum(word), len(word) - 2 * sum(word)


def primitive(n, a, b):
    g = gcd(a, b)
    if g == 0:
        return None
    a, b = a // g, b // g
    if a < 0:
        a, b = -a, -b
    e = a * n + b
    need(e != 0, "nonzero coefficient row unexpectedly vanishes in finite fixture")
    nu = val(e, 2)
    return a, b, nu, F(2**nu, abs(a) + abs(b))


def pair(n, u, v, phase=False):
    ki = u['K'] + (terminal(u['M'])[2] if phase else 0)
    kj = v['K'] + (terminal(v['M'])[2] if phase else 0)
    d = kj - ki
    dp, dm = max(d, 0), max(-d, 0)
    o = v['s'] - u['s']
    delta = 2**dp - 2**dm * 3**o
    cnum = v['C'] - 3**o * u['C']
    need(cnum % 2**u['N'] == 0, "intervening deposit integral")
    c = cnum // 2**u['N']
    a = 3**u['s'] * delta
    b = delta * u['C'] - 2**(u['N'] + dm) * c
    e = 2**(u['N'] + dp) * u['X'] - 2**(v['N'] + dm) * v['X']
    need(a * n + b == e, "original pair evaluation")
    if o == 0:
        need(d == c == a == b == 0, "pure-halving clearing pair is zero")
        return None
    need(o > 0 and delta % 3 != 0, "nonzero pair odd count")
    rho = min(u['s'], val(b, 3)) if b else u['s']
    g = gcd(a, b)
    gamma = gcd(delta, c)
    gamma //= 2**val(gamma, 2)
    need(g == 3**rho * gcd(delta, 2**(u['N'] + dm) * c), "complete gcd")
    need(e != 0 and rho == min(u['s'], val(e, 3)), "evaluated ternary content")
    p = primitive(n, a, b)
    need(p[3] == F(2**val(e, 2) * 3**rho * gamma, abs(a)+abs(b)),
         "exact primitive quality")
    if u['X'] % 2 and v['X'] % 2:
        kappa_i, kappa_j = ki - u['t'], kj - v['t']
        expected = (u['N'] + min(dp, v['N']-u['N']+dm)
                    if kappa_i != kappa_j else v['N'] + val(u['X']-v['X'], 2))
        need(val(e, 2) == expected, "odd-cut dyadic valuation")
    q = length = 0
    if u['M'] == v['M']:
        for f, ebit in zip(reversed(u['word']), reversed(v['word'])):
            if f != ebit:
                break
            q += f
            length += 1
        need(q <= rho, "literal suffix content")
    return dict(primitive=p, rho=rho, gamma=gamma, q=q, suffix=length,
                delta=delta, C=c)


def shallow(u, v):
    return all(z['D'] == 3*z['depth'] and z['depth'] <= 3 for z in (u, v))


def same_landing_census(sources):
    counts = Counter()
    for n in sources:
        for u, v in combinations(rows(n), 2):
            if u['M'] != v['M']:
                continue
            p = pair(n, u, v)
            if p is None:
                counts['zero'] += 1
                continue
            counts['pairs'] += 1
            for tag, flag in [('extra', p['rho'] > p['q']), ('gamma', p['gamma'] > 1)]:
                counts[tag] += flag
                counts['pd_' + tag] += flag and shallow(u, v)
            counts['pd'] += shallow(u, v)
    return tuple(counts[k] for k in ('pairs', 'pd', 'extra', 'gamma', 'pd_extra', 'pd_gamma', 'zero'))


def balanced_census():
    totals, transitions, suffixes, collisions = [], 0, 0, []
    for n in SOURCES:
        rr = rows(n)
        count = pd = zeros = 0
        for u, v in combinations(rr, 2):
            p = pair(n, u, v, True)
            ri, bi, _ = terminal(u['M'])
            rj, bj, _ = terminal(v['M'])
            b = max(bi, bj)
            li, lj = ri + 2*(b-bi), rj + 2*(b-bj)
            ai, aj = 3**(u['s']+b), 3**(v['s']+b)
            ci = 3**b*u['C'] + 2**(u['K']+li+1)
            cj = 3**b*v['C'] + 2**(v['K']+lj+1)
            extended = primitive(n, 2**(v['K']+lj)*ai-2**(u['K']+li)*aj,
                                 2**(v['K']+lj)*ci-2**(u['K']+li)*cj)
            need(extended == (None if p is None else p['primitive']), "literal balancing")
            if p is None:
                zeros += 1
                continue
            count += 1
            pd += shallow(u, v)
            if u['M'] == v['M'] and u['Y'] == v['Y']:
                length, q = p['suffix'], p['q']
                wi = u['word'][:-length] if length else u['word']
                wj = v['word'][:-length] if length else v['word']
                dp, dm = max(len(wj)-len(wi), 0), max(len(wi)-len(wj), 0)
                j = 2**dp*(3**sum(wi)*u['Y']+deposit(wi))-2**dm*(3**sum(wj)*v['Y']+deposit(wj))
                need(3**q*j == 2**dp*u['X']-2**dm*v['X'] and j != 0,
                     "same-phase integer separation")
                suffixes += 1
        totals.append((count, pd, zeros))
        for u, v in zip(rr, rr[1:]):
            if v['t'] != u['t']+1:
                continue
            ki, kj = u['k']+terminal(u['M'])[2], v['k']+terminal(v['M'])[2]
            ui, uj = F(u['X'])/F(2)**ki, F(v['X'])/F(2)**kj
            delta = kj+1-ki
            if u['X'] % 2:
                need(uj == (3*ui+F(2)**(-ki))/F(2)**delta, "signed odd clock recurrence")
            else:
                need(delta == 0 and ui == uj, "even clock invariance")
            transitions += 1
        chosen = [u for u in rr if u['X'] % 2 and shallow(u, u)]
        need(len({u['X'] for u in chosen}) == len(chosen), "distinct collision states")
        if len(chosen) < 3:
            collisions.append((len(chosen), 0, 0, 0))
            continue
        kappas = {u['t']: u['k']+terminal(u['M'])[2] for u in chosen}
        spread = max(kappas.values())-min(kappas.values())
        pmax = max(F(3**u['s'], 2**u['N']) for u in chosen)
        lam = max(F(u['X']*2**u['N'], 3**u['s']) for u in chosen)
        cbound = 1+max(F(u['C'], 3**u['s']) for u in chosen)
        need(2*len(chosen)-1 <= lam*pmax, "finite distinct-state price")
        precision = 0
        while precision+1 <= min(u['s'] for u in chosen) and 2*3**precision < len(chosen):
            precision += 1
        need(precision > 0, "nonempty forced precision")
        modulus = 3**precision
        lower = F(3**precision)/(cbound*pmax*(1+2**spread))
        hits = 0
        for u, v in combinations(chosen, 2):
            if (u['X']*pow(2, -kappas[u['t']], modulus)-v['X']*pow(2, -kappas[v['t']], modulus)) % modulus:
                continue
            p = pair(n, u, v, True)
            need(p is not None and p['rho'] >= precision and p['primitive'][3] >= lower,
                 "fully priced residue collision")
            hits += 1
        collisions.append((len(chosen), precision, spread, hits))
    need(totals == [(1403,319,28),(1009,204,26),(129,27,7),(0,0,0),(140,39,13),(0,0,0)],
         "complete balanced fixture counts, including zero cases")
    need(transitions == 130 and suffixes == 244, "clock and suffix coverage")
    need(collisions == [(22,3,24,18),(17,2,20,33),(5,1,2,4),(0,0,0,0),(6,1,8,15),(0,0,0,0)],
         "all seventy collision checks, with empty cases")


def witnesses():
    need(tuple(7*(3**(3*a+2)-1)//22-1 for a in (6,16)) == SOURCES[-2:], "actual Z-family sources")
    for n, ti, tj, rho, gamma in [(27,4,8,2,1),(27,5,8,1,5),(4591,21,26,10,1),(6811,30,35,3,1)]:
        by_t = {u['t']: u for u in rows(n)}
        p = pair(n, by_t[ti], by_t[tj])
        need(p['rho'] == rho and p['gamma'] == gamma, "numerical-content witness")
        if n == 6811:
            need(shallow(by_t[ti], by_t[tj]) and p['primitive'][3] == F(2199023255552,411980477),
                 "simultaneous pd dyadic and ternary gain")
        if n == 4591:
            need(p['delta'] == -49 and p['C'] == 85 and p['q'] == 1, "nonliteral ternary witness")
    by_t = {u['t']: u for u in rows(27)}
    p = pair(27, by_t[10], by_t[14], True)
    need(shallow(by_t[10], by_t[14]) and p['primitive'] == (1215,-37,15,F(8192,313)),
         "balanced original witness")
    p = pair(27, by_t[18], by_t[22])
    need(p['primitive'] == (295245,416993,23,F(4194304,356119)), "same-landing reference witness")
    need(by_t[36]['center'] == F(116479,59049) and by_t[36]['peak'] == F(368,9)
         and by_t[36]['M'] == 7, "clearing corridor counterexample")
    triple = [by_t[t] for t in (6,7,9)]
    weights = (-160,-28,27)
    need(all(u['M'] == 1 for u in triple) and sum(w*2**u['K'] for w,u in zip(weights,triple)) == 0,
         "three-row terminal cancellation")
    need((sum(w*3**u['s'] for w,u in zip(weights,triple)), sum(w*u['C'] for w,u in zip(weights,triple)))
         == (-729,19683), "pair nonvanishing does not extend to triples")
    r31 = {u['t']:u for u in rows(31)}
    need(r31[15]['M'] == 1 and r31[16]['M'] == 13, "landing has no automatic forward transport")
    for word in [(0,1,1,0,0),(0,0,0,0,1)]:
        need(F(3**sum(word)+deposit(word),32) == F(19,32), "formal prefix collision")


def padding_and_lifts():
    rr = {u['t']:u for u in rows(27)}

    def extended(u, length):
        x, b = u['M'], 0
        for _ in range(length):
            b += x % 2
            x = step(x)
        return (3**(u['s']+b), 3**b*u['C']+2**(u['K']+length+1)*x,
                u['K']+length, x)

    def combine(u, v):
        need(u[3] == v[3], "common terminal state")
        return primitive(27,2**v[2]*u[0]-2**u[2]*v[0],2**v[2]*u[1]-2**u[2]*v[1])

    base = combine(extended(rr[18],0),extended(rr[22],0))
    for length in (1,2,3,8,32,100):
        need(combine(extended(rr[18],length),extended(rr[22],length)) == base, "common padding is primitive-neutral")
    for cycles in (0,1,2,3,4,8,16,32):
        for side in (0,1):
            u, v = extended(rr[4],2*cycles if side == 0 else 0), extended(rr[8],2*cycles if side == 1 else 0)
            p = combine(u,v)
            need(p is not None, "unequal-padding original evaluation")
            g = gcd(2**v[2]*u[0]-2**u[2]*v[0],2**v[2]*u[1]-2**u[2]*v[1])
            need(cycles == 0 or g % 3 != 0, "unequal odd counts remove original ternary content")
    for n, ti, tj in [(4591,21,26),(6811,30,35),(27,18,22),(31,28,49)]:
        rrn = {u['t']:u for u in rows(n)}
        u, v = rrn[ti], rrn[tj]
        p = pair(n,u,v)
        for power in (1,p['q'],p['rho'],p['rho']+1):
            modulus, order = 3, 2
            beta = v['X']*pow(u['X'],-1,3**power) % (3**power)
            exponent = 0 if beta % 3 == 1 else 1
            for _ in range(1,power):
                modulus *= 3
                options = [exponent+j*order for j in range(3) if pow(2,exponent+j*order,modulus) == beta % modulus]
                need(len(options) == 1, "unique ternary exponent lift")
                exponent, order = options[0], order*3
            need(((v['k']-u['k']-exponent) % order == 0) == (power <= p['rho']), "exact content lift and first failed digit")


def controls():
    totals = []
    for p, sign in [(5,1),(3,-1)]:
        count = 0
        for n in (5,13,17,23,31):
            x,y,s,r,c = step(n,p,sign),(n-1)//2,1,0,sign
            rr = []
            for t in range(45):
                if x < n:
                    break
                a = s-r
                if a > 0 and F(y)-F(x,p**a) > 0:
                    m,w,_ = clear(F(y)-F(x,p**a),p,sign)
                    need(sum(w) == a, "native control clearing")
                    rr.append(dict(t=t,K=t+len(w),s=s,C=c,M=m,X=x))
                f,e = x % 2,y % 2
                if f:
                    c = p*c+sign*2**(t+1)
                x,y,s,r = step(x,p,sign),step(y,p,sign),s+f,r+e
            for u,v in combinations(rr,2):
                if u['M'] != v['M']:
                    continue
                o,ni = v['s']-u['s'],u['t']+1
                dp,dm = max(v['K']-u['K'],0),max(u['K']-v['K'],0)
                delta = 2**dp-2**dm*p**o
                numerator = v['C']-p**o*u['C']
                need(numerator % 2**ni == 0, "native intervening deposit")
                cseg = numerator//2**ni
                aa,bb = p**u['s']*delta,delta*u['C']-2**(ni+dm)*cseg
                if aa == bb == 0:
                    continue
                need(o > 0 and delta % p != 0, "native nonzero pair")
                rho = min(u['s'],val(bb,p)) if bb else u['s']
                need(gcd(aa,bb) == p**rho*gcd(delta,2**(ni+dm)*cseg), "native full content")
                need(aa*n+bb == 2**(ni+dp)*u['X']-2**(v['t']+1+dm)*v['X'], "native evaluation")
                count += 1
        totals.append(count)
    need(totals == [114,0], "native five-map panel and empty signed panel")
    for p,sign,n,last,expected in [(3,-1,5,4,(-3,15)),(5,1,13,8,(15,-195))]:
        x,s,c = n,0,0
        original = []
        for t in range(last):
            if x % 2:
                s,c = s+1,p*c+sign*2**t
            x = step(x,p,sign)
            original.append((p**s,c))
        ai,bi = original[0]
        aj,bj = original[-1]
        aa,bb = 2**(last-1)*ai-aj,2**(last-1)*bi-bj
        need((aa,bb) == expected and aa*n+bb == 0, "cycle controls require divergence hypothesis")


def normalized_price_scan():
    powers = [3**j for j in range(2001)]
    checked, best_num, best_den = 0, 0, 1
    for n in range(3,200002,2):
        x,y,a = step(n),(n-1)//2,1
        for _ in range(2000):
            p,q = powers[max(a,0)],powers[max(-a,0)]
            numerator,denominator = abs(q*x-p*y),p*q*n
            need(numerator < denominator, "finite normalized original price")
            checked += 1
            if numerator*best_den > best_num*denominator:
                best_num,best_den = numerator,denominator
            if x <= 2 and y <= 2:
                break
            f,e = x % 2,y % 2
            x,y,a = step(x),step(y),a+f-e
        else:
            raise ArithmeticError("price scan did not reach both certified tails")
    need(checked == 8404714 and F(best_num,best_den) == F(2,9), "price scan coverage and exact maximum")
    # Both tails lie in {1,2}. For either sign of a, normalized R<=2.
    # This proves R<n there. For n>=9 it also gives R/n<=2/9;
    # explicitly close the two smaller originals' complete paired cycles.
    for n in (3,5,7):
        x,y,a = step(n),(n-1)//2,1
        seen = set()
        for _ in range(2000):
            state = (x,y,a)
            if state in seen:
                break
            seen.add(state)
            p,q = powers[max(a,0)],powers[max(-a,0)]
            need(F(abs(q*x-p*y),p*q*n) <= F(2,9), "small complete price tail")
            f,e = x % 2,y % 2
            x,y,a = step(x),step(y),a+f-e
        else:
            raise ArithmeticError("small paired cycle not certified")


def clearing_return_split():
    checked = 0
    for n in range(3,1024,2):
        x,y,s,r,cu,ch = step(n),(n-1)//2,1,0,1,0
        for t in range(1000):
            a = s-r
            if a > 0 and F(y)-F(x,3**a) > 0:
                m,word,_ = clear(F(y)-F(x,3**a))
                k = len(word)
                cv = 3**a*ch+2**t*deposit(word)
                const = 2*cv-3**s
                value = 3**s*n+const
                need(sum(word) == a and gcd(3**s,const) == 1, "primitive first clearing")
                need(const == cu+2**(t+k+1)*m and value == 2**(t+1)*(x+2**k*m), "exact cleared row")
                if k <= val(x,2):
                    xx,yy,aa = x,y,a
                    for _ in range(k):
                        aa += xx % 2-yy % 2
                        xx,yy = step(xx),step(yy)
                    need(aa == 0 and xx == x//2**k and yy == m+xx, "actual lag-zero return")
                else:
                    need(val(value,2) == t+1+val(x,2) and const > cu, "exact original precision loss")
                checked += 1
            if x <= 2 and y <= 2:
                break
            f,e = x % 2,y % 2
            if f:
                cu = 3*cu+2**(t+1)
            if e:
                ch = 3*ch+2**t
            x,y,s,r = step(x),step(y),s+f,r+e
        else:
            raise ArithmeticError("clearing split did not reach certified tails")
    need(checked == 8665, "complete small clearing panel")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    tasks = [
        ("six original same-landing fixtures", lambda: need(same_landing_census(SOURCES) == (632,107,199,60,35,12,74), "fixture content census")),
        ("all odd originals 3 through 8191", lambda: need(same_landing_census(range(3,8192,2)) == (19595,4956,6087,2299,1532,570,3764), "ordinary content census")),
        ("balanced paths, complete pd labels, 130 clock transitions, 244 suffixes and 70 collisions", balanced_census),
        ("explicit original-source and zero-line witnesses", witnesses),
        ("six common paddings, sixteen unequal paddings and sixteen exponent lifts", padding_and_lifts),
        ("native control maps and actual cycle rows", controls),
        ("8665 first clearings: actual lag return or exact precision loss", clearing_return_split),
        ("8404714 normalized-price cuts and complete small tails", normalized_price_scan),
    ]
    for name, run in tasks:
        try:
            run()
        except (ArithmeticError, ValueError, RuntimeError) as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
