---
name: g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure
desc: |
  Open route purifying Zone II to its rough core: deep smallness
  events with 2-3-smooth Bezout cofactor reduce, after chain dedup,
  to an exact dimension-2 product inequality whose proper subspaces
  are precisely the class = maximal-run = one-chain-head quotient
  verified exhaustively at the base rungs.  The exponent-control leg
  is discharged as restated by a three-line anchor-origin lemma
  whose single hypothesis -- the origin lies on the anchor lattice --
  is exactly the surviving obligation: measured coverage diameters
  are 4, 5, 3 (not 2) and every recorded Zone-II head sits in an
  anchor-empty coset; the growth-law leg is deleted by a rung-local
  epsilon lemma whose derivation and finite record re-run from the
  committed evidence.  Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T01:10:00Z
updated: 2026-08-01T07:44:06Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure

[[g2_divergence/L568_coset_minimum_reduction/routes/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence/_index|evidence/]]: Exact stdlib probes: the exhaustive class/run/head quotient audit
on all unit cosets at the three base rungs (6,836 orbit states,
K1-K3 checked exactly), the height-threshold verification, and the
rung-local epsilon lemma's finite record (42-cell mediant chain to
K = 20000, minimum 561/1600, pinned spine minimum 1/3) with a
mechanism-independent Stern-Brocot audit, all run by main.py;
beside standalone regenerate-on-demand batteries -- the (19,12)
anchor/lemma/no-smooth spot checks and the coverage-diameter and
head-attribution probe pair with their byte-copied certified
engines.  The four-line threshold derivation lives under assets/.
main.py pins the four recorded verdicts it runs.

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

**Bridge obligations -- the ledger of the route's legs.**

1. *Anchor-relative exponent control: DISCHARGED AS RESTATED, with the
   restriction loud.*  The statement holds by a three-line lemma.  With
   P_k = ord_{D_k}(2), rho_k = ceil(log2(D_k D_{k-1})), the anchor set
   A(C) of a coset C = the units eta*q*3^gamma lying in C (eta = +-1,
   q in Q_k, 0 <= gamma < K_k), Lambda = dlog A(C), and "Zone II" for y
   meaning cyclic-dist(dlog y, Lambda) > rho_k:

   > For every odd D >= 3, every coset C, every anchor a in A(C), every
   > y in C, and every presentation y = a*2^i - m*D_k (i >= 0, m > 0):
   > if y is Zone II then i >= rho_k + 1.  Proof: 2^i = y*a^{-1} in
   > (Z/D)^*, so i is congruent to the least nonnegative residue t of
   > dlog(y) - dlog(a) mod P_k, hence i >= t >= cyclic-dist(dlog y,
   > dlog a) >= cyclic-dist(dlog y, Lambda) > rho_k, the last two
   > steps because a in A(C) puts dlog(a) in Lambda.

   No dlog is computed by the lemma; dlogs occur only inside Zone II's
   definition, which it quantifies over.  The SINGLE working hypothesis
   is a in A(C) -- the origin on the anchor lattice -- and it is
   load-bearing by witness: at (19,12) every recorded Zone-II head has
   small-exponent presentations from NON-anchor origins (25 = 3589*2 -
   D with zone distance 21; 47 = 225*2^5 - D; 73 = 3613*2 - D;
   75 = 1807*4 - D), so exponent control fails at i = 1 the moment the
   hypothesis is dropped.  The leg's surviving content is therefore
   ANCHOR SUPPLY -- which cosets and heads the anchor lattice reaches --
   and the measured answer is adverse on the recorded record: the exact
   symmetric Cayley diameters of J_k on the enriched anchor family are
   4, 5, 3, 5 at (46,29), (65,41), (84,53), (149,94) -- not <= 2, with
   the length-<= 2 balls covering only 25/48, 42/112, 27/32 cosets at
   the first three, and the (149,94) quotient (certified coordinates
   (2,2,2,8,30), index 1920) carrying distance histogram
   1, 18, 151, 671, 952, 127 over distances 0..5, computed twice
   independently (a bounded-local-dlog BFS certificate and a Smith-free
   exhaustive orbit-quotient enumeration agreeing byte-for-datum;
   both re-run from util/q2_probes/) -- and exhaustive forward-anchor
   attribution places EVERY recorded zone_ii_statement bad head (7 at
   three rungs, 11 at (149,94)) in a forward-anchor-EMPTY coset (0
   matching residues among 348/574/848/1692 anchor triples), at exact
   minimal enriched-word distances 3, 4, 3, 3, while the deep census's
   principal-coset nonanchor roots 463, 4571, 17787 are all anchored
   (47/1692, 147/2352, 5/4400 matches; 18/18 Zone-I controls pass; at
   (149,94) the class of 463 sits at distance 0 and the multi-root
   class {29, 239, 261, 1103} is one class at distance 4).  Two
   companion facts sharpen the supply picture at (149,94): the anchor
   family occupies exactly 32 of the 1920 classes -- consistent with
   the provable counting law that the anchored-class count is at most
   2*|Q_k^unit|*omega_k with omega_k = ord_{J_k}([3]) dividing
   gcd(K_k, exp J_k) (Lagrange plus the rung congruence; cap 36 here,
   attained only without collisions, and four anchor-collision buckets
   exist) -- and two calibration fits die on the exact datum: a
   ladder-stable volume law diam = round(log_g |J_k|) with
   g in [2.57, 3.18] predicts 7 where the diameter is 5, and the
   occupancy law "bad heads sit at word distance >= diam - 1" fails
   (distance of [11] is 3 = diam - 2).  The coverage leg is not
   bookkeeping: it is exactly where the recorded obstruction lives.
