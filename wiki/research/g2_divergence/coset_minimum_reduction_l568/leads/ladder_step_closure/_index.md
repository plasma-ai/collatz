---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure
desc: |
  Open lead: the exact conductor step identity explains the ladder's
  recurrences as step data. The fan closed form determines the
  transported twist from the determinant mode alone (no discrete
  log); signed closure fails at ten certified turns past (149,94) (six
  through a divisor with q > 2, four through the q = 2 branch), and
  (BETA-CL) shows <2,3>-level closure is automatic, so the beta index
  absorbs the failure. Closed-form sign/beta/phase transport at every
  rung. Tier-0 lead material.
tags: []
sources: []
research_state: ready
review_status: reviewed
last_reviewed: 2026-10-02
created: 2026-07-26T07:37:13Z
updated: 2026-10-07T20:32:41Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/_index|evidence/]]: Aggregate exact entry point for the ladder_step_closure sharpening: 19 core
checks plus the full PRUNE census, seven phase/order certificates, and the
702-cell transport-shift corroboration, with every evidence file run and
exit-gated by main.py.

***

**Conductor step identity.** Exact at all
eight consecutive certified rung pairs: with
(a, c) = (A_k - A_{k-1}, K_k - K_{k-1}) and e' := 2^a - 3^c, the
signed errors satisfy **e_k = 2^a e_{k-1} + 3^{K_{k-1}} e'**, with
gcd(D_k, D_{k-1}) = 1, gcd(D_k, 6) = 1, gcd(e', D_{k-1}) = 1
throughout. The e' sequence along the ladder is +1, -1, -139, +13,
-7153, -7153, -7153, e_6: the skip step uses the omitted
semiconvergent's error (-139 = e(11,7)); three consecutive steps share
e' = -7153 -- so any minima recurrence with those constants (the
observed 13-recurrence) is STEP DATA, not law -- and the step changes
to (a, c) = (65,41) exactly at rung (149,94), the first structural
break, precisely where the earlier record records the observed
recurrence and collapse lemma dying.

**Dependency fence.** L261 and L146 supply coordinate vocabulary only;
L337, L545, L568, L600, and L601 are theorem homes, target settings, or named
conditions only, never premises of this lead. The exact conductor, fan,
projection, beta, shift, and stride formulas are re-derived here, and no L580
statement is consumed. In particular, nothing here consumes L601's statement or
its upstream fidelity record.

**Package boundary.** The strengthened beta-general transport theorem belongs
to the sibling
[[research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/_index|transport_window_induction]]
route. That external tier-0 route is context for the finite transport-formula
cross-check in `main.py`: it informs, never supports, and its theorem is neither
a component nor a premise of the STEPCL package. This package consists only of
the conductor identity and gcd riders, fan/PROJ/C1/C2/C3 statements, BETA-CL,
the closed-form shift, PRUNE census, phase certificates, and premised stride
collapse stated on this page.

**In-tree law.** The identity is an instance of the word-general
bilinear concatenation law
[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337 (N1) proves for
all words -- D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v), which with u the
step word (E_u = a, |u| = c) and v the rung word reads
e_k = 2^a e_{k-1} + 3^{K_{k-1}} e' exactly]] -- quantified over all
words, so it covers every step change, the (149,94) structural break
included, at L337's recorded standing (proof in-tree, author's tier
0, adversarial pass owed). The gcd riders have their general law in
the same package: N5 opens with consecutive-determinant coprimality
on the convergent ladder, and N6 bounds cross-level prime sharing by
gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at the slope determinant d.

**Closure check (executed).** The earlier exact certificate is
preserved: at modulus 1738366812781, the transported twist lies in <2>.
The two remaining computable steps distinguish the strict and signed criteria.
For H = <2> in (Z/D)^* and x = e' e_(k-2)^(-1) mod D_(k-1), preserving each
sign coset requires x in H, whereas preserving the unordered two-sign family
requires x in H union (-H).

