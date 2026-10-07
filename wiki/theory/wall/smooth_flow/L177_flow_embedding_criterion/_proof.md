---
name: theory/wall/smooth_flow/L177_flow_embedding_criterion/_proof
desc: |
  Proof of L177: commuting-map rigidity at the two hyperbolic
  endpoints (Lemmas A and B, self-contained) forces every semiflow
  member to shift both Koenigs clocks by constants; rational
  additivity plus one continuous orbit map forces E constant
  ((3) => (1)); conversely a constant E makes the s0-flow analytic
  and multiplier-faithful at both ends via the Koenigs germ
  ((1) => (2)); (2) => (3) is a restriction. Corollary by L171's
  certified floor.
tags: []
sources: []
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:11:40Z
---

# theory/wall/smooth_flow/L177_flow_embedding_criterion/_proof

[[theory/wall/smooth_flow/L177_flow_embedding_criterion/_index|..]]

***

Notation as on the claim page: f is any member of the hypothesis
class -- real analytic f: [-1, 0] -> [-1, 0], f(0) = 0, f(-1) = -1,
f'(0) = 1/2, f'(-1) = 3/2, f' > 0 on [-1, 0], f > id on (-1, 0) --
and phi_0, phi_1, s0, s1, E are its Koenigs data. The only
classical import is the Koenigs linearization theorem for analytic
hyperbolic germs (Milnor, *Dynamics in One Complex Variable*,
sec. 8; Koenigs 1884): the preliminaries cite it for the existence
of the two clocks of a general member of the class, and its
analytic extension of the linearizers is used only in (1) => (2).

## Preliminaries

For x in (-1, 0) write x_n = f^n(x). Since f' > 0 with the
endpoints fixed, f is an increasing homeomorphism of [-1, 0], so
the inverse orbit x_{-n} = f^{-n}(x) is defined; since f > id on
(-1, 0), x_n increases and x_{-n} decreases, and each monotone
bounded sequence converges to a fixed point -- necessarily 0 for
the forward orbit and -1 for the backward one (the endpoints are
the only fixed points, again by f > id inside).

