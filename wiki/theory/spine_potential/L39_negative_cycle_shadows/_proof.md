---
name: theory/spine_potential/L39_negative_cycle_shadows/_proof
desc: |
  Proof of L39 (negative-cycle shadows kill the give-back rule):
  exact cycle facts, the shadow-forcing theorem with its depth
  ledger (tight at max-t-closing phases), geometric growth of every
  gauged potential along non-firing prefixes, and the two-pronged
  kill of the give-back rule's firing obligation within the
  finite-residue fragment of the schema-v2 partition scope.
tags: []
sources: []
created: 2026-07-23T13:00:00Z
updated: 2026-10-07T22:42:32Z
---

# theory/spine_potential/L39_negative_cycle_shadows/_proof

***

**Conventions.** Syr acts on odd integers of both signs; symbols
(v, t) are as fixed on
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]], with
t(m) = v2(m + 1) reading trailing ones for positive and negative odd
m alike. The **give-back rule** S_gb -- the natural stopping rule
left alive by L28's excursion obstruction -- stops a window at the
first odd iterate having t = 1 that was reached by a block with
v >= 2: a recharge landing flat, the pattern in which an orbit repays
its excursion. It reads only the (v, t)-symbol prefix, so it is an
admissible rule (S) of
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38]].

**Cycle facts (exact, machine-verified).** Syr has exactly three
known negative cycles:

- the fixed point -1 (v = 1, t = infinity: the pure spine);
- (-5, -7): valuations (1, 2), t-profile (2, 1), period valuation
  sum sigma = 3, size ratio 3^2/2^3 = 9/8 per period;
- (-17, -25, -37, -55, -41, -61, -91): valuations
  (1, 1, 1, 2, 1, 1, 4), t-profile (4, 3, 2, 1, 3, 2, 1),
  sigma = 11, ratio 3^7/2^11 = 2187/2048 per period.

On both recharge cycles, every t = 1 element is reached by a v = 1
block (a spine end), and every recharge (v >= 2) lands on t' >= 2
((-5,-7): the v = 2 block lands t' = 2; the (-17)-cycle: the v = 2
block lands t' = 3, the v = 4 block lands t' = 4). Hence **S_gb never
fires on either cycle's symbol path**, at any phase.

**Theorem.** Let x be any odd element of either recharge cycle, with
period length p (blocks per period; p = 2 resp. 7), period valuation
sum sigma, and t-profile maximum t_max. For every L >= 1 put
d_L = sigma L + t_max + 1. Then every positive odd integer
n = x (mod 2^{d_L}) satisfies:

- (i) **(shadow forcing)** the first pL blocks of n carry exactly L
  periods of the cycle's (v, t)-itinerary -- all v's and all t's
  equal the cycle's, in order, including the closing
  t(Syr^{pL}(n)) = t(x);
- (ii) **(no firing)** S_gb does not fire within these pL blocks;
- (iii) **(uniform growth of every gauged potential)** since each Syr
  block is one odd step, p also counts the 3-multiplications per
  period: Syr^{pL}(n)/n > (3^p/2^sigma)^L exactly, and since
  t(Syr^{pL}(n)) = t(n), for EVERY alpha > 0 and every positive
  gauge g,
  Phi(Syr^{pL}(n))/Phi(n) = (Syr^{pL}(n)/n)^alpha
  > (9/8)^{alpha L} resp. (2187/2048)^{alpha L}.

**Proof.** (i) Block determination (the (B1) accounting of L26): all
n = x (mod 2^d) share x's block valuations while the consumed depth
stays strictly below d. After j blocks the consumed depth is
s_j <= sigma L, leaving r_j = d_L - s_j >= t_max + 1 bits at every
intermediate point, which by the symbol determinacy of
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]] (i)
suffices to read every t in the profile (each t_i <= t_max needs
t_i + 1 bits), including the closing t(Syr^{pL}(n)) = t(x). The
representative x mod 2^{d_L} is positive and odd once
d_L > log2 |x|, and d_L can be taken along any increasing sequence:
the shadow classes are nested with 2-adic limit x. The binding depth
is the per-phase ledger max_j (s_j + t_j + 1): d_L dominates it at
every phase, with equality exactly when the closing symbol satisfies
t(x) = t_max (since s_j = sigma L only at j = pL). At such phases the
ledger is tight -- at depth d_L - 1 the forcing breaks (evidence leg
5, seeded at max-t-closing phases) -- while phases closing at
t(x) < t_max carry slack below d_L.

(ii) By (i) the symbol path of the first pL blocks IS the cycle's
path repeated, on which no recharge lands t' = 1 (cycle facts); S_gb
reads symbols only ((S) of
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38]]), so it does
not fire.

(iii) The affine form (the (B2) accounting of L26) over the pL
blocks gives Syr^{pL}(n) = (3^{pL} n + rho)/2^{sigma L} with rho > 0
(every term of rho is positive for the (3, 1) map) and n > 0, so
Syr^{pL}(n)/n > 3^{pL}/2^{sigma L} = (3^p/2^sigma)^L, which exceeds 1
since 9 > 8 and 2187 > 2048. Equal endpoint t (part (i)) cancels the
gauge factors g(t(n)) = g(t(Syr^{pL}(n))) exactly, leaving the size
ratio to the alpha power. QED.

