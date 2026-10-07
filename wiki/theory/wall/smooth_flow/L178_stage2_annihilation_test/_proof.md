---
name: theory/wall/smooth_flow/L178_stage2_annihilation_test/_proof
desc: |
  Proof of L178: exact admissibility algebra for the quadratic
  slope-faithful deformation f_h*; the protocol that chose h*
  (projection of an exact annihilating field onto quadratic
  Chebyshev truncations -- context only, no float enters the
  certificate); and the certificate: certified preconditions and
  clock-derivative tail lemmas, a mean-value adaptive box cover of
  one s0-period, and exact-rational comparisons against the frozen
  quotable, the stage-1 floor, and the anchored-unit pin.
tags: []
sources: []
created: 2026-07-23T22:50:00Z
updated: 2026-10-07T20:06:53Z
---

# theory/wall/smooth_flow/L178_stage2_annihilation_test/_proof

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|..]]

***

Notation as on the claim page; f = f_C, and f_h = f_C + h sin^2(pi
x) for entire h. The clock machinery, tail lemmas, and mirror
conventions are those of
[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_proof|L171's proof]],
instantiated parametrically per map; everything quantitative is
certified by `evidence/main.py` in exact rational interval
arithmetic.

## (0) Admissibility

sin^2(pi x) has zeros of order exactly 2 at every integer, so for
any entire h the deformation f_h fixes every integer value AND
every integer slope of f_C: f_h(n) = f_C(n) and f_h'(n) = f_C'(n)
exactly. In particular f_h*(0) = 0, f_h*(-1) = -1, f_h*'(0) = 1/2,
f_h*'(-1) = 3/2, all exact -- the deformed map carries the SAME
connection data as f_C, for every h in the class. The two open
preconditions are specific to h* and are certified by subdivided
interval bounds exactly as for f_C: inf f_h*' > 0 on [-1, 0]
(mean-value subdivided bound; the certified constant is on the
evidence page) and f_h* > id on (-1, 0) by the three-zone
certificate (attracting-end contraction RHO < 1, repelling-end
expansion GP_END > 1, positive subdivided middle-zone bound).
Given (0), the Koenigs clocks s0, s1 of f_h* exist with the same
telescoped tail lemmas as L171's, with per-map certified constants
(M2, RHO, Q_LO; M2G, GP_END, SIGMA) -- the lemmas consume only the
multiplier values 1/2 and 3/2, the second-derivative sups on the
end segments, and the preconditions, all of which f_h* has.

For the interval evaluation, h* is exact dyadic in the affine
variable t = 2x + 1: with (n_0, n_1, n_2) as in the statement and
T_0 = 1, T_1(t) = t, T_2(t) = 2t^2 - 1,

    h*(x) = A + B t + C t^2,   A = (n_0 - n_2)/2^40,
    B = n_1/2^40,   C = 2 n_2/2^40,

so h*, h*' = 2(B + 2Ct), h*'' = 8C are exact dyadic polynomial
evaluations (at degree 2 the basis change is itself exact dyadic
arithmetic -- no rounding enters). The map derivatives assemble
from f_C's cancellation-free forms and the exact identities
d/dx sin^2(pi x) = 2 pi sin(pi x) cos(pi x) and
d/dx [sin cos](pi x) = pi (cos^2 - sin^2)(pi x); the repelling-end
mirror is g_h(u) = f_h(u - 1) + 1 with
sin^2(pi (u - 1)) = sin^2(pi u) exactly.

## The constructive choice of h* (context; no float is consumed)

The certificate below decides the theorem for the frozen h* alone;
this section records how that object was found, because the
mechanism is instructive.

**Exact annihilator.** X(x) = -x (x + 1)(a + b x) with a = log 2,
b = log(4/3) is an analytic vector field on [-1, 0], positive on
(-1, 0) (its third zero -a/b ~ -2.409 lies outside), with
X'(0) = -log 2 and X'(-1) = log(3/2). Its time-1 map f_flow is
therefore an analytic diffeomorphism of [-1, 0] with the exact
multipliers e^(-log 2) = 1/2 and e^(log(3/2)) = 3/2, and both
canonical clocks of f_flow equal the flow time
s_X(x) = integral dx / X(x) up to additive constants (partial
fractions give s_X explicitly). Hence E[f_flow] is exactly
constant: the flow map has connection modulus zero.

**Mode profile.** h_target := (f_flow - f_C)/sin^2(pi x) is
analytic on a neighborhood of [-1, 0]: the numerator vanishes to
order >= 2 at both endpoints (equal values and slopes), the
denominator has order-2 zeros exactly there. By construction
f_C + h_target sin^2(pi x) = f_flow exactly -- h_target is an
exact annihilating deformation within the slope-faithful class,
and its shifted-Chebyshev coefficients decay super-geometrically
(analyticity on a neighborhood of the interval).

**Truncation and freeze.** Truncating h_target at degree J gives a
polynomial deformation whose modulus (float estimates) decays
geometrically in J: already at J = 2 the estimate sits at
~7.5e-8, nearly five orders below the certified stage-1 floor
(a factor of about 5 x 10^4), and higher
truncations fall further (e.g. ~1e-24 at J = 32). The quadratic
truncation was frozen -- smallest rung, cheapest certificate,
sharpest reading (a QUADRATIC slope-faithful deformation suffices)
-- and its three coefficients rounded to the exact dyadics
n_k/2^40 of the statement. Nothing from this protocol enters the
certificate: the floats only chose WHICH exact object to certify.

## The certificate

**Period reduction.** E_h* is f_h*-invariant and continuous on
(-1, 0) (L171's preliminaries, applied to f_h* via (0)), and the
fundamental intervals [f^k(x_b), f^(k+1)(x_b)) of any basepoint
x_b partition (-1, 0); so sup and inf of E_h* over
[x_b, f_h*(x_b)] are its global sup and inf, and any interval
CONTAINING one full fundamental interval yields upper enclosures
of osc. The cover interval is [-1/2, up(f_h*(-1/2))], where
up(.) is an exact dyadic upper bound of
f_h*(-1/2) = -1/4 + (n_0 - n_2)/2^40 (this value is exact dyadic,
so the cover interval is exact and contains one full period).

**Derivative tail-factor lemmas.** The box enclosures use
certified enclosures of the clock derivatives. Write, per map, the
attracting orbit x_k = f^k(x) with stop index N
(|x_N| <= R_STOP), and the repelling mirror pullback u_j with stop
index M (u_M <= R_STOP). Differentiating the Koenigs relations
phi_0(x) = 2^N phi_0(x_N) and phi_1(x) = (3/2)^M phi_1(x_(-M)):

    s0'(x) = phi_0'(x) / (-phi_0(x) log 2)
           = A_0 prod_(k=0..N-1) f'(x_k) / ((-x_N) B_0 log 2),
    s1'(x) = phi_1'(x) / (phi_1(x) log(3/2))
           = A_1 / (prod_(j=1..M) g'(u_j) u_M B_1 log(3/2)),

where B_0 = phi_0(x_N)/x_N and B_1 = phi_1-mirror(u_M)/u_M lie in
exp(TAIL0), exp(TAIL1) (the value tail lemmas of L171's proof),
and the DERIVATIVE tail factors A_0 = phi_0'(x_N),
A_1 = phi_1-mirror'(u_M) satisfy the multiplicative bounds

    |log A_0| <= eps_0 := 2 M2 r / ((1 - RHO)(1 - 2 M2 r)),
    |log A_1| <= eps_1 := (2/3) M2G r SIGMA
                 / ((1 - SIGMA)(1 - (2/3) M2G r)),

with r = R_STOP. *Proof of the A_0 bound:* on the end segment,
phi_0'(y) = prod_(k>=0) 2 f'(y_k) (the locally uniform limit
phi_0' = lim 2^n (f^n)' of L171's preliminaries, written as a
product), |2 f'(y) - 1| <= 2 M2 |y| (mean value, f'(0) = 1/2),
and |y_k| <= |y| RHO^k (per-step contraction ratio certificate),
so sum_k |log(2 f'(y_k))| <= sum_k 2 M2 |y_k| / (1 - 2 M2 |y_k|)
<= eps_0. *Proof of the A_1 bound:* mirror; with backward orbit
u_j -> 0 under the verified pullback, phi_1-mirror'(u) =
prod_(j>=1) (3/2)/g'(u_j), |g'(u) - 3/2| <= M2G u, and
u_j <= u SIGMA^j, so sum_j |log((3/2)/g'(u_j))| <=
sum_j (2/3) M2G u_j / (1 - (2/3) M2G u_j) <= eps_1. QED

Both derivatives are positive, and every factor in the two
displays is a certified interval along the SAME orbits the clock
values use (the f'(x_k) and g'(u_j) factors accumulate as interval
products during the run); so E' = s0' - s1' has a certified
enclosure over any box.

**Mean-value box enclosure.** For a box X inside the cover
interval with midpoint m,

    E_h*(X) is contained in E_h*(m) + E'(X) (X - m)

(mean value theorem; E_h* is analytic). The evaluator computes
E_h*(m) by the thin-point clock enclosures and E'(X) by the wide
orbit with the derivative products above. Boxes are bisected
adaptively until each E-enclosure is narrower than the tolerance;
every enclosure is checked inside its domain and every failure
raises.

**The bound and the comparisons.** With the cover complete,

    U := (max over boxes of sup endpoint) minus
         (min over boxes of inf endpoint)

is an exact Fraction (endpoints are exact dyadic rationals), and
osc(E_h*) <= U because the boxes cover a superset of one full
period and each enclosure contains the true range of E_h* on its
box. The chain of decided inequalities, all exact
rational-vs-rational comparisons: U <= 0.000249547 (the statement's
frozen quotable); 0.000249547 < 0.00398479854300 (stage-1 floor
quotable, certified <= osc(E) in L171); for (b),
log(3/2) U <= 0.000101183 < 0.00159649715182 (the anchored-unit
comparison, through outward interval multiplication by an
enclosure of log(3/2), against L171's certified positive pin
E_A(X_LO) -- a lower bound for sup |E_A| under the anchored
convention); and sup |E_A[h*]| <= log(3/2) osc(E_h*) holds for
EVERY basepoint convention because (E_A[h])(x) =
log(3/2)(E_h(base) - E_h(x)) is log(3/2) times a difference of two
values of E_h, at most osc(E_h) in absolute value. A regression leg runs the identical parametric machinery
at h = 0 and reproduces L171's certified pin enclosures
(consistency of the parametrization; the floor itself is CITED
from L171, not re-established by the regression).

## (c) The verdict: why this closes the family

A residue-refinement route (in particular any Baker-bridge
program) needs, as its raw material, a smooth invariant of the
extension data that (i) exceeds the multiplier family and (ii) is
pinned by the integer data -- an invariant every slope-faithful
extension must carry. The collapse at hyperbolic germs (Koenigs;
see the L177 page) already reduces all LOCAL smooth data to the
multipliers, i.e. to the exponent data 2^A vs 3^m verbatim; the
connection modulus was the one semi-global candidate the extension
produces beyond that, and L171 certified it nonzero for f_C --
requirement (i) held. This theorem kills requirement (ii): the
modulus of a slope-faithful member is certified below the
undeformed floor, so the modulus is a property OF THE
INTERPOLATION, not of the integer data -- a deformation that
touches no integer value and no integer slope moves it by more
than a factor of 15. No smooth-rigidity invariant of the
slope-faithful class survives beyond sign(2^A - 3^m): local data
is multipliers (collapse), the semi-global connection modulus is
annihilable (this theorem), and the sign itself is faithfully
transported, not created, by embedding statements (the cycle-side
dichotomy on the L177 page). A route mining smooth rigidity for
MORE than the sign cannot work, because the only candidate carrier
of "more" is deformable decoration.

The natural strengthening -- inf over the slope-faithful family of osc(E[f_h])
is exactly 0 -- is suggested by the truncation ladder (every positive threshold
falls, in float) and would follow from continuity of osc(E[.]) on the family in
a suitable topology together with the exact annihilator; it is deliberately NOT
claimed, and nothing above consumes it: one certified point below the floor
decides the kill criterion. It is recorded as the family's open door
([[research/wall/smooth_flow/stage2_annihilation_test_l178/doors/continuity_lemma_strengthening/_index|continuity_lemma_strengthening]]).

## What is and is not claimed

- Not claimed: osc(E_h*) = 0, or that f_h* embeds in any flow or
  semiflow (the L177 fence: a positive upper bound leaves the sign
  of osc undecided).
- Not claimed: optimality of h* within the family, or the inf = 0
  strengthening (open door).
- Unchanged: L171's floor and L177's corollary for f_C itself --
  the UNDEFORMED map retains its certified nonzero modulus and
  admits no interpolating semiflow.
- Claimed and certified: (0), (a), (b) as stated, by the exact
  algebra above plus the machine certificate re-runnable from the
  map definitions alone.
