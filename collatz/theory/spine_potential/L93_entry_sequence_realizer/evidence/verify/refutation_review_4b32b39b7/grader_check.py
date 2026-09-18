"""Grader's independent spot-checks of the L93 review (standard library only).

1. Refutation witness 1 (sign remark): (-3,1), V=(1,2): x_W computed from
   scratch by solving the fixed-point equation of the two-block composite,
   NOT via the rho formula; check expanding, unit, sign, and that x_W's
   v-word is V repeated.
2. Refutation witness 2 (positivity): (3,-7), V=(1), d=(1,2): build U,
   find the exact-U class by brute force (no closed form), take least
   positive member, print orbit, check depth clauses and sign.
3. Load-bearing step (V1): brute-force check on the Syracuse map (3,1) and
   (-3,1) for all words of length <= 4 over {1,2,3}: exactly one class
   mod 2^{e+1}, nonempty -- by enumerating a symmetric window.
4. Load-bearing step ENTRY/EXIT: replay the author's demo (1,2) at
   d=(10,20,40) and a grader-chosen case (3,1) V=(1,1,2) d=(3,5,8,13) on
   EVERY member in a window, check >= m sigma+1 > d, interior exactness,
   exit = v_1.
5. Positive-a positivity: is Syr_{a,b} positivity-preserving iff a>0, a+b>0?
   check small odd n on a few maps.
"""
from fractions import Fraction
from itertools import product

def v2(n):
    assert n != 0
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v

