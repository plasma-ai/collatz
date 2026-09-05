---
name: theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_proof
desc: |
  Proof of L171: existence of both Koenigs clocks by telescoped
  limits with explicit quadratic tail lemmas on the end segments;
  preconditions by the three-zone certificate; the floor and dip
  chain by certified interval enclosures of E at three exact dyadic
  pins, decided as strict exact-rational endpoint comparisons.
tags: []
sources: []
created: 2026-07-23T22:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_proof

[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|..]]

***

Notation as on the claim page. Throughout, f = f_C, and g is the
mirror conjugate at the repelling end,

    g(u) := f(u - 1) + 1 = u + 1/4 + ((2u - 1)/4) cos(pi u),

with g(0) = 0 and g'(0) = 3/2 exactly (cos(pi(u-1)) = -cos(pi u),
and the endpoint values are the four symbolic trigonometric inputs
cos(-pi) = -1, sin(-pi) = 0, cos 0 = 1, sin 0 = 0); g' and g'' are
pure shifts of f' and f''. Everything quantitative below is
certified by the interval arithmetic of `evidence/main.py`: exact
dyadic-rational interval endpoints, outward rounding, and strict
endpoint comparisons -- no float enters any decided inequality.

**Step 0: endpoint exactness.** f(0) = 0, f(-1) = -1, f'(0) = 1/2,
f'(-1) = 3/2 hold exactly, by substituting the symbolic
trigonometric values into f(x) = x + 1/4 - ((2x+1)/4) cos(pi x) and
f'(x) = 1 - cos(pi x)/2 + (pi(2x+1)/4) sin(pi x). The same
substitution with cos(pi n) = (-1)^n gives f(n) = n/2 for even n
and f(n) = (3n+1)/2 for odd n: f restricts to the shortcut map T on
the integers, so [-1, 0] is a connection between two integer fixed
points, with multipliers read off the integer data (even branch
slope 1/2 at 0, odd branch slope 3/2 at -1).

**Step 1: preconditions (the connection is clean).** Certified by
subdivided interval evaluation in the evidence:

