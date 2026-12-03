---
name: research/g2_divergence/coset_minimum_reduction_l419/leads/stewart_two_base_engine
desc: |
  Open lead: Stewart's effective two-base digit-count theorem is
  the published unconditional repulsion nearest this arithmetic (a
  large integer cannot be digit-simple in base 2 and base 3 at once,
  by Baker's method); carrying it to the ledgers of one rational at
  the conductor is the open bridge. Bridge assessed:
  the executed crossover shows valid swept floors never exceed one
  nonzero digit against 18-bit window demands -- the engine yields
  nothing at computed scales; the asymptotic value sits behind ST-ALIGN,
  ST-LOCALIZE, ST-SCALE. Tier-0 lead material.
tags: []
sources: []
research_state: blocked
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-12-02T21:29:29Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/stewart_two_base_engine

[[research/g2_divergence/coset_minimum_reduction_l419/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l419/leads/stewart_two_base_engine/evidence/_index|evidence/]]: The Stewart crossover check: recomputes both signed coset
minima at L419's live rungs, sweeps the published floor over
disclosed constants against the recorded window demand, and
exits nonzero if any valid swept floor reaches the demand.
Exit 0 = green.

***

**Status: open.** Published anchor (statement verified against the
primary text; cited as literature, not refiled): [[../library/stewart_1980_two_bases/theorem_1|C. L. Stewart
(card claims checked)]], "On
the representation of an integer in two different bases", J. reine
angew. Math. 319 (1980) 63-72, Theorem 1 (printed p. 64). For
integers a, b, n > 1 and digits alpha in [0, a), beta in [0, b), let
L_{alpha,a,beta,b}(n) count the base-a digits of n unequal to alpha
plus the base-b digits unequal to beta. If log a / log b is
irrational, then for n > 25

    L_{alpha,a,beta,b}(n) > loglog n / (logloglog n + C(a,b)) - 1,

where C(a,b) > 0 is effectively computable (Baker plus
Loxton-van der Poorten) -- effective but not explicit. Taking
(a,b,alpha,beta) = (2,3,0,0) bounds the total number of nonzero
base-2 and base-3 digits from below; the sum of the two digit sums
is at least this functional (Stewart's own Senge-Straus remark, same
page). This is repulsion, unconditional and effective, in exactly
the BOTH PRIMES arithmetic: sparse 2-representation plus sparse
3-representation forces a few-term S-unit equation, which two-log
linear forms contradict. Surveyed frontier: no published
unconditional improvement of loglog to a log-power was located;
adjacent recent work constructs integers with small digits in
multiple bases -- the opposite direction. The exact 1980 statement
is the frontier.

**Transfer sketch.** A windowed smallness event makes the 2-adic
ledger of -b/D locally sparse (a zero-run of length ~log2(D/y)); if
the 3-side ledger of the SAME rational is simultaneously sparse in an
aligned window, the anchored-window identities expand the event into
a five-term 2-3 form with two bounded coefficients, controlled by
two-log Baker (Laurent-Mignotte-Nesterenko class), anchored at the
conductor. This supplies only the recorded doubly logarithmic bound,
not the required polylogarithmic window estimate. It is survey context
until an exact locality/alignment bridge and a quantitatively sufficient
special-family improvement are established; the
[[research/frontiers|CV1 scope barrier]] applies. **Escape statement for the joint
pin:** the pinned "joint <2,3> cap trivial" witness concerns the
<2,3>-coset minimum; Stewart's functional is digit complexity of the
ledgers, a different quantity.

**What the entry needs (the windowed target).** Write
D_k = |2^{A_k} - 3^{K_k}| and let the transported hover coset at
rung k be either sign of +-3^b (D_{k-1})^{-1} <2>. For the
wall-relevant offset windows Omega_k -- still unidentified, kept as
an explicit quantified input -- the needed statement lower-bounds

    min over t in J, least chain heads only, of [b 2^t mod D_k]

for every J in Omega_k, with a threshold carrying the subgroup
index, the sign, and the prime-side ledger separately (one joint
<2,3> minimum is not a substitute -- the pinned shape). By the
zero-run dictionary (L568's clause (1), unconditional; the same
law was L419's EXACTNESS clause, and L419 is refuted as written
on its bookkeeping predicate, not on this clause) a violation at
offset t is exactly a long zero-run in the digit stream of
-b/D_k, so the needed statement and Stewart's functional read the
same ledgers -- but locally versus globally.

**Implication direction: weaker-but-informative.** Strength delivered
is doubly-logarithmic in the value scale -- real but far below the
polylog occupancy targets. **Bridge obligations (named, with what each
requires):**

- **ST-ALIGN (local-to-one-integer alignment).** Uniformly in the
  rung, sign, prime side, and J in Omega_k, construct from every
  failure of the windowed bound a positive integer N with
  log N ~ log D_k such that the local base-2 zero-run and the
  aligned base-3 arrival data force a global upper bound on
  L_{0,2,0,3}(N) strictly below Stewart's floor. A local zero-run
  alone does not control digits outside the window, so this is not
  contained in Stewart's theorem. The natural 3-side weld rides
  [[theory/wall/wallb/connector/L402_am3_arrival_lock/_index|L402]] -- but
  no weld is filed: the RIDER of
  [[theory/g2_divergence/L417_carry_four_gap_reduction/_index|L417]]
  (refuted as written) keeps the funnel weld to L419 as residual
  naming, and the defect record of
  [[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]]
  finds L402's canonical tail and typing source-only; the tail is
  proved on L402's card (its clause (ii)) and the typing is not. So
  ST-ALIGN may use only the raw 2-side ledger plus 3-adic valuations,
  and that tail, until a weld is filed as its own claim.
- **ST-LOCALIZE (global mass to every anchored window).** Prove a
  window-distribution lemma for the nonzero digits ST-ALIGN
  produces: for every J in Omega_k, enough of Stewart's global digit
  mass must fall in the digits corresponding to J, after
  least-chain-head deduplication. A total digit count can
  concentrate entirely outside one prescribed window; no pigeonhole
  gives this quantifier.
- **ST-SCALE (strength upgrade).** Make the resulting local floor
  reach the windowed threshold. The recorded window W = 200000 asks
  for ceil(log2 W) = 18 bits at Poisson scale y = D/W.

**The crossover (the kill clause, executed at computable
scales).** The executed check recomputes both signed full-period
coset minima at the rungs in L419's live evidence (through
D = 5077565), and evaluates Stewart's floor across the disclosed
sweep C in {0, 1, 5, 10, 50} there and at the author-recorded prose
rungs through (149,94) (D ~ 6.7e42, floor only -- no minimum claimed
there). The published constant is effective but not explicit, so
this is a sensitivity diagnostic, not a numerical theorem
application. Result: the largest valid integer consequence anywhere in the disclosed
sweep (C > 0, n > 25) is exactly "at least ONE nonzero digit" -- vacuous
for every positive integer -- and even the formally optimistic C = 0
floor stays below 2.013 through (149,94), against window demands of
18 bits. The window anchors being unidentified, the Poisson-scale
demand is the executed proxy; on it the engine yields NOTHING at
computed scales -- its entire value is asymptotic, conditional on
ST-SCALE. Check: `evidence/main.py` (deterministic, parses the rung
list from L419's live evidence rather than hand-copying it, exits
nonzero if the crossover verdict changes; runtime under 2 s).

**Upgrade.** Any improvement of loglog to a log-power for the special
rationals -b/D at S-unit conductors (the general theorem ignores the
family's CF-ladder structure). **Kill:** if wall-relevant windowed
events carry zero-runs shorter than the Baker loss, the engine yields
nothing -- compute the crossover once the window anchors are
identified (the executed Poisson-scale sweep above is the strongest
anchor-free form; the anchored form stays owed).

**Sign-site.** Stewart's global digit theorem is sign-blind by itself.
The +1 enters only through ST-ALIGN: at offset t the section representative
obeys b_(t+1) = (b_t + (b_t mod 2) D)/2, and an odd state consumes the additive
+D carry.  ST-ALIGN must carry those section positions into the base-2/base-3
integer without replacing them by the quotient orbit; otherwise the theorem
has not touched the additive sign-site.