def syr(n, a, b):
    t = a*n + b
    if t == 0:
        return None, None
    v = v2(t.numerator) if isinstance(t, Fraction) else v2(t)
    return (t / 2**v if isinstance(t, Fraction) else t // 2**v), v

def vword(n, L, a, b):
    out = []
    for _ in range(L):
        n, v = syr(n, a, b)
        if n is None:
            out.append(None); break
        out.append(v)
    return out

def realizes(n, word, a, b):
    return vword(n, len(word), a, b) == list(word)

# ---- 1. sign remark witness
a, b, V = -3, 1, (1, 2)
# fixed point of x -> ((a*((a x + b)/2^1) + b)/2^2): x = (a^2 x + a b + 2 b)/2^3
# => x (8 - a^2) = a b + 2 b => x = b(a+2)/(8 - a^2)
xw = Fraction(b*(a+2), 8 - a**2)
print("[1] (-3,1) V=(1,2): expanding a^P>2^sigma:", a**2 > 2**3, " x_W =", xw,
      " odd unit:", xw.numerator % 2 == 1 and xw.denominator % 2 == 1,
      " b>0:", b > 0, " x_W<0:", xw < 0, " v-word:", vword(xw, 6, a, b))
print("     statement says 'negative exactly when b > 0' -> ",
      "FALSE on this witness" if (xw < 0) != (b > 0) else "holds")
# also check with a > 0 maps whether the remark holds broadly
bad = []
for (aa, bb) in [(3,1),(3,-1),(5,1),(5,-3),(7,5),(3,-5),(3,-7),(-3,1),(-3,-1),(-5,3)]:
    for P in (1,2,3):
        for VV in product((1,2,3), repeat=P):
            s = sum(VV)
            if aa**P <= 2**s: continue
            # rho via definition
            e, rho = 0, 0
            for j in range(P):
                rho += bb * aa**(P-1-j) * 2**e; e += VV[j]
            x = Fraction(rho, 2**s - aa**P)
            assert vword(x, 2*P, aa, bb) == list(VV)*2
            if (x < 0) != (bb > 0):
                bad.append((aa, bb, VV, x))
print("     sign-remark failures over 10 maps, periods<=3:", len(bad), " maps involved:", sorted({(t[0],t[1]) for t in bad}))

# ---- 2. positivity witness
a, b, V, depths = 3, -7, (1,), (1, 2)
sigma = sum(V); ms = [-(-d//sigma) for d in depths]; c = V[0]+1
U = []
for i, m in enumerate(ms):
    if i: U.append(c)
    U += list(V)*m
e = sum(U); mod = 2**(e+1)
hits = [n for n in range(-2*mod+1, 2*mod, 2) if realizes(n, U, a, b)]
print("[2] (3,-7) V=(1) d=(1,2): U =", U, " mod 2^%d" % (e+1), " residues:", sorted({h % mod for h in hits}), " count in 4 periods:", len(hits))
n0 = min(h for h in hits if h > 0)
xw = Fraction(b, 2**V[0] - a)
orb = [n0]; n = n0
for _ in range(len(U)+1):
    n, v = syr(n, a, b); orb.append(n)
print("     x_W =", xw, " n0 =", n0, " window orbit:", orb)
INF = 10**9
def depth(n, xw):
    t = n*xw.denominator - xw.numerator
    return INF if t == 0 else v2(t)
P = len(V); p = 0; ok = True
for i, m in enumerate(ms):
    de = depth(orb[p], xw)
    print(f"     entry i={i}: block p_i={p}, x_p={orb[p]}, depth={de}, need >= {m*sigma+1} > {depths[i]}:", de >= m*sigma+1 > depths[i])
    if i < len(ms)-1:
        q = p + m*P
        dx = depth(orb[q], xw)
        print(f"     exit  i={i}: block q_i={q}, x_q={orb[q]}, depth={dx}, need == v_1={V[0]}:", dx == V[0])
        p = q + 1
print("     'every orbit value is a positive integer' ->", "FALSE" if any(x <= 0 for x in orb[:len(U)+1]) else "holds")

# ---- 3. (V1) brute force
for (aa, bb) in [(3,1), (-3,1), (3,-7)]:
    n_ok = 0
    for L in (1,2,3,4):
        for w in product((1,2,3), repeat=L):
            e = sum(w); mod = 2**(e+1)
            hits = [n for n in range(-mod+1, mod, 2) if realizes(n, w, aa, bb)]
            assert hits, (aa, bb, w)
            assert len({h % mod for h in hits}) == 1, (aa, bb, w, hits)
            assert len(hits) == 2, (aa, bb, w, hits)
            n_ok += 1
    print(f"[3] (V1) on ({aa},{bb}): {n_ok} words, all exactly one nonempty class mod 2^(e+1)")

# ---- 4. ENTRY/EXIT replay on every member in a window
def replay(a, b, V, depths, window=range(-4, 5)):
    P, sigma, v1 = len(V), sum(V), V[0]
    ms = [-(-d//sigma) for d in depths]; c = v1+1
    U = []
    for i, m in enumerate(ms):
        if i: U.append(c)
        U += list(V)*m
    e = sum(U); mod = 2**(e+1)
    # find the class by letter-by-letter lifting (grader's own)
    r, ee = 1, 0
    for k in range(1, len(U)+1):
        pre = U[:k]; enew = sum(pre)
        cands = [r + t*2**(ee+1) for t in range(2**U[k-1]) if realizes(r + t*2**(ee+1), pre, a, b)]
        assert len(cands) == 1, (pre, cands)
        r, ee = cands[0] % 2**(enew+1), enew
    ee_, rho = 0, 0
    for j in range(P):
        rho += b*a**(P-1-j)*2**ee_; ee_ += V[j]
    xw = Fraction(rho, 2**sigma - a**P)
    profiles = set()
    for k in window:
        n0 = r + k*mod
        if n0 == 0: continue
        assert realizes(n0, U, a, b)
        if n0 == xw: print(f'     note: member {n0} IS x_W (integer periodic point); entry depth infinite, N={len(ms)}')
        orb = [n0]; n = n0
        for _ in range(len(U)+1):
            n, v = syr(n, a, b); orb.append(n)
        p = 0; ents = []; exs = []
        for i, m in enumerate(ms):
            de = depth(orb[p], xw)
            assert de >= m*sigma+1 > depths[i], (n0, i, de)
            if i < len(ms)-1:
                assert de == m*sigma+v1, (n0, i, de)
                assert n0 != xw
                q = p + m*P
                dx = depth(orb[q], xw); assert dx == v1, (n0, i, dx)
                exs.append(dx); p = q+1
            ents.append(de)
        profiles.add((tuple(ents[:-1]), tuple(exs)))
    return r, mod, ents, exs, profiles
for case in [((3,1),(1,2),(10,20,40)), ((3,1),(1,1,2),(3,5,8,13)), ((3,-7),(1,2),(1,)), ((-3,1),(1,2),(4,9)), ((5,1),(2,),(4,9,11))]:
    (a,b), V, d = case
    r, mod, ents, exs, prof = replay(a, b, V, d)
    print(f"[4] ({a},{b}) V={V} d={d}: least member {r} mod 2^{mod.bit_length()-1}; entries={ents} exits={exs}; one profile across window: {len(prof)==1}")

# ---- 5. positivity preservation
for (aa, bb) in [(3,1),(3,-1),(5,1),(3,-5),(3,-7),(-3,1)]:
    neg = [n for n in range(1, 200, 2) if aa*n+bb != 0 and aa*n+bb < 0]
    print(f"[5] ({aa},{bb}): a>0 and a+b>0: {aa>0 and aa+bb>0}; positive odd n<200 with Syr(n)<0: {neg[:5]}")
