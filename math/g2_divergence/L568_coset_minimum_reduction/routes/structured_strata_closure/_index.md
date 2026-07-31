---
name: g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure
desc: |
  Open route purifying Zone II to its rough core: deep smallness
  events with 2-3-smooth Bezout cofactor reduce, after chain dedup,
  to an exact dimension-2 product inequality whose proper subspaces
  are precisely the class = maximal-run = one-chain-head quotient
  verified exhaustively at the base rungs, so the quantitative
  Subspace count caps the smooth stratum rung-uniformly with no
  order or factoring input.  Two named bridge obligations remain.
  Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T01:10:00Z
updated: 2026-07-31T01:10:00Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure

[[g2_divergence/L568_coset_minimum_reduction/routes/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence/_index|evidence/]]: Two exact stdlib probes: the exhaustive class/run/head quotient
audit on all unit cosets at the three base rungs (6,836 orbit
states, K1-K3 checked exactly), and the exact-power verification
that the anchor-relative Zone-II radius clears the dimension-2
inequality's height thresholds on every recorded spine cell.
main.py pins both recorded verdicts.

***

**Status: open.**  A route on the surviving question of
[[g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/_index|zone_ii_statement]]
-- bound N^II in the deep regime -- by splitting the Zone-II census at
its structure: the heads whose Bezout cofactor is 2-3-smooth form a
stratum a published, CV1-clean counting theorem can cap; what remains is
a strictly smaller, S-unit-free target for the missing repulsion
statement.

**The finite quotient, verified.**  A tested event is a run-closing odd
head y = b*2^i - m*D with 2y < D, m > 0, and m 2-3-smooth; its class is
the rational line through (2^i, m).  On all six unit cosets of the base
rungs (5,3), (8,5), (19,12) -- 6,836 orbit states exhausted -- every
smooth-cofactor class is exactly one maximal no-wrap doubling block and
carries exactly one run-closing odd head, in exact agreement with L568's
zero-run dictionary (maximal runs in census bijection with run-closing
odd coset elements): the six classes are (D,b; y,i,m) = (13,1; 3,4,1),
(7153,1; 1039,13,1), (7153,1; 1159,16,9), (7153,5; 3087,11,1),
(7153,11; 1069,11,3), (7153,29; 271,8,1).  The first wrap changes the
cofactor 2m -> 2m+1 and leaves the class, so classes never merge across
wraps.  Checked beside it, exactly: within-period orbit injectivity with
unique value-position pins (K1); the reduced-height identity
H(1 - 2^{-Delta}) = 2^Delta for 1 <= Delta <= 128 (K2); the identity
b/D - m/2^i = y/(D*2^i) at every state with primitive numerator y at
every odd state (K3).  A parity refinement falls out of the data: at a
positive-cofactor odd head m is odd, so a nominal 2^alpha 3^beta smooth
cofactor has alpha = 0 after chain dedup -- m = 3^beta universally on the
deduped stratum.

**The corrected import.**  The Evertse-Schlickewei-Schmidt
exp((6n)^{3n}(r+1)) theorem counts solutions of an S-unit EQUALITY and is
not the quantitative constant for this inequality -- the correct genre is
the dimension-2 quantitative Subspace theorem in product-inequality form.
With m = 3^beta and x = (2^i, 3^beta), the linear forms
(b*X_1 - D*X_2, X_2) at infinity and (X_1, X_2) at the 2- and 3-adic
places give the exact normalized product y/(2^i)^3, so the smallness
event y < (2^i)^{1-eps} is a sufficient instance of the dimension-2
product inequality, and each proper subspace in the conclusion is one
projective class -- exactly one class of the verified quotient, hence at
most one deep head each.  For eps = 1/5 the Evertse-Ferretti large-height
threshold specializes here to max(D^{1/9}, 2^{10}), and exact power
comparisons verify that the anchor-relative Zone-II radius clears both
the small-form and height thresholds on every recorded target spine cell
from (19,12) through (149,94).  The count is rung-uniform and consumes
neither ord_D(2) nor any factorization; no Baker or anchored input
enters (CV1-clean).

**Bridge obligations -- the route's open legs, both explicit.**

1. *Anchor-relative exponent control.*  Every counted coset/event needs
   an anchor whose Zone-II distance controls the unwrapped exponent i;
   without it the product-inequality instance does not attach to the
   Zone-II census.  This is the route's hard leg.
2. *Recursive growth bridge.*  The ladder must supply a fixed growth law
   (of the shape D_prev^4 >= D) making the threshold clearance uniform;
   it is verified only on the six recorded target cells, not proved
   along the ladder.

Also on record: the initial discrete log is NOT Euclid-computable from
this argument (after one exponent pin i the class positions are i + t
mod ord, but the pin itself needs enumeration or a dlog); the route's
count constant must be the quantitative-inequality subspace count, not a
rank-4 bound; and the finite lift/cofactor-exponent domain for a sweep
beyond the base rungs is a formulation obligation -- no such domain is
pinned by the derivation, and imposing one silently would test a
different statement.

**What landing buys.**  The smooth-cofactor stratum of the Zone-II
census capped rung-uniformly by a published counting theorem, purifying
the surviving head-count question to the rough-rough core: the missing
repulsion statement gets a strictly smaller target with all S-unit
structure removed.  Through L568's fenced conditional clause this prices
the structured fragment of the windowed demand on L528's center gate; no
kill is claimed, and the inventory clause stays as L568's row fences it.
The rest of the subspace-theorem corpus is on record as blind here
(three checked derivations, K1-K3): this instance is the unique
surviving import of its genre.

**Posed sub-problem.**  Write the corrected dimension-2
quantitative-inequality count with its explicit subspace-count constant
and nondegeneracy split, then discharge the two bridge obligations as
lemmas: (1) the anchor-relative exponent statement on the recorded
spine, (2) the ladder growth law making the eps = 1/5 threshold
clearance uniform.

**First probe.**  Pin the finite lift/cofactor-exponent domain and run
the comparison sweep: predicted class counts from the quantitative
inequality against exhaustive smooth-cofactor enumeration on the next
certified rungs -- exact, stdlib, factoring-free on the smooth stratum.

**Lens.**  L568's zero-run dictionary verbatim: each counted class IS
one maximal run, and the +1 is priced exactly once per class at the
run-closing odd state.  The conclusion class is divergence-only (a
stratum cap serves the G2 divergence kill through L568's fenced
clause), so the twin-transportability rejection form does not cover it;
it is answerable to the ghost and the almost-all/all gap instead.

**What is not claimed.**  No all-rung bound; the quotient is exact
finite data on the three base rungs; the Subspace theorem is cited as
published mathematics, not implemented or machine-certified in the
evidence; the smooth stratum is not all of Zone II, and no statement is
made about the rough core beyond its being the residual target; no
windowed minimum, inventory theorem, divergence statement, or Collatz
implication.
