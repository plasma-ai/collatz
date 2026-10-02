import sys
sys.argv = ["x"]
from leg import *  # noqa

# hand-check the N=2 witness on (3,-3): V=(2,1), d=(2,3), n_0 = 53
a, b, V, depths = 3, -3, [2, 1], (2, 3)
U, ms, p, q = build_U(V, depths)
r, mod = class_closed_form(U, a, b)
xw = periodic_point(V, a, b)
print("(3,-3), V=(2,1): expanding 9>8; x_W =", xw, "; Syr orbit of x_W:", [iterate(xw, k, a, b) for k in range(4)], "v-word", vword(xw, 4, a, b))
print("  d =", depths, "m =", ms, "U =", U, "p =", p, "q =", q)
print("  class:", r, "mod", mod, "; least positive member n_0 =", r)
orb = [Fraction(r)]
for _ in range(len(U) + 1):
    orb.append(syr_step(orb[-1], a, b)[1])
print("  orbit values x_0..x_5:", [int(x) for x in orb], "valuations:", vword(r, len(U) + 1, a, b))
print("  entry depths:", [v2q(orb[pi] - xw) for pi in p], "exit depth:", v2q(orb[q[0]] - xw))
print("  x_{p_2} =", orb[p[1]], "== x_W:", orb[p[1]] == xw)

# search: N>=2 witnesses with a + b > 0 via exact affine preimage of x_W
# along prefix V^{m_1} c ... c V^{m_{N-1}} c, integrality + positivity
print("\nsearch for N>=2, a+b>0 witnesses (prefix preimage of x_W integral and positive):")
found = 0
for a, b in [(3, -1), (5, -3), (7, -5), (9, -7), (5, -1), (7, -3), (3, -5), (7, -1), (9, -1), (11, -9)]:
    if a + b <= 0:
        continue
    words = [list(w) for L in (1, 2, 3) for w in product((1, 2, 3), repeat=L)]
    for V in words:
        P, sigma = len(V), sum(V)
        if a ** P <= 2 ** sigma:
            continue
        xw = periodic_point(V, a, b)
        if xw.denominator != 1 or xw <= 0:
            continue
        for N in (2, 3):
            for d1 in range(1, 10):
                for d2 in range(d1 + 1, 16):
                    depths = (d1, d2) if N == 2 else (d1, d2, d2 + 3)
                    U, ms, p, q = build_U(V, depths)
                    prefix = U[:p[-1]]
                    rho, e = rho_and_e(prefix, a, b)
                    n_inf = (2 ** e * xw - rho) / a ** len(prefix)
                    if n_inf.denominator == 1 and n_inf > 0 and n_inf % 2 == 1:
                        r, mod = class_closed_form(U, a, b)
                        assert (int(n_inf) - r) % mod == 0 and realizes(int(n_inf), U, a, b)
                        k = (int(n_inf) - r) // mod
                        if found < 8:
                            print(f"  Syr_({a},{b}) V={tuple(V)} x_W={xw} d={depths} m={ms} U={U}: n_0={int(n_inf)} (= r + {k}*mod, r={r}, mod={mod}); x_(p_N)={iterate(n_inf, p[-1], a, b)} = x_W; depth INF")
                        found += 1
print("  total found:", found)
