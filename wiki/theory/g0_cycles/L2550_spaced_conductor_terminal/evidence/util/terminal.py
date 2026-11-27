"""Exact finite checks for balanced minimax and the conductor-divisor terminal.

Run from the repository root. This is author evidence, not independent review.
"""
import itertools
import json
import math
from pathlib import Path


def need(test, label):
    if not test:
        raise AssertionError(label)


def ceildiv(a, b):
    return -(-a // b)


def cycle(w, m=3):
    k, a = len(w), sum(w)
    d = 2**a - m**k
    need(d > 0, "positive determinant")
    s, n = 0, 0
    for j, v in enumerate(w):
        n += m**(k-1-j) * 2**s
        s += v
    out = []
    start = n
    for v in w:
        out.append(n)
        need(n % 2 == 1, "odd numerator")
        n, r = divmod(m*n+d, 2**v)
        need(r == 0 and n % 2 == 1, "exact odd successor")
    need(n == start, "literal seam")
    return d, out


def balanced(k, a):
    return tuple(ceildiv((j+1)*a, k)-ceildiv(j*a, k) for j in range(k))


def minimax_checks():
    count = 0
    for m in (3, 5):
        for k in range(1, 8):
            for a in range(k, min(3*k, 14)+1):
                if 2**a <= m**k:
                    continue
                b = balanced(k, a)
                d, nb = cycle(b, m)
                need(nb[0] == max(nb), "ceiling phase is balanced maximum")
                for cuts in itertools.combinations(range(1, a), k-1):
                    points = (0,)+cuts+(a,)
                    w = tuple(points[j+1]-points[j] for j in range(k))
                    s = list(itertools.accumulate(w, initial=0))
                    j = min(range(k), key=lambda i: k*s[i]-a*i)
                    rot = w[j:]+w[:j]
                    sr = list(itertools.accumulate(rot, initial=0))
                    need(all(sr[i] >= ceildiv(i*a, k) for i in range(k+1)), "cyclic minimum discrepancy")
                    _, nr = cycle(rot, m)
                    need(nr[0] >= nb[0], "termwise minimum")
                    count += 1
    return count


def host_pairs(c, kmax, primes):
    hits = []
    for k in range(1, kmax+1):
        # x_min >= 1/c, so 2^a <= (3+c)^k. Exact endpoints.
        amax = ((3+c)**k).bit_length()-1
        amin = (3**k).bit_length()
        for a in range(amin, amax+1):
            dd = 2**a-3**k
            for p in primes:
                if dd % p == 0:
                    val, ddp = 0, dd
                    while ddp % p == 0:
                        val += 1
                        ddp //= p
                    hits.append((p, k, a, val))
    return hits


def run():
    k, a = 29, 46
    b = balanced(k, a)
    d, ns = cycle(b)
    need(d == 1738366812781, "determinant")
    pp = (39409, 44110909)
    need(math.prod(pp) == d, "factorization")
    need(all(all(p % j for j in range(2, math.isqrt(p)+1)) for p in pp), "primality")
    need(math.gcd(d, ns[0]) == 1, "full conductor")
    sn = sorted(ns)
    need(sn[0] >= d and min(y-x for x,y in zip(sn,sn[1:])) >= 2*d, "H_sp")
    need(len(set(ns)) == k, "primitive source")
    need(all(d % (2**e-3) for e in range(3,(d+3).bit_length())), "no period-one divisor escape")
    hits = host_pairs(d, k, pp)
    need(hits == [(39409,9,354,1),(39409,18,708,1),(39409,27,1062,1),
                  (39409,29,46,1),(44110909,29,46,1)], "all conductor-divisor hosts")
    # At exceptional hosts, Y_min < 3 because 2^(354/9) > 3+d/3.
    need(2**354*3**9 > (9+d)**9, "host minimum < 3")
    y = 1
    path = [y]
    for _ in range(27):
        z = 3*y+d
        y = z//(z & -z)
        path.append(y)
        need(y != 1, "no return through unique possible odd minimum")
    # For ordinary targets, x_min < 387 for all primitive k <= 29.
    for j in range(1, 30):
        amin = (3**j).bit_length()
        need(2**amin*387**j > (3*387+1)**j, "integer minimum bound")
    longest = 0
    for n in range(1, 387, 2):
        seen = set()
        while n != 1:
            need(n not in seen, "ordinary orbit reaches 1")
            seen.add(n)
            z = 3*n+1
            n = z//(z & -z)
        longest = max(longest, len(seen))
    # Test bounded-degree repair of the polynomial class, not c^infinity.
    degree_tests = []
    for degree in (2, 3, 4):
        hh = host_pairs(d**degree, k, pp)
        higher = [row for row in hh if row[3] > 1]
        need(not higher, "bounded-degree conductor collapses to squarefree D")
        degree_tests.append(dict(degree=degree, host_count=len(hh), prime_power_hosts=higher))
    # Positive multiplier-five control: balanced minimax destroys integrality.
    dc,nc = cycle(balanced(3,7),5)
    need(dc == 3 and max(nc) == 97 and math.gcd(dc,nc[0]) == 1, "five17 minimax control")
    result = dict(word=b,D=d,numerators=ns,minimum=sn[0],maximum=sn[-1],
                  minimum_gap=min(y-x for x,y in zip(sn,sn[1:])),
                  exact_minimax_test_words=minimax_checks(),host_pairs=hits,
                  exceptional_host_path=path,integer_longest_steps=longest,
                  degree_tests=degree_tests)
    (Path(__file__).resolve().parents[1] / 'output' / 'terminal.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('numerators','exceptional_host_path')},indent=2))


if __name__ == '__main__':
    run()
