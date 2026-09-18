"""Grader's own exact-integer spot check of the [d1] witness and of the
(d) floor/drop derivation. Written independently of the reviewer's code."""
from fractions import Fraction
from math import log2

def v(x):
    n = x + 1; c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c

def T(x): return (3*x + 1)//2 if x % 2 else x//2

def D3(x, horizon=200):
    # brute-force maximum of 3 v(T^k x) - 2k over k <= horizon; the
    # terms tend to -inf (3 log2(3) - 5 < 0), horizon 200 is ample
    # for x <= 3 whose orbit enters {1,2} within 5 steps.
    best = None; y = x
    for k in range(horizon + 1):
        t = 3*v(y) - 2*k
        best = t if best is None or t > best else best
        y = T(y)
    return best

orb = [3]
for _ in range(8): orb.append(T(orb[-1]))
print("orbit of 3:", orb)
for j in (0, 5):
    x = orb[j]
    print(f"index {j}: x={x} v={v(x)} D3={D3(x)} 3v={3*v(x)} pd={D3(x)==3*v(x)}")
xs, xk = orb[0], orb[5]
lhs = xk**24 * (xk+1)**15
rhs = xs**24 * 2**(15*v(xs))
print("[d1] floor x_k^24 (x_k+1)^15 >= x_s^24 2^(15 v_s):", lhs >= rhs, lhs, rhs)
print("log2 form: log2(x_k+1) =", log2(xk+1), " (8/13) R_M(x_s) =", (8/13)*(log2(xs) + 5/8*v(xs)))
print("window funded? Phi(x_k) >= Phi(x_s):", xk**24 * 2**(15*v(xk)) >= xs**24 * 2**(15*v(xs)))
# a second witness on another orbit, chosen by hand: anchor 7 (pd?) -> later 1
orb7 = [7]
for _ in range(20): orb7.append(T(orb7[-1]))
print("orbit of 7:", orb7[:14])
print("pd(7)?", D3(7) == 3*v(7), "D3(7)=", D3(7), "3v(7)=", 3*v(7))
k1 = orb7.index(1)
print("index of 1:", k1, "floor from anchor 7 to 1:", 1**24 * 2**15 >= 7**24 * 2**(15*v(7)))
# (d) drop bound re-derivation check on a funded non-pd pair: 121 -> 182 -> 91
a, b = 121, 91
funded = b**24 * 2**(15*v(b)) >= a**24 * 2**(15*v(a))
Cs = log2(a) + 1 - v(a)
print("121->91 funded:", funded, "Delta log2 =", log2(b)-log2(a), ">= -(5/13) C_s =", -(5/13)*Cs)
# tail-bound certificate 3 L3 - 5 < 0 <=> 3^3 < 2^5 ... exact: 27 < 32
print("3^3 < 2^5:", 27 < 32, "; 3^15 < 2^24:", 3**15 < 2**24)
# 14 -> 7 : 3 Delta v <= 2N fails, ceiling (e) holds
print("14->7: v(14)=", v(14), "v(7)=", v(7), "3dv=", 3*(v(7)-v(14)), "2N=2; (e) exact 2^(v7+1)*1 <= 2*14:", 2**(v(7)+1) <= 2*14)
# eta~_N = 0 window
print("2^10, N=5 odd steps:", sum(1 for x in [1024,512,256,128,64] if x%2))
