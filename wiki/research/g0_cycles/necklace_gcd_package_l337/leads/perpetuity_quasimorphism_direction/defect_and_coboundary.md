---
name: research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction/defect_and_coboundary
title: 'The D-sign defect is a bounded coboundary, and the structure group behind it'
desc: |
  Proofs for the settled sub-results: the D-sign defect is
  delta(sgn D), hence a bounded coboundary; its ladder-Wronskian orientation
  law and failed immediate repairs; the amenable ax+b structure group and its
  character alpha; twin-odd class-zero and twin-blind nonzero-class examples;
  and the exact Kesten-Goldie boundary hypotheses. Tier-0 support; the open
  question remains on the lead card.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T21:22:09Z
---

# The D-sign defect is a bounded coboundary, and the structure group behind it

***

Notation as on [[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]]:
words are finite sequences of positive integers (2-adic step
exponents of x -> (3x + 1)/2^e), |w| the length (written n(w) where
compactness helps), E(w) the letter sum, rho(w) the Bohm-Sontacchi
numerator, D(w) = 2^{E(w)} - 3^{|w|}; s_j the standard words along
CF(log2 3), with |s_j| = q_j and E(s_j) = p_j at the convergents
p_j/q_j certified by
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]]. For nonempty words put

    d(w) = sgn D(w),
    c(u, v) = sgn(D(u) D(v) D(uv)),

with the normalized extensions d(empty) = 0 and
c(empty, v) = c(u, empty) = 0, and the inhomogeneous coboundary
convention (delta f)(u, v) = f(u) + f(v) - f(uv). Every displayed
identity is re-checked in exact arithmetic by evidence/main.py.

**Result (candidate kill).** For all words u, v:

    c(u, v) = (delta d)(u, v).

Consequently: (1) c is a bounded 2-cocycle with values in {-1, +1};
(2) its class vanishes in bounded cohomology, because d is a bounded
primitive with sup norm 1; (3) every primitive phi with
delta phi = c has the form phi = d + h with h a monoid homomorphism
to the reals; (4) on every periodic word
phibar(w) := lim_m phi(w^m)/m = h(w), so every homogenization is
additive and no nonadditive witness pair exists. This kills the
exact D-sign/deformed-Rademacher candidate. It does not classify
all functions built from the full (rho, D) data; in particular it is
not a theorem that no rho-sensitive quasimorphism can exist -- the
structure-group section below states precisely what survives.

## (C1) The defect formula

Put theta = log2 3 and alpha(w) = E(w) - |w| theta. Unique
factorization proves theta is irrational (2^a = 3^b is impossible
for positive integers), so alpha(w) != 0 for every nonempty word.
Moreover

    sgn D(w) = sgn(2^{E(w)}/3^{|w|} - 1) = sgn(2^{alpha(w)} - 1)
             = sgn alpha(w),

and concatenation makes alpha exactly additive:
alpha(uv) = alpha(u) + alpha(v).

For nonzero real x, y, x + y, the elementary identity

    sgn(x y (x + y)) = sgn x + sgn y - sgn(x + y)            (1)

follows by the four sign cases: if x, y share a sign, both sides
equal that sign; if they differ, the side with larger absolute value
carries sgn(x + y), and both sides equal its negative. Apply (1) to
x = alpha(u), y = alpha(v) for nonempty u, v; irrationality makes
alpha(uv) nonzero, which is the only boundary case. If one word is
empty, the normalized identity reads 0 = d(w) + 0 - d(w). This
proves c(u, v) = d(u) + d(v) - d(uv).

Conceptually, this is where the Rademacher analogy breaks. In the
classical matrix cocycle the relevant denominator entry does not
linearize under multiplication; here the D-sign is merely the sign
of the additive log-slope character alpha, so its sign triple
telescopes. Multiplying the prescribed defect by the classical
coefficient -3, or by any fixed scalar, cannot repair it:
lambda c = delta(lambda d) still has a bounded primitive.

## (C2) The 2-cocycle identity

Since c = delta d, also delta c = delta^2 d = 0. Written out,

    c(v, w) - c(uv, w) + c(u, vw) - c(u, v)
      = [d(v) + d(w) - d(vw)] - [d(uv) + d(w) - d(uvw)] +
        [d(u) + d(vw) - d(uvw)] - [d(u) + d(v) - d(uv)] = 0.

