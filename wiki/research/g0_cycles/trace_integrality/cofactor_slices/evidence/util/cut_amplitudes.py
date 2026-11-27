"""Exact checks for the cut argument; no source-search census.

Run from the repository with uv run --no-sync python <this file>.
Checks the density reduction, its five exceptional cells, and literal cut
identities on the thirteen retained inputs plus the ordinary fixed cycle.
Every asserted obligation raises on failure.  Generated JSON is disposable output only.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb, gcd
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parents[1]
OUTPUT = HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)


from cancellation import require as check


def data(m, b, word):
    K, A = len(word), sum(word)
    D = (1 << A) - m**K
    ws = []
    prefix = 0
    for i, e in enumerate(word):
        ws.append(m ** (K - 1 - i) * (1 << prefix))
        prefix += e
    x = Q(b * sum(ws), D)
    xs = []
    for e in word:
        xs.append(x)
        x = (m * x + b) / (1 << e)
    check(x == xs[0], "rational closure")
    return D, ws, xs


def partial(m, b, word, mask):
    D, ws, _ = data(m, b, word)
    k = Q(b * sum(w for w, c in zip(ws, mask) if c), D)
    ks = []
    for e, c in zip(word, mask):
        ks.append(k)
        k = (m * k + b * c) / (1 << e)
    check(k == ks[0], "partial closure")
    return ks


def period(word):
    K = len(word)
    return next(t for t in range(1, K + 1)
                if K % t == 0 and all(word[i] == word[i % t] for i in range(K)))


def exact_density_check():
    viable = []
    cells_checked = 0
    for K in range(2, 1201):
        p = 3**K
        # The least A with 2^A > 3^K is exactly bit_length(3^K).
        for A in range(p.bit_length(), 2 * K):
            D = (1 << A) - p
            Bnum = (1 << (A - K)) * (p - (1 << K))
            if Bnum**2 > D**2 * (p + (1 << A)):
                viable.append((K, A))
            cells_checked += 1
    check(viable == [(3, 5), (5, 8), (8, 13), (10, 16), (17, 27)],
          "five surviving density cells")
    # (sqrt(3)/2)^K < 1/(720*K^(133/10)), K >= 1201:
    # exact tenth powers at the base and an induction on K.
    K = 1201
    check(4 ** (5 * K) > 3 ** (5 * K) * 720**10 * K**133,
          "tail base at 1201")
    check(4**5 * K**133 > 3**5 * (K + 1)**133,
          "tail induction multiplier")
    out = []
    for K, A in viable:
        D = (1 << A) - 3**K
        term = [[pow(3, K - 1 - i, D) * pow(2, s, D) % D
                 for s in range(A)] for i in range(K)]
        hits = []
        count = 0

        def visit(i, s, r, prefixes):
            nonlocal count
            if i == K:
                count += 1
                if r == 0:
                    hits.append(prefixes)
                return
            for t in range(s + 1, A - K + i + 1):
                visit(i + 1, t, (r + term[i][t]) % D, prefixes + (t,))

        visit(1, 0, pow(3, K - 1, D), (0,))
        check(count == comb(A - 1, K - 1), "complete positive word enumeration")
        check(not hits, "no ordinary word in exceptional cell")
        out.append(dict(K=K, A=A, D=D, words=count, ordinary=hits))
        print("exceptional cell", out[-1], flush=True)
    return dict(density_cells=cells_checked, exceptional=out,
                tail_base=1201, tail_certified=True)


def controls_check():
    inp = HERE / "assets/inputs.json"
    sources = json.loads(inp.read_text()) + [dict(m=3, b=1, e=[2])]
    out = []
    period_only = []
    for source in sources:
        m, b, word = source['m'], source['b'], source['e']
        K, A = len(word), sum(word)
        D, ws, xs = data(m, b, word)
        check(all(x.denominator == 1 for x in xs), "retained integer source")
        nvalid = nadmitted = nsplit = 0
        intervals = {}
        for bits in product((0, 1), repeat=K - 1):
            mask = (0,) + bits
            if not any(mask):
                continue
            ks = partial(m, b, word, mask)
            if all(k.denominator == 1 for k in ks):
                nsplit += 1
            for z in range(1 - max(word), max(word)):
                if z == 0:
                    continue
                target = [word[i] + z * (mask[(i + 1) % K] - mask[i])
                          for i in range(K)]
                if min(target) < 1:
                    continue
                nvalid += 1
                _, _, ys = data(m, b, target)
                admitted = all(y.denominator == 1 for y in ys)
                g = gcd(abs(D), abs(b) * ((1 << abs(z)) - 1))
                pred = sum(w for w, c in zip(ws, mask) if c) % (abs(D) // g) == 0
                check(admitted == pred, "full-modulus admission")
                for i in range(K):
                    recombined = ((Q(2)**z * ks[i] + xs[i] - ks[i])
                                  if not mask[i] else
                                  ks[i] + Q(2)**(-z) * (xs[i] - ks[i]))
                    check(recombined == ys[i], "exact recombination")
                if not admitted:
                    continue
                nadmitted += 1
                # Positive normalized amplitudes for either sign of b,D.
                scaled = [Q(g, abs(b)) * abs(k) for k in ks]
                comps = [Q(g, abs(b)) * abs(x - k) for x, k in zip(xs, ks)]
                check(all(k.denominator == 1 for k in scaled + comps),
                      "integral sign-corrected amplitudes")
                starts = [i for i in range(K) if mask[i] != mask[i - 1]]
                nblocks = len(starts)
                for j, start in enumerate(starts):
                    end = starts[(j + 1) % nblocks]
                    after = starts[(j + 2) % nblocks]
                    L, Lnext = (end - start) % K, (after - end) % K
                    N = sum(word[(end + t) % K] for t in range(Lnext))
                    other, same = ((comps[end], scaled[end]) if mask[start]
                                   else (scaled[end], comps[end]))
                    check(other % (m**L) == 0 and same % (1 << N) == 0,
                          "block factors")
                    check(abs(xs[end]) >= Q(abs(b), g) * (m**L + (1 << N)),
                          "sign-corrected block bound")
                r = nblocks // 2
                intervals[r] = intervals.get(r, 0) + 1
                if r == 1:
                    Bnum = (1 << (A - K)) * (m**K - (1 << K))
                    check(g*g*Bnum*Bnum > D*D*(m**K + (1 << A)),
                          "single-interval necessary bound")
                if period(target) < period(word) and max(map(abs, ys)) >= max(map(abs, xs)):
                    period_only.append(dict(m=m, b=b, source=word, S=mask,
                                            z=z, target=target,
                                            oldmax=str(max(map(abs,xs))),
                                            newmax=str(max(map(abs,ys)))))
        out.append(dict(m=m,b=b,e=word,D=D,valid=nvalid,admitted=nadmitted,
                        integer_splits=nsplit,intervals=intervals))
    return dict(sources=out, period_only=period_only)


def correction_witnesses():
    word = [2,1,2,1,2,2]
    mask = [0,1,1,0,0,1]
    family=[]
    for z in (-1,0,1):
        target=[word[i]+z*(mask[(i+1)%6]-mask[i]) for i in range(6)]
        _,_,ys=data(3,295,target)
        check(all(y.denominator==1 for y in ys),'rank witness integral')
        family.append(dict(z=z,e=target,states=list(map(int,ys)),
                           rank=[period(target),int(max(ys))]))
    check([f['rank'] for f in family] == [[3,2891],[6,2471],[6,3755]],
          'period decrease without maximum decrease')
    ks=partial(3,-1,[1,2],[0,1])
    check(ks == [Q(2),Q(3)],'negative determinant amplitude witness')
    return dict(period_exception=family,
                signed_normalization=dict(m=3,b=-1,e=[1,2],S=[1],D=-1,
                                          unsigned_k_at_zero=[-2,-3]))


def main():
    started = time.monotonic()
    results = dict(density=exact_density_check(), controls=controls_check(),
                   corrections=correction_witnesses())
    results['seconds'] = time.monotonic() - started
    (OUTPUT / 'cut_amplitudes.json').write_text(json.dumps(results, indent=2) + '\n')
    print(json.dumps(results['controls'],indent=1))
    print('seconds', results['seconds'])


if __name__ == "__main__":
    main()
