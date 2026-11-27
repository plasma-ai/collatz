"""Exact counterexamples and repairs for the anchor-closure proposal.

Reproducible reports are written only under evidence/output/. Finite checks are author checks only.
No DIV history is asserted. Run with the repository Python environment.
"""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def v2(n):
    need(n != 0, "v2 requires a nonzero argument")
    n = abs(n)
    return (n & -n).bit_length() - 1


def odd(n):
    return abs(n) >> v2(n)


def history(z, length, q=3, beta=1):
    out = [(z, 1, 0)]
    for t in range(length):
        y, a, b = out[-1]
        if y % 2 == 0:
            out.append((q * y // 2, q * a, q * b))
        else:
            out.append(((y + beta) // 2, a, b + beta * 2**t))
        yy, aa, bb = out[-1]
        need(aa * z + bb == 2 ** (t + 1) * yy, "one-source prefix identity")
    return out


def quality(z, row):
    a, b = row
    g = gcd(a, b)
    need(g > 0 and a * z + b != 0, "nonzero row and nonzero evaluated value")
    f = (a // g, b // g)
    n = v2(f[0] * z + f[1])
    return dict(primitive=f, content=g, precision=n,
                Q=Fraction(2**n, abs(f[0]) + abs(f[1])))


def anchor_form(z, a, m, k, M):
    return (m * a, k * 2**M - m * a * z)


def anchor_formula_checks():
    count = 0
    for z in range(2, 80):
        H = history(z, 45)
        for T in range(12):
            y, a, b = H[T]
            d = v2(y)
            C = T + d
            need(H[C + 1][1:] == (H[C][1], H[C][2] + 2**C), "first deposit")
            need(H[C][1:] == (3**d * a, 3**d * b), "first expanding run")
            for M in (T + d, T + d + 5):
                for m in range(-3, 4):
                    for k in (-3, -2, -1, 1, 2, 3):
                        row = anchor_form(z, a, m, k, M)
                        rec = quality(z, row)
                        g = gcd(m * a, k * 2**M)
                        need(g == rec['content'], "full gcd")
                        expected = Fraction(2 ** (M + v2(k)) * odd(g), sum(map(abs, row)))
                        need(rec['Q'] == expected, "primitive quality formula")
                        need(rec['Q'] <= Fraction(z * odd(g), odd(k)) <= z, "integer consumer")
                        if rec['Q'] == z:
                            need(rec['primitive'][1] == 0 and odd(z) == 1,
                                 "exact equality classification")
                        count += 1
    return count


def maximum_counterexamples():
    # Fixed raw M does not constrain the precision AFTER content removal.
    power = quality(2, anchor_form(2, 1, 2**8, 2, 8))
    need(power['Q'] == 2 and power['precision'] == 1, "strict-maximum counterexample")
    z, T, M = 28, 5, 9
    a = history(z, T)[T][1]
    rows = []
    for N in (12, 20, 32, 60):
        p = 2**N // z
        if p % 2 == 0:
            p -= 1
        k = a * 2 ** (N - M)
        row = anchor_form(z, a, p, k, M)
        rec = quality(z, row)
        need(rec['primitive'] == (p, 2**N-z*p), "all odd scalar content removed")
        need(rec['precision'] == N and rec['Q'] < z, "actual high precision")
        rows.append(dict(N=N, m=p, k=k, row=row, **rec))
    need(rows[-1]['Q'] > Fraction(27999, 1000), "fixed-M family approaches z")
    return dict(power_of_two=power, z=z, T=T, M=M, a_T=a, sequence=rows)


def constrained_bank():
    z, T, S, J, L = 28, 6, 3, 2, 11
    H = history(z, 20)
    K = [(-3, 2, 0, 0), (-61, 61, 0, -27)]
    rho = [2 ** (S-t) for t in range(S+1)]
    images = []
    for k in K:
        for j in range(J):
            need(sum(k[t] * H[T+t+j][0] for t in range(S+1)) == 0,
                 "all constrained earlier evaluations vanish")
        images.append(tuple(sum(k[t]*rho[t]*H[T+t+J][1+i] for t in range(S+1))
                            for i in range(2)))
    need(images == [(-34992, -13504), (-710775, -301820)], "reconstructed image")
    (a,b),(c,d) = images
    D = abs(a*d-b*c)
    anchor_a = H[T+J][1]
    ratio = D // (anchor_a * 2**L)
    need(ratio == 215 and D == 962979840, "proper constrained submodule")
    vertical = (0, 2**L)
    ca_num = d*vertical[0]-c*vertical[1]
    cb_num = -b*vertical[0]+a*vertical[1]
    need(ca_num % D or cb_num % D, "unrestricted vertical row is absent")
    f = (1, 2**L-z)
    # HNF=(2187,358604),(0,440320); test an odd lift of a primitive target.
    lift = 962979840 // 2**L
    lifted = tuple(lift*x for x in f)
    ca_num = d*lifted[0]-c*lifted[1]
    cb_num = -b*lifted[0]+a*lifted[1]
    signedD=a*d-b*c
    need(ca_num % signedD == 0 and cb_num % signedD == 0, "odd scalar lift exists")
    cs = (ca_num//signedD, cb_num//signedD)
    v = [cs[0]*K[0][t]+cs[1]*K[1][t] for t in range(S+1)]
    price = sum(rho[t]*abs(v[t]) for t in range(S+1))
    need(v[-1] % 2 and quality(z, lifted)['precision'] == L, "genuine pure target")
    return dict(z=z, T=T, S=S, J=J, L=L, constraints=[
        [H[T+t+j][0] for t in range(S+1)] for j in range(J)],
        images=images, determinant=D, unrestricted_anchor_a=anchor_a,
        relative_index=ratio, absent_row=vertical,
        explicit_odd_lift=dict(primitive=f, scalar=lift, coefficients=cs,
                               original_price=price))


def prefix_content_counterexample():
    H = history(8, 3)
    rows = []
    for t in (1, 2):
        y, a, b = H[t]
        raw = Fraction(2 ** (t + v2(y)), a+b)
        rec = quality(8, (a,b))
        need(rec['Q'] != raw and rec['Q'] == 8, "omitted odd prefix content")
        rows.append(dict(z=8, t=t, raw_quality=raw, **rec))
    return rows


def controls():
    count = 0
    for q,beta,seeds in ((3,1,(2,28,704)),(3,-1,(4,6,9)),(5,1,(4,22,52))):
        for z in seeds:
            H=history(z,32,q,beta)
            for T in range(15):
                y,a,b=H[T]
                need(y != 0, "finite nonzero-depth controls")
                d=v2(y)
                if T+d+1 >= len(H):
                    continue
                need(H[T+d+1][2]-H[T+d][2] == beta*2**(T+d), "signed deposit")
                for k in (-3,-1,1,3):
                    rec=quality(z, anchor_form(z,a,1,k,T+d+4))
                    need(rec['Q'] <= z, "map-independent consumer")
                    count += 1
            if q == 5:
                need(all(y % 3 == 1 for y,_,_ in H), "quinary shifted integer lattice")
    fixed=history(0,8,3,-1)
    need(all(y == 0 and b == 0 for y,_,b in fixed), "minus fixed-point form vanishes")
    return dict(positive_checks=count, minus_fixed_point='z=0; every prefix is a multiple of X')


def long_minimality_shadows():
    # Exact ordinary convergent family, with a globally bounded-depth word.
    rows=[]
    for m in (1,2,3,4):
        A=9**m
        # A finite exact modular search is small for these cases.
        cur=1
        k=None
        for j in range(1,2*3**(2*m-1)+1):
            cur=2*cur % A
            if cur == (-5) % A:
                k=j;break
        need(k is not None, "explicit completion exponent exists")
        while 2**k+5 <= A:
            k += 2*3**(2*m-1)
        z=8**m*((2**k+5)//A)-4
        H=history(z,3*m+k+6)
        need(H[3*m][0] == 2**k+1 and H[3*m+k][0] == 2, "certified eventual cycle")
        need(all(H[t][0] > z for t in range(1,3*m+1)), "arbitrary initial strict ascent")
        depths=[v2(y) for y,_,_ in H]
        need(max(depths) <= 2, "global depth at most two, including certified cycle")
        for j in range(m):
            t=3*j
            need(depths[t] == 2, "shallow anchor")
            need(all(3*depths[u]-2*(u-t) <= 6 for u in range(t,len(H))), "global pd")
        rows.append(dict(m=m,k=k,z_bits=z.bit_length(),strict_ascent_steps=3*m,
                         global_pd_anchors=[3*j for j in range(m)]))
    return rows


def main():
    (Path(__file__).resolve().parent.parent / 'output').mkdir(exist_ok=True)
    result=dict(formula_checks=anchor_formula_checks(),
                maximum_counterexamples=maximum_counterexamples(),
                constrained_bank=constrained_bank(),
                primitive_prefix_counterexamples=prefix_content_counterexample(),
                controls=controls(),minimality_shadows=long_minimality_shadows())
    path=Path(__file__).resolve().parent.parent / 'output' / 'span_controls.json'
    path.write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps(result,indent=2,default=str))


if __name__ == '__main__':
    main()