- f' > 0 on [-1, 0], with certified inf f' >= 0.303 (mean-value
  form per piece, which is quadratically tight at the interior
  minimum of f'). Hence f is an increasing analytic diffeomorphism
  of [-1, 0] and g is injective on [0, 1].
- f > id on (-1, 0), in three zones. Near 0: the attracting tail
  lemma below gives f(x) - x >= |x|(1 - RHO) with RHO < 1. Near -1:
  the repelling tail lemma gives g(u) - u >= u(GP_END - 1) with
  GP_END > 1. Middle zone [-63/64, -1/64]: the x-terms of the
  literal formula cancel exactly, f(x) - x = (1 - (2x+1)
  cos(pi x))/4, and subdivided evaluation certifies a positive
  lower bound (~ 0.008).

So the only fixed points in [-1, 0] are the endpoints, every
forward orbit of x in (-1, 0) increases to 0, and every backward
orbit decreases to -1: the canonical heteroclinic connection.

**Step 2: the attracting clock, with tail control.** Let
R_END = 2^-6 and M2 >= sup |f''| on [-R_END, 0] (certified ~
2.4674; note f''(-1 - x) = f''(x), an exact symmetry about -1/2
checked as an enclosure smoke, which is why the repelling constant
below coincides). Taylor with Lagrange remainder at 0 (f(0) = 0,
f'(0) = 1/2) gives, for u in [-R_END, 0],

    |f(u) - u/2| <= (M2/2) u^2,

so f(u)/u lies in [Q_LO, RHO] := [1/2 - M2 R_END/2,
1/2 + M2 R_END/2] with certified 0 < Q_LO and RHO < 1: the end
segment is forward-invariant and orbits contract geometrically.
The Koenigs limit phi_0(x) = lim 2^n f^n(x) therefore exists and is
negative on (-1, 0), with phi_0(x)/x -> 1 at 0, and the telescoped
logarithm along the exact forward orbit x_k,

    log(-phi_0(x)) = N log 2 + log(-x_N) + sum_{k>=N} log(2 f(x_k)/x_k),

has each tail term bounded, via |2 f(u)/u - 1| <= M2 |u|, by
the quantity -log(1 - M2 |u|); for |x_N| <= r the whole tail is
at most

    T(r) = M2 r / ((1 - RHO)(1 - M2 r)).

The evidence evaluates s0(x) = log(-phi_0(x))/(-log 2) by iterating
a certified enclosure of the orbit to the stop radius r = 2^-64
(full mode also 2^-96) and adding [-T(r), T(r)] outward. The
functional equation s0(f(x)) = s0(x) + 1 is immediate from
phi_0(f(x)) = phi_0(x)/2 (shift the defining limit by one step).

**Step 3: the repelling clock, with tail control and verified
pullback.** Mirror: M2G >= sup |g''| on [0, R_END] (certified,
equal to M2 by the symmetry above), and for u in [0, R_END]

    |g(u) - (3/2) u| <= (M2G/2) u^2,

so g' >= GP_END := 3/2 - M2G R_END > 1 on the end segment (~
1.4614): backward steps contract by SIGMA = 1/GP_END < 1 and stay
in the segment. The repelling Koenigs limit
phi_1(x) = lim (3/2)^M (f^{-M}(x) + 1) exists and is positive on
(-1, 0), and the telescoped logarithm along the backward orbit
u_{k+1} = g^{-1}(u_k), u_0 = x + 1,

    log phi_1(x) = M log(3/2) + log u_M + sum_{k>=M} log((3/2) u_{k+1}/u_k),

has each tail term bounded via u_k = g(u_{k+1}) and
|g(v)/((3/2)v) - 1| <= (M2G/3) v by the quantity
-log(1 - (M2G/3) u_{k+1}); summing the geometric decay gives, for u_M <= r,

    T1(r) = (y/(1 - y)) (SIGMA/(1 - SIGMA)),   y = (M2G/3) r.

Backward steps are enclosed by a parametrized interval Newton
operator: for a candidate box V with certified g' > 0 on V and a
point m of V, N(V) = m - (g(m) - U)/g'(V); STRICT containment
N(V) inside V proves that every u in U has exactly one g-preimage
in V and that all of them lie in N(V) (existence: were there no
sign change of g - u across V, monotonicity would force N(V)
outside V, so the intermediate value theorem applies; uniqueness:
g is strictly increasing on V; enclosure: the mean value form
g(m) - u = g'(xi)(m - v) with xi between m and v, both in V).
Injectivity of g on [0, 1] (Step 1) identifies the enclosed root as
THE canonical backward orbit point. Candidates are seeded by a
low-precision Newton iteration and inflated until the containment
VERIFIES; failures raise -- nothing is silently absorbed. s1(x) =
log(phi_1(x))/log(3/2) then evaluates like s0, and
s1(f(x)) = s1(x) + 1 from phi_1(f(x)) = (3/2) phi_1(x).

**Step 4: E is well defined, invariant, continuous.** E = s0 - s1
on (-1, 0), with E(f(x)) = E(x) by the two functional equations.
Both clocks are analytic and strictly increasing on (-1, 0) (the
Koenigs linearizers have nonvanishing derivative there: the
normalized germ derivative is 1 at the fixed point, and the
functional equations propagate nonvanishing along orbits), so E is
continuous; invariance makes it 1-periodic in either clock, and
osc(E) is a basepoint-free invariant of f alone. (The evidence
checks both functional equations and E-invariance as enclosure
smokes at the basepoint.)

**Step 5: the certificate.** Certified enclosures of E at the
three exact dyadic pins (widths ~ 1.3e-18 at working precision 224
bits, stop radius 2^-64; full mode reproduces every decided
comparison at 320 bits, stop radius 2^-96):

    E(-1/2)  ~ 4.7231320169141865...
    E(X_HI)  ~ 4.7231793690039720...   (s0-time ~ 0.9667 from -1/2)
    E(X_LO)  ~ 4.7191945704609651...   (s0-time ~ 0.4625 from -1/2)

The statement's inequalities are strict comparisons of exact
rational endpoints of these enclosures:

- (ii) osc(E) >= E(X_HI) - E(X_LO) >= lower(E(X_HI)) -
  upper(E(X_LO)) >= 0.00398479854300 > 3.984e-3. In particular
  osc(E) > 0 and E is not constant. QED (ii).
- (iii) E(-1/2) - E(X_LO) >= 0.00393744645322 > 3.93e-3 and
  E(X_HI) - E(-1/2) >= 0.0000473520897855 > 4.7e-5, both strictly
  positive: the dip chain E(X_LO) < E(-1/2) < E(X_HI). Multiplying
  by the certified enclosure of log(3/2) gives the anchored-modulus
  values of the statement, positive at X_LO and negative at X_HI.
  QED (iii).

The frozen decimals are floor-truncated quotables PROVEN <= the
certified enclosure endpoints by exact rational comparison --
nearest-rounded displays are never transcribed into ">=" claims.

**Why the enclosures can be this tight.** Two structural devices,
both load-bearing: the cancellation-free rewrite
f(x) = x(1 - cos(pi x)/2) + sin^2(pi x/2)/2 (exact by the
half-angle identity; near 0 both summands are O(x)/O(x^2), so thin
enclosures stay thin, where the literal formula subtracts O(1)
terms and loses all relative precision), and the mirror rewrite
g(u) = u(1 + cos(pi u)/2) + sin^2(pi u/2)/2 at the repelling end.
Without them the forward orbit enclosures blow up and no floor is
certifiable at these widths.
