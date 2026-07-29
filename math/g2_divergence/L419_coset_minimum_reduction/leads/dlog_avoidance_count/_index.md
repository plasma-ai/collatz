---
name: g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count
desc: |
  Open lead: published subgroup-interval counts bound the
  NUMBER of small coset elements, so the windowed bound restates
  equivalently as discrete-log avoidance -- the dlogs of the few
  small elements avoid the wall-relevant windows. Bridge priced:
  the consumable count theorem is prime-modulus and no listed
  nontrivial rung is prime -- named obligations DL-DOMAIN,
  DL-POSITION, DL-ANCHOR. Relocates the mystery from minimum size
  to dlog position. Tier-0 lead material.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-27T16:38:33Z
---

# g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count

[[g2_divergence/L419_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/evidence/_index|evidence/]]:
The DL-DOMAIN pricing check: certifies the prime/composite
applicability seam at the listed rungs, verifies the (LOC)
divisibility locus exhaustively over a stated box, and
re-derives the ladder and off-ladder index censuses with graded
primality labels. Exit 0 = green.

***

**Status: open.** Published anchor (displayed statement transcribed
from the publisher source; exponents no longer provisional): the
directly consumable count is M. Z. Garaev, "On Distribution of
Elements of Subgroups in Arithmetic Progressions Modulo a Prime",
Proc. Steklov Inst. Math. 303 (2018), 50-57, DOI
10.1134/S0081543818080060. For large prime p, a multiplicative
subgroup G of F_p^*, and an arithmetic progression I in F_p,

    |G ∩ I| = (1 + o(1)) |G||I|/p + R,
    |R| < (|I|^{1/2} + |G|^{1/2} + |I|^{1/2} |G|^{3/8} p^{-1/8}) p^{o(1)},

with inputs from Cilleruelo-Garaev,
Murphy-Rudnev-Shkredov-Shteinikov, and
Bourgain-Konyagin-Shparlinski-Garaev -- the display is Garaev's
theorem, and the surrounding basket (Heath-Brown-Konyagin via
Stepanov, Shkredov energy refinements) is not
interchangeable with it. The o(1), p^{o(1)}, and large-p threshold
are not explicit, so no evaluation of the display is a certified
numerical bound. Multiplying a coset g*G by g^{-1} turns an interval
into an arithmetic progression, so the display does count a
prime-field coset; it does NOT apply with a composite integer
substituted for p.

**The reformulation (equivalent).** Given |C ∩ [1, y]| <= E, the
windowed statement becomes: the window violates the bound only if the
base-2 discrete log of one of at most E small elements lands in it --
**windowed repulsion = dlog avoidance of a short list**. The pinned
(19,12) picture is the worked case: one small element, dlog
period-deep, anchored window clean. The surviving pooled null is the
statistical version; the pointwise avoidance clause is the missing
object, relocated to where
[[g2_divergence/L419_coset_minimum_reduction/leads/window_zone_localization/_index|window_zone_localization]]
shows it lives.

**Escape statement (Fourier fence).** Stepanov and energy methods are
polynomial-method and divisor-counting arguments, not the
completion/moment detour the fence prices; equidistributing the dlogs
themselves by character sums IS priced terrain and is not proposed --
the avoidance clause stays the honest residual.

**Bridge obligations (named, priced).**

- **DL-DOMAIN (prime supply or composite transfer).** Either prove
  that an infinite wall-relevant subsequence has prime D_k with
  nontrivial, controlled index, or prove a residue-ring analogue
  uniform in the actual composite D_k, with CRT factor losses and
  zero divisors explicit in the error term -- merely writing
  p = D_k in the prime display is invalid. The
  Bourgain-Konyagin-Shparlinski multiplicative-translates line works
  in residue rings and is the candidate source for the second horn;
  its bound shapes differ from the prime display and the transfer
  loss must be stated. The executed seam makes
  this concrete: among the rungs in L419's live evidence, exactly
  D = 5 and D = 13 are prime, and both have index 1 (<2> is the
  whole group -- no avoidance content); the first order-rich,
  index-4 rungs are already composite, by certified factorization
  7153 = 23 * 311 and 5077565 = 5 * 71 * 14303 (exhaustive trial
  division -- certificates, not diagnostics); and every listed later
  prose rung through (149,94) is composite by a checked proper
  divisor (their full factorizations sit behind the factoring wall
  and are not claimed). So the prime-field theorem reaches no listed
  nontrivial L419 coset.
