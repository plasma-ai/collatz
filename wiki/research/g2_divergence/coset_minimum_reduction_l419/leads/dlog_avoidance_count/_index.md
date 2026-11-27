---
name: research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count
desc: |
  Open lead: the windowed bound restates as discrete-log avoidance
  of a short list -- named obligations DL-DOMAIN, DL-POSITION,
  DL-ANCHOR, assessed against the prime-modulus count theorem. The
  (PRUNE) incidence sieve confines the transport route's re-entry
  lanes by any known divisor at any depth (sign-swap lane empty at
  21 of 38 pairs), so DL-POSITION is needed only in the surviving
  lanes; the phase coordinate stays congruence-invisible. Tier-0
  lead material.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-11-25T07:28:20Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count

[[research/g2_divergence/coset_minimum_reduction_l419/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/evidence/_index|evidence/]]: The DL-DOMAIN applicability check: certifies the prime/composite
applicability seam at the listed rungs, verifies the (LOC)
divisibility locus exhaustively over a stated box, and
re-derives the ladder and off-ladder index censuses with graded
primality labels. Exit 0 = green.

***

**Status: open.** Published anchor (displayed statement and exponents
transcribed from the publisher source): the directly consumable count is
[[../library/garaev_2018_steklov/theorem_1|M. Z. Garaev, "On Distribution of
Elements of Subgroups in Arithmetic Progressions Modulo a Prime",
Proc. Steklov Inst. Math. 303 (2018), 50-57, DOI
10.1134/S0081543818080060 (Theorem 1)]]. For large prime p, a multiplicative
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

**Card reading (form and locator cautions).** The display above is the
abstract's form (|G ∩ I|, (1 + o(1)), |R| < (...) p^{o(1)}, an
arithmetic progression I ⊂ F_p -- the abstract's phrase in the card's
translation from the Russian); the printed Theorem 1 (Russian
original, p. 60) reads: for any x_0 in F_p^* and any fixed eps > 0,
|x_0 G ∩ I| = (1 + O(p^{-eps/2})) |G||I|/p + O(R) with
R = (|I|^{1/2} + |G|^{1/2} + |I|^{1/2} |G|^{3/8} p^{-1/8}) p^eps, I an
interval {L+1, ..., L+N} mod p of N < p elements and p a large prime --
the same content with a fixed eps in place of o(1), so the coset
reading derived above by multiplying g*G by g^{-1} is what the theorem
already states (coset x_0 G, interval I), and the caveats above (o(1),
p^{o(1)} and the large-p threshold not explicit; prime modulus only)
are correct. The "publisher source" of the transcription is the
English Springer version, which is not held: the transcription matches
the Russian abstract exactly, the page placement of Theorem 1 in the
translation is unknown, and in the Russian original it is p. 60.

**The reformulation (equivalent).** Given |C ∩ [1, y]| <= E, the
windowed statement becomes: the window violates the bound only if the
base-2 discrete log of one of at most E small elements lands in it --
**windowed repulsion = dlog avoidance of a short list**. The pinned
(19,12) picture is the worked case: one small element, dlog
period-deep, anchored window clean. The surviving pooled null is the
statistical version; the pointwise avoidance clause is the missing
object, relocated to where
[[research/g2_divergence/coset_minimum_reduction_l419/leads/window_zone_localization/_index|window_zone_localization]]
shows it lives.

**Escape statement (Fourier fence).** Stepanov and energy methods are
polynomial-method and divisor-counting arguments, not the
completion/moment detour the fence closes; equidistributing the dlogs
themselves by character sums IS fenced terrain and is not proposed --
the avoidance clause stays the honest residual.

**Bridge obligations (named, with what each requires).**

- **DL-DOMAIN (prime supply or composite transfer).** Either prove
  that an infinite wall-relevant subsequence has prime D_k with
  nontrivial, controlled index, or prove a residue-ring analog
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
  divisor (this lead's evidence claims no more; full factorizations
  through (84,53) are certified in the ladder_step_closure lead's
  `phase_orders.py`, and the factorization of D(149,94) is recorded
  on rho_coset_identification). So the prime-field theorem reaches
  no listed nontrivial L419 coset.
- **DL-POSITION (anchored avoidance).** Assuming DL-DOMAIN supplies
  |L(Y)| <= E_k small-element dlogs, prove they avoid every
  wall-relevant anchored window, separately per sign and per
  prime-side ledger, index retained. A cardinality bound permits all
  E_k exceptional dlogs to sit inside one prescribed window; no
  published count constrains their positions. This is a genuinely
  new zero-density statement for dlogs in short anchored windows --
  the honest residual, now lane-restricted by the (PRUNE) sieve
  below: repulsion is only needed in the surviving sign/beta lanes.
  Character-sum equidistribution of the dlogs would re-enter the
  Fourier fence and needs its own escape statement.
  The Riemann hypothesis for Dirichlet L-functions, a theorem
  ([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
  Lean proof of that hypothesis, the theorem this item weighs against
  DL-POSITION]]), does not
  supply DL-POSITION: no character expansion of a window of at most
  about `phi(D)^{1/2}` offsets, with one bound for all nonprincipal
  characters, controls its count or certifies it empty up to `D/2`, as
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|the
  L568 copy of this lead records, with the window lengths it covers]].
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