2. *Recursive growth bridge: DELETED by the rung-local epsilon lemma.*
   With beta_k = bitlength(D_k - 1), rho_k = ceil(log2(D_k*D_{k-1})),
   and eps_k = (rho_k + 2 - beta_k)/(rho_k + 1), the threshold
   clearance is rung-local: both Evertse-Ferretti thresholds clear at
   every rung with D_{k-1} >= 3 (rho_k >= beta_k + 1), eps_k >= 1/3
   with minimum exactly 561/1600 = 0.350625 on the 42-cell mediant
   chain through K = 20000 (attained at (569,359) -> (1054,665); the
   pinned transport spine's minimum is exactly 1/3 at (8,5) ->
   (19,12)), and C(eps_k) sits below the uniform C(1/5) everywhere on
   the record -- no ladder growth law of any shape is needed.  The
   lemma composes with the anchor-origin lemma above: a Zone-II smooth
   event presented from an anchor has height 2^i >= 2^{rho_k+1} >=
   2*D_k*D_{k-1}, clearing the large-height threshold at the rung
   itself.  The four-line derivation and its quantifier audit are
   committed at evidence/assets/rung_local_epsilon_PROOF_AUDIT.md; the
   sweep and a mechanism-independent Stern-Brocot reconstruction
   re-run from evidence/main.py, both pinning every figure above.
   Quantifier honesty: the threshold clearance is algebraic for
   arbitrary odd D_k, D_{k-1} >= 3, while the eps_k >= 1/3 floor and
   the constant comparison are finite-record facts on the recorded
   chains.

Also on record: the initial discrete log is NOT Euclid-computable from
this argument (after one exponent pin i the class positions are i + t
mod ord, but the pin itself needs enumeration or a dlog); the route's
count constant must be the quantitative-inequality subspace count, not a
rank-4 bound -- and the explicit dimension-2 count never beats the
trivial deep-regime alphabet bound index/2 at any certifiable index, so
the import's value here is structural (rung-uniform, factoring-free,
order-free), never numeric; and the finite lift/cofactor-exponent
domain for a sweep beyond the base rungs is a formulation obligation --
no such domain is pinned by the derivation, and imposing one silently
would test a different statement.

