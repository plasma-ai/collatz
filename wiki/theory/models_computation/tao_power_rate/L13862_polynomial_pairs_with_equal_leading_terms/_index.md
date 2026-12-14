---
name: theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms
desc: |
  At two polynomial values of one integer, compare
  the late odd counts and states with those from
  one rounded real sample and a random translate.
  The degree of the difference sets the scale of
  the translation. The comparison includes the
  joint law of any two invariant marks.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L13862
statement: |
  Assume the finite-place rational Subspace Theorem.
  On positive integers use T(2x)=x, T(2x+1)=3x+2.
  Let J_t(z) count odd departures in the first t
  steps and put L_t(z)=(J_t(z),T^t z).
  Fix integer polynomials P,Q of degree d>=2 with
  the same positive leading coefficient and with
  m=deg(Q-P) satisfying 1<=m<d. Fix 0<a<b and a
  bounded real interval I of positive length.
  For real W tending to infinity let n,u be uniform
  respectively on the integers and on the reals in
  (aW,bW]. Independently of u take V uniform on the
  integers in W^m I. Put X=floor(P(u)), K=log_2 W
  and gamma=1-(log_2 3)/2. Uniformly in integer
  t>=dK/gamma the total variation distance between
  the laws of (L_t(P(n)),L_t(Q(n))) and
  (L_t(X),L_t(X+V)) tends to zero. The same holds
  for (f(P(n)),g(Q(n))) and (f(X),g(X+V)) uniformly
  over all marks f,g on the positive integers with
  f(Tz)=f(z), g(Tz)=g(z) for every z.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13861]
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms/_proof|_proof]]: Read two words at each early date. If the leading
frequencies cancel, use the polynomial difference.
Across a short gap keep the two count corrections
fixed. After the gap both paths can use the same
floors, each with its own count correction.

***

**The late counts and states for consecutive squares
have the same joint law up to vanishing error as
those for a rounded real square and its random
translate.**

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on positive
integers. Let $J_t(z)$ count odd departures in the
first $t$ steps from $z$. Put
$$
 L_t(z)=(J_t(z),T^t z),\qquad \gamma=1-\tfrac12\log_2 3 .
$$
Assume the finite-place rational Subspace Theorem.
Fix $P,Q\in\mathbb Z[x]$ of degree $d\ge2$ with the
same positive leading coefficient and suppose
$$
                    1\le m=\deg(Q-P)<d .
$$
Fix $0<a<b$ and a bounded real interval $I$ of
positive length. For real $W\to\infty$ put $K=\log_2 W$.
Take a uniform integer $n$ and a uniform real $u$
in $(aW,bW]$. Put
$$
 X=\lfloor P(u)\rfloor,\qquad
 V\ \text{uniform on }\mathbb Z\cap W^m I
                  \text{ independently of }u .
$$
All four starts below are positive for large $W$.
Write $d_{\rm TV}$ for the supremum of the absolute
difference of event probabilities. Uniformly for
integers $t\ge dK/\gamma$,
$$
 d_{\rm TV}\left(
    \mathcal L(L_t(P(n)),L_t(Q(n))),
    \mathcal L(L_t(X),L_t(X+V))
           \right)=o(1).                                    \tag{1}
$$
For any two marks $f,g$ on the positive integers
with $f(Tz)=f(z)$ and $g(Tz)=g(z)$ at every $z$,
$$
 d_{\rm TV}\left(
   \mathcal L(f(P(n)),g(Q(n))),
   \mathcal L(f(X),g(X+V))
           \right)=o(1)                                     \tag{2}
$$
uniformly in the marks. Each mark has countable image.

## What it says

Take $P(n)=n^2$, $Q(n)=(n+1)^2$. Then $m=1$ and
one can use $V$ uniform on the integers in $[-W,W]$.
For instance, the probability that exactly one of
the two squares reaches one differs by $o(1)$ from
the corresponding probability for $X,X+V$. The test
in (1) can also use both exact counts and both sites
and can vary with $W$.

## What it does not give

The comparison does not determine the limiting
probability of disagreement. It asserts neither
independence of the marks nor a meeting of the
paths. A constant difference is outside the
hypotheses.

## Comparison

[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_index|L13861]]
compares one polynomial sample with its rounded
real sample. Here both polynomials use the same
integer. After a gap around $mK/\gamma$ the proof
uses one common sequence of words with two possibly
different counts.

## Standing

Proved, tier 0, recorded by Plasma AI. A working text
on polynomial differences gave the argument for (1).
A separate reader (Astra), distinct from the writer
and the author of this card, checked the cancellation
of the leading frequencies, the order of the grid
choices and the comparison at the common words.
The proof here derives (1) and its consequence (2).
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_index|L13861, proof §§1–7]]
supplies frequency separation, the estimate with
arbitrary bin weights and the approximation by
interval maps for (1). Separation uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three in fixed dimension for
each subdivision. The library checked the statement
against the page image and imports the classical
theorem.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
gives agreement in both count and site for a unit
change of a floor in (1), outside a set of vanishing
probability. Formula (2) uses (1) alone.

## How to verify

Give both early lists the same run boundaries.
Check the surviving degree when all combined
frequencies vanish, including $m=1$. Fix the
early grids before shrinking the gap. Compare the
two floors at the second exponent, allowing both
signs of the unit error. In each late interval
project one test of both inputs to the same word.

## Roadmap

- [x] Compare the joint laws in (1) and transfer invariant marks.
- [ ] Independent adversarial verification for tier 1.