**(PRUNE) — the incidence sieve: any divisor confines the re-entry lanes,
at any depth (rung: candidate proof; census: proved finite checks).** The
concrete DL-POSITION-shaped object on the transport route is the re-entry
incidence for a consecutive spine pair with predecessor conductor
D_p = D_{k-1} and transported orientation/index/phase (sigma', beta',
delta_k) from the closed-form shift (the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index|ladder_step_closure]]
sharpening): a cell (tau, beta'', r, beta) with

    3^{beta-beta''} ≡ tau sigma' 2^{r-delta_k}  (mod D_{k-1}),
    3^{beta''} 2^{r+t_+} < D_{k-1}.

**Lemma (PRUNE).** For every divisor m | D_{k-1} with m > 1,
gcd(m,6) = 1, write H_m = <2> in (Z/m)^*, q_m = ord(3 H_m) in the
quotient, b = beta - beta'', s = tau sigma'. If the incidence holds then
(3 H_m)^b = s H_m in (Z/m)^*/H_m. Consequently: if s = +1 then q_m | b;
if s = -1 then either -H_m lies in <3 H_m> — equivalently
-1 in <2,3> (mod m) — and b ≡ b_0 (mod q_m) for the single class
b_0 in {0, q_m/2} (b_0 = 0 iff -1 in <2> (mod m)), or -1 is outside
<2,3> (mod m) and NO s = -1 cell exists at this pair at all — no beta, no
phase, no window. Intersecting over known divisors confines b to at most
one class mod lcm(q_m) per sign product, or empties the lane by
contradiction. No factorization of D_{k-1} is required — any known
divisor bites, at arbitrary depth. Proof: reduction Z/D_{k-1} -> Z/m is a
ring homomorphism keeping 2 and 3 units, so the congruence descends and
2^{r-delta_k} lands in H_m; for s = -1, -H in <3H> iff some -3^b in H iff
-1 in <2,3>; the solution class is unique mod q_m (the kernel of
b -> (3H)^b is q_m Z), and -H has order <= 2 in a cyclic group, so it is
(3H)^0 or (3H)^{q_m/2}. (The same projection move as the sibling lead's
(PROJ), aimed at the incidence instead of the closure criterion;
elementary, no novelty claimed for the group theory.)

**The census (exact at every listed pair).** Driver and data:
`wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/prune_census.py`
(JSON beside it; re-run command on that evidence page; spot checks
battery-run in that leg's `main.py`). Headlines: 38 pairs of the
continued spine (Stern-Brocot reconstruction — an inference past
(149,94); each pair's report unconditional at that pair) have an
admissible divisor below the stated bounds. The sign-swap lane (s = -1)
is certified EMPTY at 21 of 38, by two mechanisms, both realized: (A) one
divisor with -1 outside <2,3> (mod m) (e.g. (19,12)->(27,17) via m = 23:
q = 1, -1 outside <2>); (B) contradictory b_0 across divisors (e.g.
(149,94)->(233,147): 7, 49, 343 force b odd, 30809 forces b even).
Includes the failing turn's pair (317,200)->(401,253) and the 125,725-bit
(125743,79335)->(176251,111202). At those pairs no re-entry of any beta,
phase, or window can swap sides — unconditional. The s = +1 lane's
beta-mismatch is pinned wherever a q_m > 1 divisor exists (14 of 38
pairs): b ≡ 0 (mod 40) at (317,200)->(401,253); mod 6, mod 3, mod 2
elsewhere. Ground truth passes: both recorded re-entry events (both
sign-swap: (5,3)->(8,5) at b = 1; (84,53)->(149,94) at b = 53) sit at
pairs whose tested divisors all have q = 1 with -1 in <2,3> — permitted
lanes; the fences bite elsewhere, so this is consistency, not vacuity.

**Scope, stated plainly.** (PRUNE) is the first unconditional
arbitrary-depth sieve on the incidence: two of its four coordinates (the
sign product s, the beta-mismatch b) are confined by local data. It is
NOT a repulsion theorem: the phase coordinate r is invisible to
projection (2^{r-delta} lies in H_m), so DL-POSITION stands as the
load-bearing residual — needed only in the surviving lanes. The
congruence-invisibility is structural: at every modulus m | D_p both the
transported base and the entire low-window family lie in the same coset
set +/-D_pp^{-1}<2,3>_m (the base by the sibling lead's (BETA-CL), the
family by construction), so any congruence projection is always satisfied
and refutes nothing about the phase; what separates re-entry from
avoidance there is the size condition 3^{beta''} 2^{r+t_+} < D_p, and
reduction destroys size. The two cheap instruments are thus each fenced:
the modular one by this argument, the analytic one by the Fourier fence
above.

**Bridge data (per-rung).** Certified order/index data at the
computable rungs: ord ~ D^0.84 at (19,12) and D^0.89 at (27,17),
index 4 at both, by exact division of phi(D) from the certified
factorizations. Order lower bounds are free; index caps need
factoring -- data-starved past the factoring wall, stated honestly.
The sibling certificates move that wall: the <2>-index is 48, 112, 32 at
(46,29), (65,41), (84,53) and at least 1920 at (149,94) (the non-vacuity
table of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/_index|rho_coset_identification]]).
**Upgrade:** persistent index caps make E explicit. **Kill:** if
ord/D^theta degrades along rungs, the counts trivialize.

Check: `evidence/main.py` (deterministic, stdlib-only; parses the
rung list from the evidence retained under L419 rather than
hand-copying it -- L419 is refuted as written on its bookkeeping
predicate, and the nine-rung table it reads stays recorded data,
carried as such by the successor L568's FINITE DATA ONLY clause;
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
