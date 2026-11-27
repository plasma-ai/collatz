"""Exact author checks for L2529, carry compression, and the critical source."""
import json
import sys
from math import gcd
from pathlib import Path

from flint import fmpz_poly

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from content_split import content, interpolate
from source_diagnostics import words
from lane_carries import A


def require(ok, message):
    if not ok:
        raise ValueError(message)


def strip(n, multiplier=3):
    n = abs(n)
    for p in (2, multiplier):
        while n and n % p == 0:
            n //= p
    return n


def inspect(eps, h, j=1, multiplier=3):
    k, E = len(eps), sum(eps)
    require(k > j > 0, 'fired column is away from the polynomial cut')
    Q, D = 2**E, 2**E - multiplier**k
    T = [0]
    for e in eps:
        T.append(T[-1] + e)
    H = fmpz_poly([h[i] * 2**T[i] for i in reversed(range(k))])
    W = 2**T[j] * fmpz_poly([0, 1])**(k - 1 - j)
    W *= fmpz_poly([-multiplier, 1])
    after = list(h)
    after[j - 1] -= 2**eps[j - 1]
    after[j] += multiplier
    Hp = fmpz_poly([after[i] * 2**T[i] for i in reversed(range(k))])
    require(H - Hp == W, 'literal single-column difference')
    contents, leading = [], []
    for extra in (0, 1):
        n = k + extra
        anchor = fmpz_poly([-multiplier**extra * Q] + [0] * (n - 1) + [1])
        coefficients = interpolate([int(anchor.resultant(H + z * W))
                                    for z in range(n + 1)])
        for z in (-3, n + 3):
            require(coefficients(z) == anchor.resultant(H + z * W),
                    'exact coefficient reconstruction outside interpolation grid')
        contents.append(strip(gcd(*(int(c) for c in coefficients)), multiplier))
        leading.append(strip(int(coefficients[n]), multiplier))
        require(leading[-1] == abs(D), 'leading coefficient gives the full denominator')
        if j == k-1:
            c = 2**T[j]
            delta = Q*int(H(multiplier))-D*int(H[0])
            require(delta % multiplier == 0, 'trace coefficient is integral')
            target = c**(n-1)*n*(delta//multiplier)*multiplier**extra
            require(abs(int(coefficients[n-1])) == abs(target),
                    'subleading coefficient recovers the closing numerator')
        require(content(anchor, [H, Hp]) == abs(gcd(*(int(c) for c in coefficients))),
                'two-state pencil and difference pencil have the same content')
    g = gcd(abs(D), int(H(multiplier)))
    require(gcd(*contents) == g, 'full exact adjacent-pair content, all prime powers')
    return dict(K=k, E=E, D=D, g=g, contents=contents,
                legal=after[j-1] >= 0 and min(h) >= 0)


def first_legal(eps, f):
    # Doubling eventually makes a non-cut column legal. All intermediates
    # before the first firing are the same positive source scaled by 2^t.
    h = list(f)
    t = 0
    while True:
        for j in (len(h)-1,):
            if h[j-1] >= 2**eps[j-1]:
                return t, j, h
        h = [2*v for v in h]
        t += 1


def floor_checks():
    def evolve(t, eps, b, a=3):
        for e, c in zip(eps, b):
            t = (a*t + c) // 2**e
        return t
    # No constant intercept compresses even this two-letter floor composition.
    eps, b = [1, 2], [2, 2]
    lo, hi = -1000, 1000
    rows = []
    for t in (6, 7):
        v = evolve(t, eps, b)
        lower, upper = 8*v-9*t, 8*(v+1)-9*t-1
        lo, hi = max(lo, lower), min(hi, upper)
        rows.append([t, v, lower, upper])
    require(lo > hi, 'no single affine-floor intercept')
    positive_rows = []
    for t in (2,31):
        v = evolve(t,[2,2,1],[2,2,2])
        positive_rows.append([t,v,32*v-27*t,32*(v+1)-27*t-1])
    require(positive_rows == [[2,4,74,105],[31,26,-5,26]],
            'positive-dissipation mechanical whole-word compression fails too')
    period_cases = []
    for eps, b in (([1,2], [2,2]), ([2,1,2], [1,4,2]), ([2,2], [0,3])):
        Q, k = 2**sum(eps), len(eps)
        residual = [Q*evolve(t, eps, b)-3**k*t for t in range(Q)]
        require(all(evolve(t+Q, eps, b) == evolve(t, eps, b)+3**k
                    for t in range(Q)), 'full exact translation law')
        least = next(d for d in range(1,Q+1)
                     if all(residual[t] == residual[(t+d)%Q] for t in range(Q)))
        require(least == Q, 'residual period cannot be compressed')
        period_cases.append(dict(eps=eps, forcing=b, least_period=least))
    return dict(affine_failure=rows, positive_whole_word_failure=positive_rows,
                exact_period_cases=period_cases)


def controls():
    # Retain physical forcing and multiplier in every actual closing row.
    seeds = [(3,1,1), (3,-1,5), (3,-1,17), (5,1,13), (5,1,17),
             (3,5,23), (3,5,187), (3,59,217), (3,47,65)]
    out = []
    for a,c,seed in seeds:
        # Reconstruct the actual retained cycle, never close a transient prefix.
        path, index, x = [], {}, seed
        for _ in range(10000):
            if x in index:
                cycle = path[index[x]:]
                break
            index[x] = len(path)
            path.append(x)
            b = a*x+c
            require(b > 0, 'positive physical row')
            x = b // (b & -b)
        else:
            raise ValueError('control search cap, no result')
        eps = []
        for i,x in enumerate(cycle):
            b = a*x+c
            e = (b & -b).bit_length()-1
            require(b == 2**e * cycle[(i+1)%len(cycle)], 'actual control closure')
            eps.append(e)
        if len(eps) == 1:
            eps *= 2
        record = inspect(eps, [c]*len(eps), multiplier=a)
        require(record['g'] == abs(record['D']) == gcd(*record['contents']),
                'no physical integer control excluded')
        record.update(multiplier=a, offset=c, seed=seed, cycle=cycle)
        out.append(record)
    return out


def critical():
    from flint import nmod_poly
    k,E,p = 47468,75235,7
    T = [(E*i+k-1)//k for i in range(k+1)]
    eps = [b-a for a,b in zip(T,T[1:])]
    f = [1+int(i in {1,5,6,11}) for i in range(k)]
    h = [4*v for v in f]
    j = k-1
    after = list(h)
    after[j-1] -= 2**eps[j-1]
    after[j] += 3
    require(min(after) >= 0, 'actual critical legal firing')
    H = nmod_poly([h[i]*pow(2,T[i],p)%p for i in reversed(range(k))],p)
    Hp = nmod_poly([after[i]*pow(2,T[i],p)%p for i in reversed(range(k))],p)
    common = H.gcd(Hp)
    degrees = []
    for n in (k,k+1):
        anchor = nmod_poly([(-pow(3,n,p))%p]+[0]*(n-1)+[1],p)
        degrees.append(anchor.gcd(common).degree())
    require(degrees == [0,0], 'critical planted roots removed by one legal firing')
    N = 0
    for i in range(k):
        N = 3*N + f[i]*(1<<T[i])
    D = (1<<E)-3**k
    g = gcd(D,N)
    return dict(K=k,E=E,p=p,marks=[1,5,6,11],doublings=2,fired_column=j,
                anchor_common_degrees=degrees,true_g=str(g))


def main():
    rows = []
    for word, _, _ in words(9):
        if len(word) == 1:
            continue
        _,eps,f = A.normalize(list(word))
        t,j,h = first_legal(eps,f)
        row = inspect(eps,h,j)
        require(row['legal'], 'observation is an actual legal single firing')
        row['doublings'] = t
        rows.append(row)
    # Both directions of the ramification problem, with a partially present
    # true prime power. These are algebraic witnesses, not literal cycles.
    ramified = [inspect([3]*5,[0,0,0,0,5],j=4),
                inspect([2]*4,[0,0,0,5],j=3)]
    require(ramified[0]['contents'] == [25,5], 'neutral ramification needs upper repair')
    require(ramified[1]['contents'] == [5,25], 'upper ramification needs neutral repair')
    result = dict(legal_sources=len(rows), sources=rows, ramified=ramified,
                  controls=controls(), floor_compression=floor_checks(),
                  critical=critical())
    require(len(rows) == 215, 'complete source domain through K=9')
    require(result['critical']['true_g'] == '1', 'critical source true divisor')
    return result


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