**Koenigs limits.** phi_0(x) := lim_n 2^n f^n(x) exists in
(-infinity, 0) for x in (-1, 0) with phi_0(x)/x -> 1 as x -> 0^-,
and phi_1(x) := lim_n (3/2)^n (f^{-n}(x) + 1) exists in
(0, +infinity) with phi_1(-1 + u)/u -> 1 as u -> 0^+. For an
analytic germ with multiplier 1/2 at 0 (respectively, applying the
statement to f^{-1}, multiplier 2/3 at -1) this is Koenigs'
theorem; for the certified maps of this family (f_C, and the
deformation members with certified preconditions) the existence,
normalization, and two-sided bounds on the end segments are
re-proven quantitatively by the telescoped tail lemmas in the proof
of
[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_proof|L171]]
(stated there for f_C; L178's proof runs the same lemmas with
per-map certified constants for its deformation member), with no
citation consumed. The defining limits give the functional
equations phi_0(f(x)) = phi_0(x)/2 and phi_1(f(x)) = (3/2)
phi_1(x), which propagate both linearizers from the end segments to
all of (-1, 0). Both are strictly increasing where defined:
phi_0' = lim 2^n (f^n)' > 0 holds locally uniformly near 0
(analytic germ, phi_0'(0) = 1), and differentiating the functional
equation, phi_0'(f(x)) f'(x) = phi_0'(x)/2, propagates
nonvanishing to all of (-1, 0); mirror for phi_1. Hence
s0 = log(-phi_0)/log(1/2) and s1 = log(phi_1)/log(3/2) are
analytic increasing bijections (-1, 0) -> R: for s0, as x -> 0^-
we have -phi_0 -> 0^+ so s0 -> +infinity, and as x -> -1^+ the
decreasing limit L of phi_0 would satisfy L = L/2 if finite --
impossible below 0 -- so L = -infinity and s0 -> -infinity; mirror
for s1. Both satisfy s(f(x)) = s(x) + 1, so E = s0 - s1 is
continuous (indeed analytic) and f-invariant on (-1, 0).

**Fundamental-domain partition.** For any x_0 in (-1, 0) the
intervals [f^k(x_0), f^(k+1)(x_0)), k in Z, partition (-1, 0),
because the bi-infinite orbit of x_0 is strictly increasing with
limits -1 and 0. Consequently a continuous f-invariant function
that is constant on one fundamental interval [x_0, f(x_0)] is
constant on all of (-1, 0).

## Lemma A (commuting-map rigidity, attracting end)

*Let G: [-1, 0] -> [-1, 0] satisfy G o f = f o G and G(0) = 0, and
suppose G has a one-sided derivative lambda := G'(0) != 0 at 0.
Then G((-1, 0)) is contained in (-1, 0), lambda > 0, and
phi_0(G(x)) = lambda phi_0(x) for all x in (-1, 0) -- in clock
terms, s0(G(x)) = s0(x) + log(lambda)/log(1/2).*

No continuity of G is assumed anywhere; only the one-sided
derivative at the fixed point.

*Proof.* Fix x in (-1, 0) and let x_n = f^n(x) -> 0^-. Commutation
iterates to f^n(G(x)) = G(x_n) for all n.

First, G(x) != -1: otherwise G(x_n) = f^n(G(x)) = f^n(-1) = -1 for
every n, so the difference quotients (G(x_n) - G(0))/x_n = -1/x_n
tend to +infinity along x_n -> 0^-, contradicting the existence of
the finite one-sided derivative lambda.

Write G(y) = lambda y + e(y) with e(y)/y -> 0 as y -> 0^- (this is
the one-sided differentiability at 0, with G(0) = 0). Then

    2^n f^n(G(x)) = 2^n G(x_n)
                  = lambda (2^n x_n) + (2^n x_n)(e(x_n)/x_n).

As n -> infinity, 2^n x_n -> phi_0(x), which is finite and nonzero,
and e(x_n)/x_n -> 0; so the right side converges to
lambda phi_0(x) != 0. Hence the Koenigs limit at the point G(x)
exists and equals lambda phi_0(x). If G(x) were 0 the left side
would vanish identically (f^n(0) = 0), contradicting
lambda phi_0(x) != 0; combined with G(x) != -1, we get
G(x) in (-1, 0). Finally phi_0 < 0 on all of (-1, 0), so
lambda = phi_0(G(x))/phi_0(x) is a ratio of two negative numbers:
lambda > 0. QED

## Lemma B (commuting-map rigidity, repelling end)

*Let G: [-1, 0] -> [-1, 0] satisfy G o f = f o G and G(-1) = -1,
and suppose G has a one-sided derivative mu := G'(-1) != 0 at -1.
Then G((-1, 0)) is contained in (-1, 0), mu > 0, and
phi_1(G(x)) = mu phi_1(x) for all x in (-1, 0) -- in clock terms,
s1(G(x)) = s1(x) + log(mu)/log(3/2).*

*Proof.* Mirror of Lemma A along the backward orbit. f is a
homeomorphism, so G o f = f o G gives G o f^{-1} = f^{-1} o G,
hence f^{-n}(G(x)) = G(x_{-n}) with x_{-n} = f^{-n}(x) -> -1^+.
G(x) != 0: otherwise G(x_{-n}) = f^{-n}(0) = 0 for all n while
x_{-n} -> -1, so (G(x_{-n}) - G(-1))/(x_{-n} + 1) =
1/(x_{-n} + 1) -> +infinity, contradicting differentiability at
-1. Writing G(y) + 1 = mu (y + 1) + e_1(y + 1) with
e_1(w)/w -> 0 as w -> 0^+,

    (3/2)^n (f^{-n}(G(x)) + 1)
        = mu ((3/2)^n (x_{-n} + 1)) +
          ((3/2)^n (x_{-n} + 1)) (e_1(x_{-n} + 1)/(x_{-n} + 1))
        -> mu phi_1(x) != 0,

so the Koenigs limit at G(x) exists and equals mu phi_1(x);
G(x) != -1 (else the left side vanishes); and mu > 0 since
phi_1 > 0 on (-1, 0). QED

## (3) => (1)

Let (F^t)_{t >= 0} be a weak embedding. Each F^t commutes with f:
F^t o f = F^t o F^1 = F^(t+1) = F^1 o F^t = f o F^t. By hypothesis
(ii) each F^t fixes both endpoints with nonzero one-sided
derivatives there, so Lemmas A and B apply to G = F^t: there are
lambda(t), mu(t) > 0 with

    phi_0 o F^t = lambda(t) phi_0,   phi_1 o F^t = mu(t) phi_1

on (-1, 0), and F^t((-1, 0)) contained in (-1, 0). Evaluating
phi_0 o F^(s+t) = phi_0 o F^s o F^t both ways (legitimate because
F^t keeps (-1, 0) inside itself) gives
lambda(s + t) = lambda(s) lambda(t), and likewise
mu(s + t) = mu(s) mu(t). The Koenigs functional equations at
F^1 = f give lambda(1) = 1/2 and mu(1) = 3/2. Define

    c(t) := log(lambda(t))/log(1/2) - log(mu(t))/log(3/2),

so that in clock terms E(F^t(x)) = E(x) + c(t) on (-1, 0). Then c
is additive, and c(1) = 1 - 1 = 0, so c vanishes on the
nonnegative rationals: q c(p/q) = c(p) = p c(1) = 0. No regularity
of t -> c(t) enters this step.

Now use (iii). The orbit map gamma: t -> F^t(x_0) is continuous on
[0, 1] with gamma(0) = x_0 and gamma(1) = f(x_0), and gamma stays
in (-1, 0): if gamma(t) hit an endpoint p in {0, -1}, then
f(x_0) = F^(1-t)(F^t(x_0)) = F^(1-t)(p) = p by (ii), contradicting
f(x_0) in (-1, 0). The image gamma([0, 1]) is a connected subset
of (-1, 0) containing both x_0 and f(x_0), hence contains the
whole fundamental interval [x_0, f(x_0)]. On the dense subset
gamma(Q cap [0, 1]) of gamma([0, 1]) we have E(gamma(q)) =
E(x_0) + c(q) = E(x_0); E and gamma are continuous; so
E = E(x_0) on gamma([0, 1]), in particular on [x_0, f(x_0)]. By
the fundamental-domain partition and f-invariance, E = E(x_0) on
all of (-1, 0). QED

## (1) => (2)

Suppose E = c is constant, i.e. s1 = s0 - c. Since s0 is an
analytic increasing bijection of (-1, 0) onto R, define

    F^t := s0^(-1) o (translation by t) o s0        (t in R),

an abelian group of analytic increasing diffeomorphisms of (-1, 0)
with F^0 = id and F^1 = f (from s0 o f = s0 + 1), jointly
continuous in (t, x) on R x (-1, 0). Extend each F^t by
F^t(0) = 0, F^t(-1) = -1.

*Analyticity and the multiplier at 0.* On (-1, 0) the definition
unwinds to phi_0(F^t(x)) = 2^(-t) phi_0(x). By the Koenigs theorem
for the analytic germ of f at 0 (multiplier 1/2), phi_0 extends to
an analytic diffeomorphism of a full neighborhood of 0 with
phi_0(0) = 0 and phi_0'(0) = 1; hence near 0

    F^t = phi_0^(-1) o (multiplication by 2^(-t)) o phi_0,

which is analytic at 0 and satisfies F^t(0) = 0,
(F^t)'(0) = 2^(-t).

*Analyticity and the multiplier at -1.* Constancy of E puts the
SAME group in the other clock: s1 = s0 - c gives
s1(F^t(x)) = s1(x) + t, i.e. phi_1(F^t(x)) = (3/2)^t phi_1(x).
Applying Koenigs to the analytic germ of f^(-1) at -1 (multiplier
2/3) extends phi_1 analytically to a neighborhood of -1 with
phi_1(-1) = 0, phi_1'(-1) = 1, and near -1

    F^t = phi_1^(-1) o (multiplication by (3/2)^t) o phi_1,

analytic, with F^t(-1) = -1 and (F^t)'(-1) = (3/2)^t.

*Joint continuity on R x [-1, 0].* Interior joint continuity is
noted above; the endpoint fibers remain. Fix T > 0 and let
t in [-T, T]. Monotonicity of each F^t in x and the group law give
the sandwich F^(-T)(x) <= F^t(x) <= F^T(x) for all x (s0 is
increasing and s0(F^t(x)) = s0(x) + t is monotone in t). Both
envelope maps are fixed continuous self-maps of [-1, 0] fixing the
endpoints, so as x -> 0^- both tend to 0 and as x -> -1^+ both
tend to -1; the sandwich forces F^t(x) -> p as x -> p in {0, -1},
uniformly for t in [-T, T]. Together with continuity of
t -> F^t(p) = p on the fibers themselves, this is joint continuity
at the endpoint fibers. QED

## (2) => (3)

Restrict a strong embedding to t >= 0. Property (i) is the group
law; (ii) holds because the endpoints are fixed with derivatives
2^(-t) and (3/2)^t, both nonzero; (iii) holds at every basepoint
because joint continuity implies continuity of each orbit map. QED

## Corollary (no interpolating semiflow for f_C)

f_C lies in the hypothesis class: the endpoint values and
multipliers f_C(0) = 0, f_C(-1) = -1, f_C'(0) = 1/2,
f_C'(-1) = 3/2 are exact rational identities (through the four
symbolic trigonometric inputs cos 0 = 1, sin 0 = 0, cos(-pi) = -1,
sin(-pi) = 0), and the open conditions f_C' > 0 on [-1, 0] and
f_C > id on (-1, 0) are certified in
[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171]]
part (i). L171 part (ii) certifies osc(E) >= 0.00398479854300 > 0,
so E is not constant. By the contrapositive of (3) => (1), no
family (F^t)_{t >= 0} with properties (i)-(iii) exists for f_C: no
interpolating semiflow, hence a fortiori no real-analytic
multiplier-faithful flow, and no flow embedding that is merely C^1
at the endpoints (one-sided endpoint differentiability with
nonzero derivative is all that (ii) uses). QED

