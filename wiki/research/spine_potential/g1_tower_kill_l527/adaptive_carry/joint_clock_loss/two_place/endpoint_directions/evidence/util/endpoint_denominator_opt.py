"""Exact endpoint optimization at prescribed denominator outside part.

Source M=1, q0=0, d=2^s*r, r prime to six, s<N, w=v3(m*d+u)<S.
For each (s,w,r), the positive integer quotient b is optimized without a
height cutoff. This is not an optimizer over all centers or all r.
"""
from checks import require
from fractions import Fraction as F
import json
import math
import sys
from endpoint_centers import LOCAL, JOINT, H, build, lg, price, val

def valid(b, mod):
    return b > 0 and math.gcd(b, mod) == 1

def neighbors(num, den, mod):
    f = num // den
    out = set()
    left = f
    while left > 0 and (not valid(left, mod)):
        left -= 1
    if left > 0:
        out.add(left)
    right = max(1, f + 1)
    while not valid(right, mod):
        right += 1
    out.add(right)
    return out

def cell(m, N, S, s, w, r, p3):
    d = (1 << s) * r
    A = 1 << N - s
    B = p3[S - w] * r
    c = p3[w]
    mod = 3 * r * (2 if s else 1)
    bs = {1}
    for num, den in [(d * (m - 1), c), (d * (m + 1), c), (B, A)]:
        bs.update(neighbors(num, den, mod))
    vals = []
    for b in bs:
        if not valid(b, mod):
            continue
        u = c * b - m * d
        q = A * b - B
        require(q and math.gcd(u, d) == 1 and (math.gcd(q, 6) == 1), 'endpoint_denominator_opt: q and math.gcd(u, d) == 1 and (math.gcd(q, 6) == 1)')
        W = 2 * max(abs(u), d) * abs(q)
        vals.append((W, b, u, d, q))
    return (min(vals), len(vals))

def exhaustive_small_check():
    cells = vectors = 0
    for N in range(1, 5):
        for S in range(1, 5):
            p3 = [3 ** k for k in range(S + 1)]
            for m in [1, 5, 13]:
                for r in [1, 5]:
                    for s in range(N):
                        for w in range(S):
                            answer, count = cell(m, N, S, s, w, r, p3)
                            A = 1 << N - s
                            B = p3[S - w] * r
                            d = (1 << s) * r
                            c = p3[w]
                            mod = 3 * r * (2 if s else 1)
                            bound = max(d * (m + 1) // c, B // A) + 2 * mod + 10
                            brute = None
                            for b in range(1, bound + 1):
                                if valid(b, mod):
                                    W = 2 * max(abs(c * b - m * d), d) * abs(A * b - B)
                                    brute = W if brute is None else min(brute, W)
                                    vectors += 1
                            require(brute == answer[0], 'endpoint_denominator_opt: brute == answer[0]')
                            q = F(answer[2], answer[3])
                            rec = price(1, m, N, S, F(0), q)
                            require(int(rec['paid']) == answer[0], "endpoint_denominator_opt: int(rec['paid']) == answer[0]")
                            require(val((m + q).numerator, 3) == w, 'endpoint_denominator_opt: val((m + q).numerator, 3) == w')
                            cells += 1
    return dict(cells=cells, brute_vectors=vectors)

def optimize(m, N, S, rs):
    p3 = [3 ** k for k in range(S + 1)]
    best = None
    per_r = []
    for r in rs:
        require(math.gcd(r, 6) == 1, 'endpoint_denominator_opt: math.gcd(r, 6) == 1')
        rb = None
        count = 0
        for s in range(N):
            for w in range(S):
                z, c = cell(m, N, S, s, w, r, p3)
                count += c
                if rb is None or z[0] < rb[0][0]:
                    rb = (z, s, w)
        z, s, w = rb
        q = F(z[2], z[3])
        rec = price(1, m, N, S, F(0), q)
        require(int(rec['paid']) == z[0], "endpoint_denominator_opt: int(rec['paid']) == z[0]")
        row = dict(r=r, s=s, w=w, b=str(z[1]), price=rec, cells=N * S, candidates=count)
        if best is None or z[0] < int(best['price']['paid']):
            best = row
        per_r.append(row)
        print('N', N, 'r', r, 'exact-class minimum J/N', rec['J'] / N, flush=True)
    return dict(N=N, S=S, bank=str(m), best=best, per_r=per_r)

def main():
    sys.set_int_max_str_digits(1000000)
    result = dict(small=exhaustive_small_check())
    print('small exact optimizer check', result['small'], flush=True)
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    edges = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
    ms, ns, ss, us, ts = build(1, edges)
    result['source_one'] = []
    for j in [8, 16, 32]:
        rs = [1, 5, 7, 11, 13, 25, 35] if j <= 16 else [1]
        result['source_one'].append(dict(j=j, **optimize(ms[j], ns[j], ss[j], rs)))
    (LOCAL / 'endpoint_denominator_opt.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
