"""Integral source coefficients and source-bounded local valuations."""
from fractions import Fraction
from math import gcd

from .core import (F, affine, cycle_word, fmpz_poly, local_certificate,
                   native, necklaces, need, phases, sp)

def valuation(n, q):
    n = abs(int(n))
    need(n != 0, ('zero valuation', q))
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def hensel_row(w, q, m=3):
    """The source determines the lift depth; no guessed jet cutoff."""
    p, k = len(w), w.count('1')
    Q = 1 << p
    relation = fmpz_poly([-Q] + [0]*(k-1) + [1])
    norm = abs(int(F(w).resultant(relation)))
    need(norm and q not in (2,) and k % q and m % q,
         ('unramified source', w, q, norm))
    bound = valuation(norm, q) if norm % q == 0 else 0
    modulus, root = q, m % q
    need((root**k-Q) % modulus == 0, ('initial root', q, w))
    # Lift one digit beyond the norm bound to determine the exact valuation.
    for _ in range(bound):
        digit = (-(root**k-Q)//modulus * pow(k*root**(k-1), -1, q)) % q
        root += digit*modulus
        modulus *= q
        need((root**k-Q) % modulus == 0, ('Hensel digit', q))
    value = int(F(w)(root)) % modulus
    need(value != 0, ('norm bounds root valuation', w, q, bound))
    a = valuation(value, q)
    need(a <= bound, ('valuation bound', w, q, a, bound))
    return dict(prime=q, norm_bound=bound, source_order=a,
                modulus=q**a, root=root % (q**a),
                lifted_modulus=modulus, lifted_root=root)


def quotient(w, m=3, d=1):
    p, k = len(w), w.count('1')
    A, S, Q = affine(w, m)
    X = Fraction(d*S, Q-A)
    coeffs = [Fraction(0)]*k
    coeffs[-1] = X
    f = list(map(int, F(w)))
    for i in range(k-1, 0, -1):
        coeffs[i-1] = m*coeffs[i]+d*f[i]
    need(-m*coeffs[0] == d*f[0]-Q*X, 'quotient constant')
    xs = phases(w, m, d)
    positions = [i for i, c in enumerate(w) if c == '1']
    need(coeffs[::-1] == [2**s*xs[s] for s in positions],
         'quotient coefficients are scaled odd phases')
    need(all(c.denominator == 1 for c in coeffs) == (X.denominator == 1),
         'ordinary closure equivalence')
    derivative=sum(i*f[i]*m**(i-1) for i in range(1,k))
    need(sum(c*m**i for i,c in enumerate(coeffs))==d*derivative+X*k*m**(k-1),
         'exact derivative evaluation of source quotient')
    return coeffs


def jets():
    ws = ['0011001101111', '0101011011011',
          cycle_word(1489, 3, 233), cycle_word(1907, 3, 233)]
    rows = []
    for w in dict.fromkeys(ws):
        p, k = len(w), w.count('1')
        D = 2**p-3**k
        N = gcd(D, int(F(w)(3)))
        d = D//N
        jr = [hensel_row(w, int(q)) for q in sp.factorint(D)]
        candidates = []
        for g in necklaces(p, k):
            condition = all(int(F(g)(j['root'])) % j['modulus'] == 0 for j in jr)
            cert = local_certificate(w, g, D)
            need(condition == (cert is not None), ('jet/HNF mismatch', w, g))
            if condition:
                candidates.append(dict(word=g, maximum=str(max(phases(g, 3, d))),
                                       native=native(g, 3, d)))
        H = quotient(w, d=d)
        h_at_3 = sum(c*3**i for i,c in enumerate(H))
        rows.append(dict(source=w,D=D,N=N,d=d,jets=jr,
                         quotient=list(map(str,H)), quotient_at_3=str(h_at_3),
                         quotient_regular=gcd(int(h_at_3), N)==1,
                         accepted=candidates))
    # Unit terminal repetitions test full rings including non-coprime types.
    terminals=[]
    for n in range(1,7):
        w='10'*n
        H=quotient(w)
        D=2**len(w)-3**w.count('1')
        h3=sum(int(c)*3**i for i,c in enumerate(H))
        terminals.append(dict(n=n,D=D,H=list(map(str,H)),H3=h3,gcd=gcd(D,h3)))
    rows.append(dict(terminals=terminals))
    # This target was produced from the actual source phase 2449 by
    # odd projection to 1223; it is retained here as an exact replay input.
    w,g,d='0011001101111','1111010111000',233
    p,k=len(w),w.count('1')
    R=fmpz_poly([-2**p]+[0]*(k-1)+[1])
    B=fmpz_poly([int(c) for c in quotient(w,d=d)])
    C=fmpz_poly([int(c) for c in quotient(g,d=d)])
    need(not((B*F(g)-C*F(w))%R),'source quotient polynomial certificate')
    need(gcd(int(B(3)),2**p-3**k)==1,'entire unit divisor multiplier')
    rows.append(dict(regular_certificate=dict(source=w,target=g,d=d,
                B=list(map(int,B)),C=list(map(int,C)),B3=int(B(3)),
                D=2**p-3**k)))
    return rows
