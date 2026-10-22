---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection
title: Signed renewal selection and its integer price
desc: |
  Survival coefficients expose a signed feedback construction.
  Nonnegative feedback cannot cover all words; a canonical signed
  row can pass relative escape at an unaffordable price.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# Signed renewal selection and its integer price

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/adaptive_contact|adaptive_contact]]: The retained rank-twelve control has a nonzero binary discrepancy
and a two-function contact module while the immediate cone repair
still fails. The determinant is computed exactly.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/determinant_bridge|determinant_bridge]]: Restricted renewal degrees make the determinant quotient short.
The exact two-row relative criterion is valid, but the available
uniform counting bound cannot certify it at any degree slack.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/evidence/_index|evidence/]]: A retained signed renewal row, exact rotated and retry-delay
conductor controls, the original contact duals, and coupled clocks.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/nonnegative_feedback|nonnegative_feedback]]: For every sufficiently long length, a binary window defeats all
nonnegative renewal feedbacks at every permitted valuation,
regardless of coefficient height.

***

This author-recorded argument by Plasma AI attacks the uniform
supplier in the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|relative-width
sketch]]. It keeps both the degree and integer-height obligations.
The construction succeeds on a retained full binary window at an
actual parameter scale. Two proposed uniform selection rules fail
by the arguments below. The full arbitrary-word supplier is open.

## The renewal construction

For a binary window put

```text
H_M=sum_(n<M)c_n z^n, c_0=1, c_(n+1)=2^(b_n)c_n,
S_M=1-(1-2z)H_M mod z^M
   =sum_(n=1)^(M-1)(2c_(n-1)-c_n)z^n.
```

The nonzero coefficients of S_M occur exactly at holding transitions.
In the variable w=2z they are the successive masses 2^(-j),
where j counts the holding transitions. Their positions remain
arbitrary. This is the exact survival representation, not the
continuous-ratio relaxation.

After a prospective monomial cancellation let K=M-v, m=L-v,
and r=M-L-1. Thus K=m+r+1. Seek integral U,V with

```text
V S_K-U=0 mod z^K,
deg U<=m, deg V<=m-1,
V(0)>0, sum_(j>=1)|V_j|7^(-j)<=V(0).             (1)
```

Then P=V-U and Q=(1-2z)V have degrees at most m and
contact K with H_K. Their joint height is at most three times
that of U,V. Restoring z^v gives the original degrees and contact;
removing it again preserves the full relative ratio.

Condition (1) gives relative escape on 1/8<q<=251/2000 for
M>=32. Indeed, writing ell=deg Q<=m and theta as in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/contracting_windows|the
weak-cone estimate]],

```text
Q(q)>=(1-2q)(1-7q)V(0),
N(Q)<=4(7/2)^(ell-1)V(0).
```

The resulting error-ratio bound is the old bound multiplied by
at most 4/[7(1-2q)]<=4000/5243<1. Thus its exact strict
margin also proves this implication. This can allow a row whose
Q itself does not satisfy the original coefficient cone.

If U,V are coprime, the only possible common factor of P,Q
is 1-2z. Cancelling it leaves denominator V, which satisfies
the original weak cone directly, and contact K is unchanged.
For an integral numerator the factor-height bound of
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]]
prices this division by exp(O(M)). A general additional gcd
requires a new final relative test; no inheritance under arbitrary
division is asserted.

This gives a concrete signed feedback problem with a sparse
coefficient sequence. It does not prove (1) exists or bound the
integer needed to clear a rational solution's denominators.

## A nonnegative renewal does not supply arbitrary words

A first construction would write V=V(0)(1-B), with B(0)=0
and all coefficients of B nonnegative. Even allowing U arbitrary
real coefficients and allowing unlimited height, this fails at all
valuations on some binary windows for every M>=512. The
[support obstruction](nonnegative_feedback.md) proves it and
assembles one infinite choice word missing this class at every
sufficiently late shifted window.

The failure is a support issue. A positive mass shifted onto a
zero coefficient cannot be cancelled by another nonnegative term.
The full signed feedback problem permits those cancellations.
Increasing a nonnegative feedback's height or adding more of its
allowed lags cannot repair the obstruction. This conclusion is
about the renewal ansatz, not every signed denominator.

## A signed row at the actual n=11 scale

The [retained exact input](evidence/assets/signed_row.json.xz)
contains the full 1927-bit word and every coefficient of V in
signed hexadecimal notation. The other entries are reconstructed
exactly by U=(V S_M)_(<M), P=V-U, Q=(1-2z)V. Thus no
polynomial row is specified merely by a solver status or a summary.

For k=2048, d=17, D=3^17, x=2^24, M=1928, L=1205,
the primitive pair has