At the (84,53) step, D_(k-1) = 420491770248316829 =
19*29*17021*44835377399 and x = 374237426643346734.  Strict closure fails:
modulo P = 44835377399, ord_P(2) = 22417688699 and x^ord_P(2) = -1.  Signed
closure holds, with -x = 2^1926357457633994 mod D_(k-1).  Thus this failure is
a sign swap, not a new coset index.  At (149,94), x = 1, so strict closure
holds.  No computed step forces an e'-index beyond the two signs.

**The 3-index condition.** If I = phi(D)/ord_D(2) and q is the order of 3H in
(Z/D)^*/H, then q divides I and also q divides K because 2^A = 3^K mod D.
Hence q divides gcd(K,I), so gcd(K,I)=1 forces 3 in H.  The antecedent fires at
(84,53), where I=32.  It fails at (149,94), where I=1920 and gcd(94,I)=2;
there q=2 exactly.  Indeed 343 divides D, ord_343(2)=147, and
3^147=-1 mod 343, proving 3 not in H, while 9 is a checked power of 2 modulo
D.  The previous prose that every computed 3-index collapses to an anchor
translation is therefore false at (149,94) and is replaced by this
conductor-by-conductor statement.

**The fan closed form (rung: candidate proof).** The formerly open piece —
a general proof that the transported twist lies in +/-H at every deeper
step — is settled by determinant mode, with no discrete log, and the answer
is that signed closure is NOT general: it holds exactly when the
turn-quotient condition below does. For w = (a,c) write E(w) = 2^a - 3^c.
Let v = (A,K), r = (R,S), u = (a,c) have positive coordinates with
|det(v,r)| = |det(v,u)| = 1, D = |E(v)| > 1, gcd(E(r),D) = 1; put
x = E(u) E(r)^{-1} mod D and H = <2>. The gcd hypothesis is automatic, as
is gcd(E(u),D) = 1 below: an odd prime dividing both 2^A - 3^K and
2^R - 3^S divides 2^{AS - KR} - 1 = 2^{+/-1} - 1, which no odd prime does,
and D is odd and prime to 3; so the eligible steps are exactly the
unimodular ones with D > 1 (the transport shift below also asks
|E(r)| > 1).

- **Straight** (det(v,u) = det(v,r), so u = r + n v): x ≡ 2^{nA} (mod D).
  In particular x in H automatically.
- **Turn** (det(v,u) = -det(v,r), so u + r = n v): x ≡ -2^a 3^{-S} (mod D),
  hence x H = -3^{-S} H.
- **Criterion.** At a turn, x in H ∪ (-H) iff 3^S H in {H, -H}. With
  q = ord(3H) in (Z/D)^*/H: closure holds iff q = 1, or q = 2 and the
  nontrivial class 3H equals -H. q > 2 is an exact obstruction.