**Pigeonhole consequence (scope split by modulus type).** In any
finite partition of the odd integers into residue classes, ONE FIXED
class hosts depth-d_L shadow members for every L: for 2-power moduli
the partition refines to some finite depth D, and for d_L >= D the
whole shadow class lies inside the class of x mod 2^D; for odd or
mixed moduli the shadow class meets every residue class (CRT -- the
2-power modulus is invertible mod the odd part), so pick the members
inside x's own partition class. Either way one fixed class hosts deep
shadow members at every depth, and prong (a) below needs members
only.

**The two-pronged kill.** A schema-v2 certificate
([[theory/spine_potential/L38_schema_v2_reduction/_index|L38]]) assigning
the give-back rule to that class is dead in the following precise
sense:

- (a) **Bounded (O1) is FALSE at every bound.** For every B, the
  depth-d_L shadows with pL > B provide class members on which S_gb
  does not fire within B blocks -- so the finitely checkable form of
  the firing obligation (the only form a finite certificate can carry
  as data, and what the finite-instantiation checker checks) fails
  outright, while Phi grows geometrically along the non-fired prefix.
- (b) **Finite (O1) is undischargeable by the certificate's own data types.**
  Finite firing is not falsified by shadows -- in fact it FOLLOWS from the
  conjecture: every arrival at 1 fires S_gb, since Syr(m) = 1 forces
  3m + 1 = 2^v with v even, v >= 2, landing t(1) = 1 -- so a give-back
  certificate's (O1) is implied by what the certificate is trying to prove.
  Certifying it from congruence data is impossible (part (i): shadows are
  realized at EVERY depth, so no residue refinement excludes them -- odd-modulus
  refinements included, by the CRT half of the pigeonhole). Certifying it from
  prefix-density data fails CONDITIONALLY on L31 (see the note below): L31's
  envelope supplies no per-window density floor (its caveat (v)(a): it bounds
  prefix densities only), and both cycles' block densities -- 2/5 and
  7/18 -- lie inside the divergence-compatible window [log2/log6, 1/2], so
  shadow prefixes are density-legal at every length. An (O1) proof would need a
  NEW pointwise exit bound from the shadows -- exactly the open
  recharge/re-entry arithmetic of the
  [[research/spine_potential/negative_cycle_shadows_l39/doors/route2_new_arithmetic/_index|route-2
  door]] -- and any such proof must beat the geometric growth of (iii) along the
  non-fired prefix.

**Note (the density half is conditional).** The density sub-claim of
(b) rests entirely on the density-envelope claim L31; the 2/5 and
7/18 values are exact (density = p/(p + sigma) per cycle, from the
profiles that evidence leg 1 re-checks), and their window membership
is the exact comparison 6^2 = 36 > 32 = 2^5 resp.
6^7 = 279936 > 262144 = 2^18, but the envelope -- the window
[log2/log6, 1/2] on prefix densities, which by L31's caveat (v)(a)
supplies no per-window density floor -- is an import with L31's
standing, not this page's theorem. The claim of record carries the
congruence half unconditionally and the density half as
L31-conditional; every "or density input" phrasing on this page
carries this note.

**Remark 1 (quantifier discipline).** A finite shadow does NOT
falsify finite-time firing -- (O1) in its unbounded form actually
follows from the conjecture, as shown in (b) -- so the kill is stated
as (a) bounded form false at every bound plus (b) unbounded form
undischargeable from certificate data, never as "(O1) is false". This
is the sense in which a certificate schema dies while the obligation
it carries may well be true.

**Remark 2 (what is and is not killed).** Killed: schema-v2 certificates for the
family n^alpha g(t(n)) whose stopping rule is the give-back rule on any class of
a finite residue partition containing a recharge-cycle residue -- and every
finite partition has one. This closes the specific design left open by L28's
straddle caveat. Not killed: (1) class-adaptive stopping -- a certificate may
stop differently on the finitely many classes hosting deep shadows; the lemma
then binds the design: any viable rule must fire on the cycles' symbol paths
themselves, which are exactly periodic, so such a rule stops windows inside
ascending segments -- the tension is explicit and two-sided. (1') Parametric
class families -- the pigeonhole needs the partition FINITE, and L38's (K) also
admits families, where the kill fails member-wise (the
[[research/spine_potential/negative_cycle_shadows_l39/doors/parametric_family_escape/_index|family
escape door]]; resolution at the capstone L62). (2) New arithmetic -- a
pointwise exit theorem certifying that integer orbits leave every deep shadow
(the
[[research/spine_potential/negative_cycle_shadows_l39/doors/route2_new_arithmetic/_index|route-2
door]]).

**Remark 3 (the mechanism generalizes; the atlas is conjectural).**
The proof of the theorem uses only shadow forcing, ratio > 1, and
t-profile periodicity. These hold verbatim for every negative 2-adic
periodic point of Syr with expanding cycle word -- a family that is
infinite (one rational periodic point per expanding word, with shadow
classes inhabited at every depth since the denominator is invertible
mod 2^d), so the kill mechanism is not special to the three integer
cycles. The classification of these points and the two-stratum
obstruction-atlas framing (rational periodic points together with a
threshold-Sturmian layer of bounded-discrepancy words) are conjectural
context, stated here as such and load-bearing nowhere on this page.
The mechanism is (3, +1)-specific as it must be: it runs through the
actual negative cycles of the actual map.
