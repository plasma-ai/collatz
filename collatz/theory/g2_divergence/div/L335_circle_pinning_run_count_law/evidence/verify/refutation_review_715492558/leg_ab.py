"""Reviewer leg for L335 (a) and (b): exact rationals, own implementation.

(a): recompute images, gap, seam identities, seam preimage, b_j/gamma_j
     interface, gamma parity/valuation for j = 2..200.
(b): FORWARD refinement of the coding partition (cells tracked with their
     affine f^m and image interval) -- structurally different from the
     author's backward preimage chain.  Computes the exact cell count and
     the number of distinct itineraries for j = 2..16, m <= 20 (the whole
     census range the statement quotes), then scans further for
     information.  Cross-checks the split points against the backward
     chain f^{-k}(gamma) and tests whether gamma_j is ever f-periodic.
"""
from fractions import Fraction as F
import sys

def gamma(j): return F(2**(j+2) - 1, 3)
def b(j): return (2**(j+2) - 2)//3
def emin(L): m = L-1; return m + m//2
def lstar(j):
    L = 2
    while emin(L) < j+1: L += 1
    return L
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c

# ---------- (a) ----------
bad = []
for j in range(2, 201):
    g = gamma(j); lo = F(2**j); hi = F(2**(j+1))
    # (i) images
    low_img = (F(3*lo+1, 2), hi)             # [ , )
    high_img = (lo, F(3*hi+1, 4))
    if not (lo < low_img[0] < hi and lo <= high_img[0] and high_img[1] < hi): bad.append((j,'i'))
    # (ii) gap
    gl, gr = high_img[1], low_img[0]
    if not (gl == 3*2**(j-1) + F(1,4) and gr == 3*2**(j-1) + F(1,2) and gr - gl == F(1,4)): bad.append((j,'ii'))
    # (iii) seam
    if not (F(3*g+1, 2) == hi and F(3*g+1, 4) == lo): bad.append((j,'iii-seam'))
    if not (F(2**(j+1)-1, 3) < lo): bad.append((j,'iii-lowpre'))
    # (iv)
    bj = b(j)
    if not (bj < g <= bj+1): bad.append((j,'iv-bracket'))
    if (g == bj+1) != (j % 2 == 0): bad.append((j,'iv-parity'))
    if (g.denominator == 1) != (j % 2 == 0): bad.append((j,'iv-int'))
    if j % 2 == 0:
        gi = int(g)
        if gi % 2 != 1: bad.append((j,'iv-odd'))
        if v2(3*gi+1) != j+2 or (3*gi+1) >> (j+2) != 1: bad.append((j,'iv-v2'))
    # for all odd x != gamma in B_j: x <= b_j iff x < gamma (algebraic; brute force small j)
    if j <= 14:
        for x in range(2**j+1, 2**(j+1), 2):
            if F(x) == g: continue
            if (x <= bj) != (x < g): bad.append((j,'iv-dichotomy',x))
print("(a) j=2..200 exact:", "OK" if not bad else bad[:10])

# ---------- (a)(iv) integer interface, exhaustive, full run length ----------
def syr(x):
    y = 3*x+1; v = v2(y); return y >> v, v
def letter(j, x): return 1 if x < gamma(j) else 2
def fmap(j, x): return F(3*x+1, 2) if x < gamma(j) else F(3*x+1, 4)
iface_bad = []
for j in range(2, 15):
    lo, hi = 2**j, 2**(j+1)
    for x in range(lo+1, hi, 2):
        p = x
        while True:
            q, v = syr(p)
            if lo <= q < hi:           # run continues
                if v != letter(j, F(p)) or F(q) != fmap(j, F(p)):
                    iface_bad.append((j, x, p, v)); break
                p = q
            else:
                break
print("(a)(iv) integer step = f and letter = region letter while run continues, exhaustive j=2..14, full run length:",
      "OK" if not iface_bad else iface_bad[:5])