```text
deg P=1205, deg Q=723, coefficient height <2^10132,
QH_M-P=0 mod z^1928, gcd(P,Q)=1.
```

It satisfies (1), and its strict relative inequality is checked
directly at q=x/D. That point need not lie in the smaller band
used by the sufficient theorem. Its coefficient height, even
after multiplication by c_(L+1) to enter the normalized integer
kernel, is below D^(M/4). This is a finite supplier at the actual
local parameters, not an eventual literal-height contradiction.

The same word satisfies every support obstruction from the preceding
section, for every allowed valuation. Therefore every renewal
feedback at those degrees needs a negative coefficient; the displayed
feedback has both signs. This demonstrates the effect of signed
cancellation without claiming coverage of other words.

The row was constructed by exact linear algebra after cancelling
powers of two from each matrix row. The first square system has
722 equations; its normalized entries have at most 26 bits.
These are properties of the retained input, not universal bounds
on the normalized matrix or on its determinants.

## The canonical signed row still has an arithmetic failure

A natural rule is to start with the unique renewal contact line
of degrees deg U<=L, deg V<=r, and accept it when it passes
the real cone. [[theory/g1_tower/L755_rotated_renewal_conductor/_index|L755]]
refutes that rule's uniform height assertion, after all cancellations.
At each scale it constructs a rotated two-run binary word whose
canonical primitive row satisfies

```text
sum_(j>=1)|Q_j|7^(-j)<(4/5)Q(0),
|Q(q)|>N(Q)(2q)^M/(1-2q), 0<q<=1/4,
log_2 height(P,Q)>9M^2/256-O(M).
```

The last bound defeats D^(M/4)exp(O(M)) at the logarithmic
scales. The phase is obtained by a weighted coefficient maximum,
not by a recurrence census. The row is already primitive and
coprime, so no factor cancellation removes its cost.

The following exact controls illustrate the construction:

| M | period p | phase s | coefficient bits | conductor bits |
| --- | ---: | ---: | ---: | ---: |
| 64 | 24 | 20 | 144 | 120 |
| 128 | 48 | 40 | 576 | 528 |
| 512 | 192 | 160 | 9216 | 9024 |

The replacement on this entire counterfamily is explicit. Permit
deg V=p=r+1 and take the period denominator 1-2^h z^p.
After cancelling the known factor 1-2z, the resulting original
pair has degree p<=L, height 2^h and full-interval relative escape.
Thus this failure settles the canonical first-row price, while
leaving the desired selection from the whole contact module open.

## What the adaptive construction still owes

The [exact contact-module control](adaptive_contact.md) also shows
that a new binary discrepancy can introduce a different rational
function without immediately repairing the cone. A construction
cannot infer real success just from this change of function.

[[theory/g1_tower/L756_renewal_degree_price/_index|L756]]
recovers the arithmetic part with an unbounded degree allowance.
For every binary word, r+ceil(M/d) renewal denominator degrees
supply a nonzero integer row with

```text
log_2 height(P,Q)<=9Md/128+O(M).
```

This is affordable, including the normalized-kernel scale, but has
no asserted cone. A two-run conductor and irreducible binomial
resultant prove the matching-order limitation: at every valuation,
some words require Omega(M/d) extra renewal degrees before any
row can meet the price, even after all cancellations. Their period
row then gives a complete cheap relative repair. Hence a bounded
number of retries cannot be the uniform arithmetic rule.

The surviving construction must select another row when either
its cone or its integral price fails. One option is to continue
through the rational polynomial Euclidean contact rows and their
polynomial combinations, pricing monomial losses. The short-row
theorem does not put its row in the cone. The
[two-row determinant bridge](determinant_bridge.md) also stops:
even granting a nonzero evaluated determinant, its uniform norm
and degree prices cannot satisfy the derived real-error inequality.

The required theorem is a total delay bound for putting a useful
real cone direction in the affordable span within m<=L, uniformly
in every binary word. The [rounding lemma](../short_span_rounding/_index.md)
then supplies an integer row at an additional exp(O(M)) cost,
including when rounding changes its leading valuation. The weak
renewal cone has the fixed margin that lemma requires.

L756 settles arithmetic recovery by itself; it does not put the
real direction in the resulting span. A full short kernel basis
cannot be assumed: on its actual binary family every affordable
row shares the period function and the span misses Omega(M/d)
directions. Its period direction is successful, so the missing
membership statement remains possible and needs its own binary
argument. Cone feasibility in the full kernel alone does not suffice.

The positive-realizer implication retains
the literal y=Z_k-1 and all provisional height and membership
premises of the owning sketch; no signed-rational conclusion follows.