evidence/main.py independently checks this on all 376,824 ordered
triples over the alphabet {1, 2} with |u| + |v| + |w| <= 12, and the
identity c = delta d on 81,924 ordered pairs. The finite sweep is a
mutation surface, not the proof.

## (C3) Boundedness and the bounded primitive

Every nonempty word has D(w) != 0, so d(w) is -1 or +1 and
||d||_inf = 1: the displayed identity exhibits an explicit bounded
primitive for c. This is the decisive point -- the automatic
existence of an unbounded primitive on a free presentation would
prove nothing, whereas this primitive is bounded. Although a generic
coboundary of a {-1, +1}-valued cochain could take values
-3, -1, 1, 3, identity (1) shows this one takes only -1, +1.

## (C4) Integration and exact homogenization

The canonical integration is phi_0 = d itself; there are no
letter-wise choices to make. More generally, delta phi = c = delta d
makes h = phi - d additive: h(uv) = h(u) + h(v), a monoid
homomorphism determined freely by its letter values. Because
alpha(w^m) = m alpha(w), the sign is power-invariant,
d(w^m) = d(w), so

    phi(w^m)/m = d(w)/m + h(w) -> h(w).

The limit exists exactly with explicit correction d(w)/m; no
numerical limiting argument is needed.

## (C5) Kill telescope and absence of a survive witness

The bounded cochain b = sgn D satisfies c = delta b, which is the
bounded-coboundary certificate: the class of c vanishes. By (C4)
every primitive homogenizes to its homomorphism part, so
phibar(uv) = phibar(u) + phibar(v) on every pair: a nonadditive
witness pair cannot exist for any primitive of this defect.

## The exact ladder relation

Let p_j/q_j be the convergents of theta and
eps_j = p_j - q_j theta. For consecutive convergents, writing the
continued-fraction tail after the j-th convergent as xi > 1, the
standard complete-quotient formula gives |eps_{j-1}| = xi |eps_j|
with opposite signs, so

    sgn(eps_{j-1} + eps_j) = sgn(eps_{j-1}).

Since E(s_j) = p_j and |s_j| = q_j, this says
d(s_{j-1} s_j) = d(s_{j-1}); the convergents start below theta, so
d(s_j) = (-1)^{j+1} and

    c(s_{j-1}, s_j) = d(s_j) = (-1)^{j+1} = -sgn W_j,          (2)

where W_j = rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j+p_{j-1}-2}
is L337 (N2)'s ladder Wronskian. The exact table at the nine
adjacent pairs of L261's ten certified rungs (j = 1..9, with
(p, q) pairs from (1,1),(2,1) up to (1054,665),(24727,15601)) is
re-checked in exact integers by evidence/main.py, together with the
normalized collapse
W_j / 2^{p_j + p_{j-1}} = (-1)^j / 4. The relation (2) is only an
orientation shadow: c discards the entire dyadic valuation
p_j + p_{j-1} - 2 and all rho-magnitude data.

## The named immediate corrections fail

**Restriction to an admissible sublanguage.** On any submonoid, or
on the composable word pairs of any subshift groupoid, the pointwise
identity restricts: c|_L = delta(d|_L) with the same bounded
primitive. A finite-word language not closed under the relevant
composition does not support the ordinary monoid 2-cocycle question
in the first place.

**Wronskian sign or weight.** The most direct (rho, D)-sensitive
replacement is the oriented determinant
K(u, v) = rho(v) D(u) - rho(u) D(v), whose restriction to adjacent
standard words is the ladder Wronskian. Its sign is twin-sensitive
but it is not an ordinary 2-cocycle: at the exact triple
u = (1), v = (1), w = (2), the four sign terms in
sgn K(v,w) - sgn K(uv,w) + sgn K(u,vw) - sgn K(u,v) are
(-1, -1, -1, 0), residual -1; the raw determinant terms are
(-2, -10, -4, 0), residual 4, and the raw candidate is unbounded.
Attaching the dyadic valuation does not repair a failed cocycle
identity by retaining more magnitude. (Being no function's delta,
K is ruled out as a prescribed defect; a genuinely different twisted
coefficient system would be a different candidate and must state its
own boundedness and cohomology target.)