## Remarks

- The load-bearing core is Lemmas A/B -- the one-paragraph
  uniqueness argument for C^1 linearization at a hyperbolic fixed
  point, stated for commuting maps and kept self-contained (the
  same mechanism underlies Szekeres-style regular-iteration
  uniqueness; cf. Kuczma, *Functional Equations in a Single
  Variable*). The only classical import anywhere is Koenigs'
  theorem: the existence of the two clocks for a general member of
  the class (re-proven for f_C by L171's tail lemmas) and the
  analyticity of the Koenigs germ, consumed only in (1) => (2);
  direction (3) => (1), which the corollary uses, is
  self-contained here given the two clocks.
- Direction (3) => (1) is deliberately hypothesis-light. Endpoint
  fixing is hypothesis (ii), not derived -- though it is forced if
  each F^t is additionally continuous with t -> F^t(p) continuous
  at the endpoints, since a semigroup of continuous self-maps
  permutes the two-point fixed set {0, -1} of f and connectedness
  in t pins the permutation to the identity. The orbit-arc
  surjectivity onto a fundamental interval is the connectedness
  argument, not an assumption. Positivity of the derived
  multipliers lambda(t), mu(t) is a conclusion of Lemmas A/B, not
  an assumption.
- The two directions consume different amounts of the hypothesis
  class: (3) => (1) uses only that f is an increasing homeomorphism
  with f > id inside and both Koenigs limits defined -- for the
  certified maps of this family those inputs are quantitative
  (L171's tail lemmas), so the kill direction of the criterion is
  citation-free even off the analytic category; (1) => (2) is where
  analyticity of f and the Koenigs germ are genuinely spent.