**Scope datum -- where the stratum lives.**  At the only fully
enumerable rung (19,12), the smooth-from-anchors stratum is EMPTY on
the recorded obstruction: all four recorded Zone-II heads {25, 47, 73,
75} have NO smooth presentation y = a*2^i - 3^beta*D from ANY of their
coset's 36 anchors through beta <= 40 (exhaustive per (a, beta)), and
every smooth presentation that does exist in range obeys i >= rho + 1
-- zero violations of the anchor-origin lemma (re-runs from
util/spot_19_12.py).  The stratum this route caps misses all of the
recorded deep witnesses at the base rung; the stratum may inhabit
deeper rungs, but the calibration burden now sits on the route.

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

**Posed sub-problem -- the loudness form.**  The anchor-supply
statement has an equivalent per-rung-computable restatement: with
delta_k the alphabet LOUDNESS -- the minimum over nontrivial characters
chi of J_k of the loudest letter's phase, max over letters w of
||chi(w)|| -- the transference pinch

    1/(3*delta_k)  <=  diam(J_k, W_k)  <=  (s_k^{3/2}/2) / delta_k

(lower bound an elementary arithmetic-progression floor; upper bound
Banaszczyk's transference theorem plus two elementary norm
conversions) converts the coverage leg, up to an explicit poly(s_k)
factor, into an S-unit character statement: the loudness law
delta_k >= |J_k|^{-c/s_k}.  The pinch holds at the fully computed
rung: delta = 1/5 exactly at (149,94), floor 1/(3*delta) = 5/3 <=
diameter 5, deafest character (1,1,1,2,9) in the certified
coordinates.  The loudness law is the renamed hard core, not a
discharge -- each per-rung instance is finitely decidable (the
(149,94) instance is ~36K character-letter evaluations), and any
all-rung composition inherits the declared poly(s_k) ~ k^{3/2} loss.
Equivalent alternative: prove the smooth stratum this route caps is
empty on the heads the coverage misses, collapsing the route to its
calibration.  The count side is closed as restated: the lemma pair
above attaches the dimension-2 count to every ANCHORED origin with no
growth input.  A floor bounds ambition from below: no O(1) uniform
diameter bound is possible on any subsequence with unbounded index
(the alphabet budget is <= 2k + O(1) letters, so diam >=
log|J_k|/log(2s_k+1) unconditionally) -- the correctly posed law is
the matched form diam_k = Theta(log|J_k|/log s_k), and its price is
an index-growth law for <2> mod D_k along the certified chain, an
object nothing in the corpus controls.

**First probe.**  Pin the transference bridge and battery the loudness
law: (i) verify Banaszczyk's constant and the l1/l2/l-infinity
conversion chain against the published statement (no machine content);
(ii) compute delta_k and the exact diameter at the remaining feasible
rungs (the (149,94) engines re-run from util/q2_probes/ --
joint_diameter_149_94.py and its Smith-free verifier
joint_diameter_verify_149_94.py -- and bound the local dlogs by the
S-part structure, so factored predecessors are in reach), testing the
pinch at every computed point.

**Lens.**  L568's zero-run dictionary verbatim: each counted class IS
one maximal run, and the +1 is priced exactly once per class at the
run-closing odd state.  The conclusion class is divergence-only (a
stratum cap serves the G2 divergence kill through L568's fenced
clause), so the twin-transportability rejection form does not cover it;
it is answerable to the ghost and the almost-all/all gap instead.

**What is not claimed.**  No all-rung bound; the quotient is exact
finite data on the three base rungs; the Subspace theorem is cited as
published mathematics, not implemented or machine-certified in the
evidence; the epsilon lemma's threshold clearance is algebraic at
every eligible rung while its eps floor and constant comparison are
asserted only on the recorded 42-cell chain and pinned spine (both
re-run from this entry's evidence); the coverage diameters and head attributions are exact finite
data at the tested rungs -- four values neither establish nor refute a
ladder-uniform diameter bound, and four anchor-empty heads do not prove
every future Zone-II head anchor-empty; the transference pinch's upper
bound is cited published mathematics with its constant-pinning owed
(the first probe), and the loudness law itself is open at every rung
beyond the computed instances; the smooth stratum is not all
of Zone II and is empty on the recorded base-rung obstruction, and no
statement is made about the rough core beyond its being the residual
target; no windowed minimum, inventory theorem, divergence statement,
or Collatz implication.