**The fixed-point logarithm.** For
phi_fix(w) = log|rho(w)/D(w)|: the ratio rho/D is the fixed point of
the affine word map and is exactly power-invariant,
rho(w^m)/D(w^m) = rho(w)/D(w). If phi_fix had defect at most K,
iterating |phi_fix(w^m) - m phi_fix(w)| <= (m-1) K and dividing by
m - 1 would force |phi_fix(w)| <= K everywhere. But the function is
unbounded: at the convergents, any positive word with letter sum
p_j and length q_j has rho(w) >= 3^{q_j - 1} and
|D(w)| = 3^{q_j} |2^{eps_j} - 1|, so

    |rho(w)/D(w)| >= 1/(3 |2^{eps_j} - 1|) -> infinity.

So the defect is unbounded; and after the absolute value the
function is twin-blind, since rho -> -rho fixes it.

**log2 rho - E.** Put r(w) = rho(w)/2^{E(w)} and psi = log2 r. The
normalized concatenation law is r(uv) = lambda(v) r(u) + r(v) with
lambda(w) = 3^{|w|}/2^{E(w)}, whose power formula gives the periodic
homogenization psibar(w) = max(0, log2 lambda(w)). The defect is
already unbounded: for u_n = (1)^n, v_n = (2)^{2n}, exact geometric
sums give r(u_n) = (3/2)^n - 1, r(v_n) = 1 - (9/16)^n,
r(u_n v_n) = 1 + (27/32)^n - 2 (9/16)^n, so the exponentiated defect

    r(u_n) r(v_n) / r(u_n v_n) -> infinity

(at n = 64 the exact rational already exceeds 2^36; evidence/main.py
keeps the exact rows). Thus psi is not a quasimorphism; with
log|rho| it is again twin-blind, and without the absolute value it
is not real-valued on the negative twin.

## The structure group, and the two cheap halves

**The package is an ax+b representation.** L337 (N1) in matrix
coordinates: with

    M(w) = [ [3^{|w|}, rho(w)], [0, 2^{E(w)}] ],

concatenation reads M(uv) = M(v) M(u) exactly -- an
anti-homomorphism of the word monoid into the upper-triangular
subgroup of GL(2, Q) with positive diagonal. Equivalently
w -> F_w^+ lands in the affine ax+b group, with slope
lambda(w) = 3^{|w|}/2^{E(w)} = 2^{-alpha(w)} and translation
rho(w)/2^{E(w)}. The ax+b group is solvable (its commutator subgroup
is the translation subgroup), hence amenable, so its bounded
cohomology with real coefficients vanishes and every homogeneous
quasimorphism on it is a homomorphism; its homomorphisms to the
reals factor through the abelianization. On the group the package
generates the slopes 3^{|w|}/2^{E(w)} form a rank-two lattice (the
letters give 3/2 and 3/4, so the slopes 2 and 3 both occur), and the
translations lie in the commutator subgroup, so its real
homomorphisms pull back to the span of |w| and E(w), with alpha one
of them. Hence any bounded-defect instrument that factors through
the package *and extends to the group the package generates*
homogenizes to a combination x|w| + y E(w): rho-blind, twin-fixed,
class zero. The D-sign kill above is the visible shadow of that
rigidity (sgn D = sgn alpha is the sign of one such character), not
an unlucky choice of candidate.

**The escape: the word semigroup is free inside it.** The package
map w -> (|w|, E(w), rho(w)) is injective on words (evidence/main.py
checks two bounded surfaces exhaustively, 510 + 363 words, no
collisions), so M restricted to words is a free sub-semigroup of the
solvable group it generates, and a bounded-defect function on the
words need not extend to that group. Nonzero class is in fact cheap
on the free word language: the counting function
phi(w) = #occurrences of the factor (1, 2) has junction defect

    phi(uv) - phi(u) - phi(v) = [u ends in 1][v starts with 2],