# ---------- (b) forward refinement ----------
def forward_partition(j, m):
    """Cells [a,b) of the m-step coding partition with words; f^m affine on
    each cell (A x + B), image [p, q) tracked exactly."""
    g = gamma(j); lo = F(2**j); hi = F(2**(j+1))
    cells = [(lo, hi, F(1), F(0), ())]  # a, b, A, B, word ; image = [A a+B, A b+B)
    splits = []
    for step in range(m):
        new = []
        for a, bb, A, B, w in cells:
            p, q = A*a + B, A*bb + B
            assert lo <= p and q <= hi, (j, step, p, q)
            pieces = []
            if q <= g:
                pieces.append((a, bb, 1))
            elif p >= g:
                pieces.append((a, bb, 2))
            else:
                xs = (g - B)/A
                assert a < xs < bb
                splits.append((step, xs))
                pieces.append((a, xs, 1)); pieces.append((xs, bb, 2))
            for a2, b2, let in pieces:
                if let == 1: A2, B2 = A*F(3,2), B*F(3,2) + F(1,2)
                else:        A2, B2 = A*F(3,4), B*F(3,4) + F(1,4)
                new.append((a2, b2, A2, B2, w + (let,)))
        cells = new
    return cells, splits

def backward_chain(j, m):
    g = gamma(j); lo = F(2**j); hi = F(2**(j+1))
    pts = [g]; cur = g
    for k in range(1, m):
        x1 = F(2*cur - 1, 3); x2 = F(4*cur - 1, 3)
        cands = [x for x in (x1,) if lo <= x < g] + [x for x in (x2,) if g <= x < hi]
        assert len(cands) <= 1
        if not cands: return pts, k   # chain died at level k
        cur = cands[0]; pts.append(cur)
    return pts, None

sharp_bad = []; bound_bad = []; xcheck_bad = []
table = {}
for j in range(2, 17):
    for m in range(1, 21):
        cells, splits = forward_partition(j, m)
        words = set(c[4] for c in cells)
        p = len(words)
        table[(j, m)] = (len(cells), p)
        if len(cells) > m+1 or p > m+1: bound_bad.append((j, m, len(cells), p))
        if j >= 3 and p != m+1: sharp_bad.append((j, m, p))
        if m == lstar(j) - 1 and p != m+1: sharp_bad.append(('Lstar', j, m, p))
        # cross-check split points against the backward chain
        chain, died = backward_chain(j, m)
        split_pts = set(x for _, x in splits)
        if split_pts != set(chain[:m]) - ({chain[0]} if False else set()) and split_pts != set(chain):
            xcheck_bad.append((j, m, len(split_pts), len(chain)))
print("(b) forward refinement, j=2..16, m<=20: bound |cells|,p <= m+1:", "OK" if not bound_bad else bound_bad[:5])
print("(b) sharpness datum (j=3..16 all m<=20; plus m=L*(j)-1 for j=2..16):", "OK" if not sharp_bad else sharp_bad[:10])
print("(b) split points == backward chain f^{-k}(gamma):", "OK" if not xcheck_bad else xcheck_bad[:5])
print("(b) j=2 row (cells, p):", [table[(2, m)] for m in range(1, 8)])
# chain death / periodicity scan for information
info = []
for j in range(2, 61):
    g = gamma(j); lo = F(2**j); hi = F(2**(j+1))
    cur = g; k = 0; died = None; per = None
    seen = {g: 0}
    for k in range(1, 401):
        x1 = F(2*cur - 1, 3); x2 = F(4*cur - 1, 3)
        cands = [x for x in (x1,) if lo <= x < g] + [x for x in (x2,) if g <= x < hi]
        if not cands: died = k; break
        cur = cands[0]
        if cur == g: per = k; break
    info.append((j, died, per))
print("(b) chain death level / gamma f-period (None = neither within 400 pullbacks), j=2..60:")
print("   deaths:", [(j, d) for j, d, p in info if d is not None])
print("   periods:", [(j, p) for j, d, p in info if p is not None])
# p_j(m) for larger m at fixed j -- where does equality first fail (informational)?
fails = []
for j in range(3, 17):
    for m in range(21, 61):
        cells, _ = forward_partition(j, m)
        p = len(set(c[4] for c in cells))
        if p != m+1: fails.append((j, m, p)); break
print("(b) first m in 21..60 with p_j(m) < m+1 (informational, outside the quoted datum):", fails)