Proof: unimodularity makes v primitive, so a parallel integral vector is an
integer multiple of v; then 3^K ≡ 2^A (mod D) gives E(u) ≡ 2^{nA} E(r)
(straight) and 3^S E(u) ≡ -2^a E(r) (turn). For the case split:
|det(v,r)| = 1 gives gcd(S,K) = 1, and q | K (from 3^K in H) gives
gcd(q,S) = 1, so 3^S H has order q; when q = 2, K is even so S is odd and
3^S H = 3H. Every element of {H, -H} has order <= 2, so q > 2 fails.
The divisibility clause q | gcd(K,I) is exactly the 3-index condition
already recorded above, cited, not new; what is new is the determinant-mode
closed form, which replaces the earlier speculative target (quadratic
characters of the previous conductor's primes) with an explicit criterion.
In-corpus consequence: at the three turns of the recorded spine the index
arithmetic settles closure with no discrete log — (K,I) = (5,1), (29,48),
(41,112), each with gcd(K,I) = 1, so q = 1.

**The mode word is the continued fraction of `log_2 3` (rung: proved; the
run-length reading of a Stern-Brocot path is classical).** Run the
Stern-Brocot bracket for `log_2 3` in `(A,K)` coordinates: start `lo = (1,1)`,
`hi = (2,1)`; at each step form the mediant `r = lo + hi` and replace `lo` by
`r` when `2^{r_0} < 3^{r_1}` (direction `L`), else replace `hi` (direction
`R`). Write `d_i` for step `i`'s direction and `u_{i+1} = r_{i+1} - r_i`.
Then: **(i)** `det(lo,hi) = +/-1` is preserved by mediant replacement, and
both `r_{i-1}` and `u_{i+1}` are bracket endpoints at step `i` (by (ii)), so
`|det(r_i, r_{i-1})| = |det(r_i, u_{i+1})| = 1` automatically — the fan
step's unimodularity hypothesis never needs checking along the path;
**(ii)** the increment is the endpoint that survived: `u_{i+1} = hi_i` if
`d_i = L`, `u_{i+1} = lo_i` if `d_i = R`; **(iii)** the mode is the direction
comparison: TURN iff `d_{i-1} = d_i`, STRAIGHT iff `d_{i-1} != d_i`. *Proof
of (iii).* Exactly one bracket endpoint at step `i` is `r_{i-1}` (if
`d_{i-1} = L` then `lo_i = r_{i-1}` and `hi_i = hi_{i-1}`, so
`r_i = r_{i-1} + hi_{i-1}`; the `R` case is symmetric). Four cases via (ii):
at `d_{i-1} = L, d_i = L`, `u_{i+1} = hi_i = hi_{i-1}`, so
`det(r_i, r_{i-1}) = det(hi_{i-1}, r_{i-1})` while
`det(r_i, u_{i+1}) = det(r_{i-1}, hi_{i-1})` — opposite signs, a turn;
`d_{i-1} = R, d_i = R` is the mirror image, a turn; in the two mixed cases
`u_{i+1} = r_{i-1}`, so the two determinants are literally equal — a
straight. ∎ Hence the mode word is the adjacent-equality indicator of the
direction word, and the direction word of a Stern-Brocot path is the
continued fraction in unary (classical): a partial quotient `a` contributes
`a-1` turns closed by one straight. So the Stern-Brocot path's turn/straight
word is the continued fraction of `log_2 3` read as run lengths, and the mode
at any depth of that path is read off the partial quotients with no search
and no census; the recorded spine, which omits `(11,7)`, agrees with the path
from `(27,17)` on but differs at `(19,12)`, where the skip makes the step
`(19,12) -> (27,17)` a straight (`u = r = (8,5)`) while the path's mode there
is a turn. The recorded spine's eligible counts — 10 turns / 6 straights at
depth 19, 21 / 6 at depth 30 (both carried by the evidence legs below) —
follow from the large early partial quotients of `log_2 3` (its continued
fraction is classically tabulated; the early quotient 23 is why turns
dominate the deep ladder). This settles the mode half of the (C3)
reconstruction below: "the second turn past `(149,94)`" is canonically
defined. It settles nothing about which turns fail
signed closure — that depends on the divisor quotients `q_m`, not the mode
word.

**The projection lemma (PROJ) (rung: candidate proof; standard group
theory, no novelty claimed).** For gcd(D,6) = 1 and any divisor m | D with
m > 1, gcd(m,6) = 1: **q_m | q_D.** Proof: reduction gives a surjection
(Z/D)^* onto (Z/m)^* carrying H_D onto H_m, hence a surjection of quotients
sending 3H_D to 3H_m; order divides under a homomorphism. Hence a single
small divisor with q_m > 2 proves q_D > 2 — no factorization of D
required. This gets past the factoring wall this ladder's index
computations keep hitting, one-directionally: it refutes closure and cannot
certify it. (If the local orders ord_{p^a}(2) are pairwise coprime the
kernel is trivial and q_D = lcm_p q_{p^a} exactly.) Complement, once D is
factored: q_D | gcd(K, I) with I = phi(D)/ord_D(2), and for each prime l
dividing that gcd the l-torsion of 3H_D is detected by the characters of
(Z/D)^* of order l that are trivial at 2 — this certifies closure where
(PROJ) can only refute it, still with no discrete log, as at (233,147) (the
computation is in the re-review record `evidence/verify/rereview.md`). The
test certifies closure only when the l-Sylow subgroup of (Z/D)^*/H_D has
exponent l, so when v_l(I) = 1, as at (233,147); when that subgroup has a
larger exponent the characters of order l detect only that 3H_D is not an
l-th power, which is weaker. Naming fence: the label
(LOC) is already taken on
[[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/_index|dlog_avoidance_count]]
for the localization congruence; the two compose — (LOC) says which (A,K) a
fixed small prime divides, (PROJ) says what such a divisor then proves
about q_D.

**The turn-quotient condition is FALSE (proved, finite exact checks).**
(C1) q_D > 2 at these S-unit conductors D = |2^A - 3^K| on the Stern-Brocot
path to log_2 3, each certified by small divisors alone via (PROJ):
(317,200) (310 bits: 2593 gives q = 8, 6791 gives q = 5, so 40 | q_D);
(3647,2301) (601: q = 3); (6809,4296) (961: q = 6); (13133,8286)
(8719: q = 6); (22619,14271) (43 and 5953: q = 3); (25781,16266)
(5167: q = 6), a straight step of the spine, where q_D > 2 obstructs nothing
at that rung and bites only through (PRUNE); (125743,79335) (125,725 bits,
factorization out of the question: 42937 gives q = 3). (C2) At
r = (233,147), v = (317,200), u = (84,53) — a genuine unimodular fan turn
(|det| = 1 both, opposite signs, u + r = v, gcd(E(r),D) = 1) — the twist x
satisfies
x mod 2593 = 886, and neither 886 nor -886 lies in <2>_{2593} (a group of
order 81, enumerated exhaustively); since reduction maps <2>_D into
<2>_{2593}, x is outside +/-<2>_D. Signed-class closure fails at this turn;
independently confirmed at 6791, and consistent with the criterion via
q_{2593} = 8 > 2. (C3, weaker — computational evidence + inference:
reconstructing the spine as the Stern-Brocot path minus (11,7) reproduces
all 9 recorded rungs and all 7 recorded fan modes; under that
reconstruction the failing turn is the second turn past (149,94) and the
first that fails — the first turn, at (233,147), closes (q = 1, settled by a
cubic-character test on the factored conductor in the re-review record
`evidence/verify/rereview.md`) — and the census divisors certify nine
further failing spine turns to depth 46: (3647,2301), (6809,4296),
(13133,8286), (22619,14271), (125743,79335) by q_m > 2 and (485,306),
(2593,1636), (4701,2966), (21565,13606) by the q_m = 2 branch of the
criterion. The corpus records no continuation past (149,94); the
continuation's mode word, however, is canonical rather than fitted — the
continued fraction of log_2 3 read as run lengths, per the mode-word
paragraph above — so "the second turn past (149,94)" is well defined, while
which turns fail stays computational evidence from the divisor quotients
q_m; C1 and C2 do not depend on it.)

**(BETA-CL): beta-level closure is automatic (rung: candidate proof).**
Under the same hypotheses, x in +/-<2,3> at EVERY unimodular fan step:
straight gives x = 2^{nA}, a turn gives x = -2^a 3^{-S}, and both are +/- a
product of powers of 2 and 3. Since g D_pp = -sigma eps eta 3^{beta-K_p}
x^{-1}, membership of the transported base in +/-3^{beta'} D_pp^{-1} <2>
for some beta' is equivalent to x in +/-<2,3> — hence automatic.
Corroborated on the 1107 generic fan cells (691 straight, 416 turns) that
the bounded loop in `main.py` visits, and on the spine. So the q <= 2
condition was the <2>-level question, while the transport route's hover
family is <2,3>-level: the failure C1/C2 exhibit is absorbed by the beta
index the route already carries — do NOT read the refutation as "the route
must carry a new class index of order 40"; that reading is false: by the
closed form every transported base at the failing turn stays inside the
predecessor's signed <2,3>-family. The closure obligation dissolves: false
at the <2> level, unnecessary at the <2,3> level. The surviving obstruction
is the window restriction 3^{beta'} 2^{r+T} < D_p on the index —
DL-POSITION on
[[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/_index|dlog_avoidance_count]],
nothing else; its Fourier fence rides with it (L545(c) prices the Fourier,
moment and completion detours of the kernel aggregate as closed for
pointwise minima and names L568's coset-segment family as the residual; no
card records a result on character sums over the dlog positions
themselves).

**Closed-form transport shift (rung: proved; the finite runs corroborate).**
Keep the notation of the fan closed form above, with `v = (A,K)` the predecessor
rung, `r = (R,S)` its predecessor, `u = (a,c)` the increment, `D = |E(v)| > 1`,
`D_r = |E(r)| > 1`, `x = E(u) E(r)^{-1} mod D`, under
`|det(v,r)| = |det(v,u)| = 1`, `gcd(E(r),D) = 1` and `gcd(E(u),D) = 1`; write
`eps = sgn E(v+u)`, `eta = sgn E(r)`. For every `sigma in {-1,+1}` and every
`beta in Z` the transported base `g = -sigma*eps*3^{beta-K} E(u)^{-1} (mod D)`
satisfies

    TURN     : sigma' = +sigma*eps*eta,  beta' = beta + S,  phase = -(A_p + a)
    STRAIGHT : sigma' = -sigma*eps*eta,  beta' = beta,      phase = -(1+n)*A_p

(the leading minus in g = -sigma eps 3^{beta-K_p} (e')^{-1} cancels against
the minus in x^{-1} = -2^{-a} 3^S at a turn and survives on a straight
step — hence the opposite orientation signs). *Proof.* `|det(v,r)| = 1` forces
`gcd(A,K) = 1`, so the turn relation `A(S+c) = K(R+a)` gives `R+a = nA`,
`S+c = nK` and the straight relation gives `a-R = nA`, `c-S = nK` — one integer
multiplier, forced. `D | 2^A - 3^K` gives `2^{jA} = 3^{jK} (mod D)` for all
`j in Z` (2 and 3 are invertible: `D` is odd and prime to 3). Since
`E(r) = eta D_r`, the recorded relation
`g = -sigma eps eta 3^{beta-K} x^{-1} D_r^{-1}` holds by definition of `x`;
substituting the fan closed form (`x = 2^{nA}` straight, `x = -2^a 3^{-S}` turn)
and folding `3^{-K} = 2^{-A}` yields exactly the two displayed rows. (The two
closed-form congruences are themselves immediate from the same two steps: a
straight has `u = r + n v`, so `E(u) = 2^{R+nA} - 3^{S+nK} ≡ 2^{nA} E(r)
(mod D)`; a turn has `u = n v - r`, so `E(u) = 2^{nA-R} - 3^{nK-S} ≡
-2^{a} 3^{-S} E(r) (mod D)` — whence `x = 2^{nA}` and `x = -2^{a} 3^{-S}`,
with no input beyond unimodularity and the conductor congruence.) Both are
identities in `beta` and linear in `sigma`, so they hold at every eligible fan
step, at every depth, for every integer `beta`. ∎ Nothing here is finite, so no
carrier scope can under-cover it; the runnable legs corroborate.
Verified exactly on 10 turns and 6 straight steps of
the continued spine by the executable carrier at `sigma in {-1,+1}` and
`beta in {0,1,2}` (96 exact cells), deepest modulus 3637 bits;
`transport_shift.py` extends the corroboration to the generated spine at depth
30 (27 eligible steps, `beta in [-6,6]` — 702 exact cells, deepest predecessor
modulus 15230 bits) with three hypothesis controls that each turn the leg red.
This
removes the discrete logs from the transport machinery: the earlier
certificates (2^26849092839 mod 1738366812781; the recorded
2^1926357457633994 above) were needed because the 3-part was dissolved into
the phase; in closed form it rides beta instead, so sign/beta/phase
transport is available at every rung, arbitrarily deep, with no discrete
log and no factorization. Corollary: the orientation after a run of steps
is the recorded eps/eta product times the parity of the number of straight
steps — a parity count, the shape an attachment argument can consume.

**Route obligations after this pass** (for the transport route this lead
serves): (1) generic-offset phase repulsion — the whole remaining load,
= DL-POSITION, already filed and Fourier-fenced; (2) turn-quotient
q <= 2 — dissolved, false (C1/C2) and unnecessary (BETA-CL); (3)
beta-index transport — discharged in closed form above; (4) orientation
attachment — owed, reduced to a parity count plus one anchor-side bit
(L568's TWIN DICTIONARY clause (2), cited as its BOTH SIGNS clause in
earlier records); (5) consumer-window weld — untouched, same
species as DL-ANCHOR. Implication direction, stated per the reformulation
law: weaker-but-informative relative to L568's missing generic-offset
lower bound — exact transport, exact sieve, exact kills; no coset-minimum
lower bound is proved or implied.

Checks, with scopes separated:

- `evidence/main.py` is the deterministic, stdlib-only aggregate entry point:
  19 named core checks cover the fan closed form on the recorded spine, the
  bounded (PROJ) divisor sweep, the explicit C2 turn at 2593 and 6791, bounded
  BETA-CL corroboration, the 10-turn/6-straight closed-form shift at
  `sigma in {-1,+1}`, `beta in {0,1,2}` (96 exact cells), and the
  (PRUNE) incidence spot checks; it then runs and exit-gates
  `phase_orders.py`, `prune_census.py`, and `transport_shift.py` at the filed
  full bounds.
- `evidence/prune_census.py` with `evidence/prune_census.json` carries the full
  census, including the other six displayed C1 conductor/divisor quotient
  witnesses; its re-run command is on the evidence page.
- `evidence/transport_shift.py` corroborates the proved transport shift on the
  generated spine (27 eligible steps, 702 exact cells, deepest predecessor
  modulus 15230 bits) and fires three hypothesis controls; it is aggregated
  and exit-gated by `main.py`.
- `evidence/phase_orders.py` factors all seven predecessor conductors, proves
  every factor prime by complete trial division, derives and combines the
  local orders of 2, performs nontrivial prime-cofactor tests, and verifies
  every displayed phase lies in `[0,ord_D(2))` and realizes the transported
  base up to sign.

**Evidence scope.** These are finite tier-0 checks, not a proof at uncomputed
rungs. The BETA-CL loop is explicitly bounded by its printed ranges. The
aggregate entry point gates, but does not absorb into its own 19 core checks,
the census driver's six additional C1 witnesses and the phase-order leg's seven
factorization/minimality certificates.

**Stride-increment collapse (premise-scoped).** At
conductor D = |2^A - 3^K|, one has 2^A == 3^K (mod D); if additionally
3 == 2^s (mod D) for some s (i.e. 3 in <2>), then Ks == A modulo
ord_D(2). Under the premise **gcd(K, phi(D)) = 1** the K-power map is a
bijection of (Z/D)^* carrying <2> onto <2>, so from 3^K == 2^A in <2>
it follows that 3 itself lies in <2>, and the stride is FORCED:
s == A * K^{-1} (mod ord_D(2)) -- an effective index collapse (no
discrete-log search; the stride is determined by the exponent data).
The premise is load-bearing: the unpremised reading is FALSE at
(A, K, D) = (1, 2, 7), where gcd(2, phi(7)) = 2, <2> = {1, 2, 4}
excludes 3, yet 3^2 == 2 (mod 7) -- 3^K enters <2> without 3 doing so.
Both directions re-derived by hand (the bijection argument
and the (1,2,7) witness); origin: a proof draft offered to
this ladder, recorded here at tier 0 with the premise stated on the
entry. Consumers: this lead's transported-twist criteria and the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/stabilization_index_import/_index|stabilization_index_import]]
interface -- any rung where gcd(K, phi(D)) = 1 holds gets its
stabilization index by formula, not by search; rungs failing the
premise get nothing (the fence above).

**Sign-site.** The identity is conductor arithmetic among realizer
denominators |2^A - 3^K| -- the +1's shadow -- and is the algebraic
carrier of the transport law's recursion.

## Current review

Three earlier independent passes are on record. A fresh-context pass reported
on 2026-07-30 returned refuted-as-stated on the page as it then stood: the
step identity, the fan closed form, (PROJ), the seven deep quotient witnesses,
the explicit signed-closure failure, (BETA-CL), the transport laws, the exact
periods and the phase representatives survived attack, while the page's claims
that `main.py` covered all C1 witnesses and that either frozen script checked
phase-order minimality fell; the page was then repaired to assign each finite
statement to the script that checks it, with `phase_orders.py` supplying the
complete certificates. A postrepair pass, also reported on 2026-07-30,
returned refutation-failed for the whole filed package. A second cycle on the
page as it stood on 2026-07-31, recorded at
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/report|report]],
distinguished two surfaces: the all-parts package was refuted-as-stated (the
external transport theorem was counted as an internal component, the stated
10-turn/6-straight run had only a 3+3 carrier, and the PRUNE generator
accepted deletion of its deep rows), while the conductor, fan, (PROJ), C1, C2,
(BETA-CL), phase and stride mathematical core was refutation-failed under a
structurally disjoint cyclic-coordinate pass; the author repairs that followed
inherited neither verdict, and until the review below the page recorded itself
as author-recorded at tier 0.

A premise page the second-cycle report read changed after it: on 2026-09-07
the proof page of L101 changed its verdict table for the literal basin form
(finite K and K = infinity) from OPEN to WITNESS via the author-recorded L716
under its L715 premise, and reworded its Parts (a), (b) and 5 to cite L716;
that report read the earlier text.

The same report's Subject A page, the barrier_unification lead, changed on
2026-10-02: its evidence index now describes its live-row fidelity leg as
fifteen carrying and ten quoted rows asserted present and proved rather than
tier-pinned, and its kill test 7 no longer fails the evidence leg when a
carrying row's tier moves, only when a cited row is refuted or disappears;
that report read the earlier text, and this lead names that page only as an
outside path.

The page as it stood on 2026-10-02 was re-reviewed blind, from an extraction
of this page and its evidence index kept outside the repository, by an
independent reviewer charged with refutation and then by a distinct grader;
the records are
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/rereview|rereview]]
and
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/rereview_grade|rereview_grade]],
and the grade's outcome is review status reviewed and research state ready.
The mathematical core is refutation-failed throughout: the conductor step
identity with its gcd riders, the fan closed form and its criterion, (PROJ),
the C1 divisor quotients and the C2 turn, (BETA-CL), the closed-form transport
shift with its corroboration figures and parity corollary, the 3-index
condition, the premised stride collapse and the seven phase certificates; the
(PRUNE) spot checks and the census recount as filed, and every evidence
program reran green. Five sentences were refuted-as-stated and are corrected
above in the grade's exact text: the `desc` clause counting seven deep
conductors (signed closure fails at ten certified turns past (149,94), six
through a divisor with q > 2 and four through the q = 2 branch of the
criterion, which the C1 list had not applied to the census's q_m = 2 rows);
the mode-word sentence, true of the Stern-Brocot path but not of the recorded
spine at (19,12), where the skip of (11,7) makes the step a straight; the (C3)
count of five further failing turns (the census divisors certify nine to depth
46); the (BETA-CL) figure of 1998 generic fan cells (the bounded loop in
`main.py` visits 1107, 691 straight and 416 turns); and the L545(c)/L568
citation, which neither card carries as a statement about character sums over
dlog positions. The (BETA-CL) figure of 1296 transported bases had no carrier
in any evidence program and is replaced by the closed-form statement it
illustrated. The (233,147) turn, which the (C3) reconstruction left as the
first turn past (149,94) without settling it, closes: q = 1 by a
cubic-character test on the factored conductor, so (317,200) is the first
failing turn past (149,94). Three suggested page notes are landed as well:
the straight-step note at (25781,16266) in (C1), the note that both gcd
hypotheses follow from unimodularity, and the closure-certifying complement of
(PROJ) with the grader's qualification on the l-Sylow exponent. The remaining
suggestions are program maintenance owed, not done here: named checks in
place of the bare `assert` statements in `main.py` (the step identity, the gcd
riders and the `canon()` guard), the census ground-truth leg named as a
lane-nonemptiness check or dropped, a loud failure for control 2 of
`transport_shift.py` on an empty set of rung-skipping triples, the trailing
newline in the census writer, and a `main.py` docstring that names the lead.
No tier is assigned and no claim's status changes by this review; a lead
carries no tier, and no claim's statement or proof relies on a refuted
sentence.