bounded by 1 on every pair, and exact homogenization
phibar((1)) = phibar((2)) = 0, phibar((1,2)) = 1 (every junction in
(1,2)^m is (2,1), so phi((1,2)^m) = m): nonadditive, hence a
nonzero bounded-cohomology class on the word language.

**The two cheap halves.** Each half of the entry's requirement is
individually available and individually useless:

- *Twin-odd with bounded defect, class zero.* rho(w) > 0 on every
  word (induction along (N1): positive coefficients, rho(letter)
  = 1), so s = sgn rho is identically +1 on words and -1 on the twin
  (rho -> -rho): it separates the twins, and its defect
  s(u) + s(v) - s(uv) = 1 is the bounded coboundary delta(1). An
  instrument can be twin-odd with bounded defect and still be
  cohomologically empty.
- *Nonzero class, twin-blind.* The counting classes above read the
  letter sequence only, which the twin flip leaves untouched.
- *Twin-odd and genuinely package-valued, but not a quasimorphism.*
  The honest twin-odd package quantity, the fixed point rho/D (the
  twin's fixed point is exactly its negative), is exactly
  power-invariant -- homogenization identically zero -- with defect
  already exceeding 90 at total length <= 10 and |rho/D| growing
  without bound along the standard words.

What is scarce is the conjunction -- twin-odd, bounded defect, and
nonzero class -- and that conjunction is the entry's open question,
stated on the card.

## (C7) Kesten-Goldie boundary certificates

For the Bernoulli affine recursion of the fair shortcut branches,
take the two equiprobable pairs (A, B) = (1/2, 0) and (3/2, 1/2).
Exactly:

    E[A] = 1,    E[log A] = (1/2) log(3/4) < 0,    E|B| = 1/4.

With m(s) = E[A^s] = (1/2)(2^{-s} + (3/2)^s): m(0) = m(1) = 1,
m'(0) = E[log A] < 0, and m is strictly convex with m(s) ->
infinity, so kappa = 1 is the unique positive solution of
E[A^kappa] = 1 (the interior dip is certified by m(1/2) < 1). All
logarithmic moments at kappa = 1 are finite (A has finite support),
and E[A log A] = (1/4) log(27/16) > 0. For centered arithmeticity:
the logarithmic atoms log(1/2) and log(3/2) have prime-exponent
vectors (-1, 0) and (-1, 1) in the (log 2, log 3) basis, with
determinant -1, so they are Q-linearly independent and cannot both
lie in h Z for any h > 0 -- the law of log A is nonarithmetic in the
centered sense (it is contained in an affine two-point lattice,
which the arithmetic-case literature explicitly distinguishes from
the centered notion). The two branch fixed points are 0 and -1, so
no point is almost surely fixed: nondegeneracy.

Per the cited implicit-renewal theorem, the stationary perpetuity
X = AX + B then exists (negative log drift) with exponent kappa = 1
and nonzero tail constant; since B >= 0 the stationary solution is
nonnegative, so its positive tail is C/t with C > 0. Replacing B by
-B couples the twin stationary solution as exactly -X. The theorem
is imported at its published hypotheses, not established here:

- C. M. Goldie, *Implicit renewal theory and tails of solutions of
  random equations*, Annals of Applied Probability 1 (1991),
  126-166.
- P. Kevei, *Implicit renewal theory in the arithmetic case*,
  Journal of Applied Probability 54 (2017), 732-749
  (arXiv:1609.07339); the centered-arithmetic definition is there.

evidence/main.py checks only the exact elementary certificates
listed above.

## Verification record and limitations

evidence/main.py re-checks every displayed identity in exact
integer/rational arithmetic: the coboundary identity and 2-cocycle
identity on the exhaustive bounded sweep, the homogenization witness
scan, the nine ladder pairs with (2), the four twin cycle-word
calibrations, the structure-group battery (injectivity,
anti-homomorphism, character, sgn rho, fixed point), the counting
class, the named-correction obstructions, and the Kesten-Goldie
certificates; its verdict line is selected from the computed
results. The computation cannot prove the all-word coboundary
formula -- (C1) does. The kill does not refute a future construction
whose values or defect genuinely involve rho and survive the twin
flip; it does show the bare D-sign triple cannot be repaired by
choosing a different primitive, since every primitive of that defect
homogenizes to a homomorphism.
