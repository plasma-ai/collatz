"""Filter the INF-depth cases to the statement's own hypotheses
(expanding V, positive odd n_0) and verify the witness by hand."""
import sys
sys.argv = ["x"]
from leg import *  # noqa

# 1. Filter
_, inf_cases, _, _ = leg_realizer()
hits = [c for c in inf_cases if c[0] ** len(c[2]) > 2 ** sum(c[2]) and c[5] > 0]
print("INF-depth cases under the statement's hypotheses (expanding, n_0 > 0):", len(hits))
for c in hits:
    print("  ", c)

# 2. Hand-verify the simplest witness: Syr_{3,-1}, V = (1), d = (3,)
a, b, V, depths = 3, -1, [1], (3,)
U, ms, p, q = build_U(V, depths)
r, mod = class_closed_form(U, a, b)
print("\nwitness: Syr_{3,-1}, V=(1), sigma=1, expanding 3>2; d=(3,) -> m=", ms, "U=", U)
print("  exact-U class:", r, "mod", mod, "; least positive member n_0 =", r)
print("  x_W = b/(2^{v_1}-a) =", periodic_point(V, a, b), "; Syr(1) =", syr_step(1, a, b))
print("  brute-force realizers of U among odd n < 2*mod:", [n for n in range(1, 2 * mod, 2) if realizes(n, U, a, b)])
print("  x_{p_1} - x_W =", Fraction(r) - periodic_point(V, a, b), "-> v2 is INF/undefined")
print("  next member n_0 = 17: depth", v2q(Fraction(17) - periodic_point(V, a, b)), ">= m sigma + 1 =", ms[0] * 1 + 1)

# also the N = 2 case for the same map: does any member have x_{p_2} = x_W?
a, b, V, depths = 3, -1, [1, 2], (5, 9)
U, ms, p, q = build_U(V, depths)
r, mod = class_closed_form(U, a, b)
found = []
for k in range(-2000, 2000):
    n0 = r + k * mod
    orb = [Fraction(n0)]
    for _ in range(len(U)):
        orb.append(syr_step(orb[-1], a, b)[1])
    if orb[p[1]] == periodic_point(V, a, b):
        found.append(n0)
print("\nN=2, (3,-1), V=(1,2), d=(5,9): members with x_{p_2} = x_W among k in [-2000,2000):", found)
# the unique 2-adic n with itinerary V^{m_1} c V^infty: solve affine preimage
xw = periodic_point(V, a, b)
prefix = V * ms[0] + [V[0] + 1]
rho, e = rho_and_e(prefix, a, b)
n_inf = (2 ** e * xw - rho) / a ** len(prefix)
print("  2-adic/rational preimage n_inf of x_W along prefix", prefix, "=", n_inf, "(integer?", n_inf.denominator == 1, ")")

# 3. d_1 = 0 edge: m_1 = 0, p_1 = q_1
a, b, V, depths = 3, 1, [1, 2], (0, 4)
U, ms, p, q = build_U(V, depths)
print("\nd=(0,4) on (3,1), V=(1,2): m =", ms, "U =", U, "p =", p, "q =", q, "-> p_1 == q_1:", p[0] == q[0])
rep = realizer_report(V, depths, a, b)
print("  entries:", rep["entries"], "exits:", rep["exits"], "(entry_1 exact m_1 sigma + v_1 = 1; exit_1 = v_1 = 1; both at block 0)")
# negative depth: ceil gives m <= 0
print("  ceil(-5/3) =", -(-(-5) // 3), "-> V^{negative} is undefined; 'depths' must be read as non-negative integers")