- **DL-POSITION (anchored avoidance).** Assuming DL-DOMAIN supplies
  |L(Y)| <= E_k small-element dlogs, prove they avoid every
  wall-relevant anchored window, separately per sign and per
  prime-side ledger, index retained. A cardinality bound permits all
  E_k exceptional dlogs to sit inside one prescribed window; no
  published count constrains their positions. This is a genuinely
  new zero-density statement for dlogs in short anchored windows --
  the honest residual, unchanged. Character-sum equidistribution of
  the dlogs would re-enter the Fourier fence and needs its own
  escape statement.
- **DL-ANCHOR (window identification).** Identify the wall-relevant
  offset windows Omega_k and prove their offsets agree with the
  exponents the avoidance list counts, for both signs and both prime
  ledgers. Generic intervals or averages over offsets do not
  discharge this quantifier.

**DL-DOMAIN's prime horn: the locus, and what the data does not
support.** For a prime p not in {2,3}, a primitive root g mod p, and
i2 = ind_g 2, i3 = ind_g 3:

    p | 2^A - 3^K  <=>  A*i2 ≡ K*i3 (mod p-1),   (LOC)

both directions immediate after taking indices, since ind_g is an
isomorphism (Z/p)* -> Z/(p-1). So compositeness of a conductor by
any fixed small prime is ONE linear condition on the rung exponents
-- the bad set is an explicit union of arithmetic progressions in
(A, K), checkable without factoring D. (LOC) turns "the listed
conductors happen to be composite" into a statement with a
mechanism; a future proof that ladder conductors are eventually
composite would have to drive it. It does not close the horn: within
the censused range the ladder rung (46,29) has no prime factor below
200 at all (least factor 39409). The index side is data-starved and
must not be over-read: among mediant-ladder rungs whose index is
computable, the prime conductors are exactly D = 5, 13, 139 -- at
(5,3), (8,5), (11,7) -- all of index 1; but OFF the ladder the
pattern fails outright (among prime D = |2^A - 3^K| < 2^26, 55 of 95
have index > 1, indices up to 420), so "prime => index 1" is no
structural law, and membership 3 in <2> mod D is likewise
unstructured. The honest reading: the prime horn is **unsupported at
the computable ladder rungs, not refuted** -- the binding obstruction
is sample size (three testable prime ladder rungs; the index needs
ord_D(2) and hence the factorization, behind the recorded factoring
wall).

**Bridge data (per-rung).** Certified order/index data at the
computable rungs: ord ~ D^0.84 at (19,12) and D^0.90 at (27,17),
index 4 at both, by exact division of phi(D) from the certified
factorizations. Order lower bounds are free; index caps need
factoring -- data-starved past the factoring wall, priced honestly.
**Upgrade:** persistent index caps make E explicit. **Kill:** if
ord/D^theta degrades along rungs, the counts trivialize.

Check: `evidence/main.py` (deterministic, stdlib-only; parses the
rung list from L419's live evidence rather than hand-copying it;
certifies the applicability seam, verifies (LOC) exhaustively over a
stated box, re-derives the ladder and off-ladder censuses with
graded primality labels -- a Miller-Rabin composite verdict is a
certificate at any size, a prime verdict only below the proved
Sorenson-Webster bound; runtime a few seconds).

**Sign-site.** The prime-field count and the (LOC) census are sign-blind.
The +1 enters only in DL-POSITION and DL-ANCHOR, through the section recurrence
b_(t+1) = (b_t + (b_t mod 2) D)/2: an odd state consumes +D, and the anchored
window records where those carries close.  Until the exceptional discrete logs
are placed in these section windows, the count theorem has not engaged the
additive sign-site.
