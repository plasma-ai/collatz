---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer
desc: |
  Lead: the band-to-digit transfer, the stabilization_bridge door's
  named missing object, at the exact layer: digit extraction, the
  zero-run/coset weld, the lift dichotomy, the interface identity
  (anchored-floor EQUIVALENT to the kill — no importable engine),
  the branch and parity criteria (moduli at most 16 and 2), and the
  diagonal subclass, first theorem on the datum. Carries the
  demand-law flank (firing/exclusion law, greedy-witness kill,
  O(q^4) bound, theta-bracket kill, cap law). Tier 0.
tags: []
sources: []
research_state: ready
review_status: reviewed
last_reviewed: 2026-10-02
created: 2026-07-30T18:52:00Z
updated: 2026-10-19T01:04:30Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/_index|evidence/]]: Four independent implementations of the band-to-digit transfer's
exact layer (attack primary, two verification rebuilds, one audit
rebuild), stdlib exact int/Fraction, every load-bearing leg with a
firing mutation: digit extraction, the zero-run/coset weld, the
transfer identity with lift dichotomy, the CV1 interface, CV2
branch and CV4 parity criteria, the diagonal escape class,
failed-approach witnesses and adaptive stress. Demand-law flank
drivers live under demand_law_flank/ (own card).

***

**Lead, tier 0 (author-recorded).** Every result below is at the
mathematical rung stated in place — candidate proof unless marked
otherwise — checked by two independent fresh-context
re-implementations and an audit re-derivation (four implementations
total), working hygiene rather than a tier. The cited rows are
consumed at their live `wiki/lemmas.md` standing. The demand-law
flank's attribution of the `1.7095` complexity slope to
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas (2009)]],
Theorem 5 (page 246), is checked against the print on that card; L544(c)
records the slope from quoted pages and names no author. The attribution
touches no examined statement, proof, code or input.

**Reconciliation note (discharged by the fold).** The independent
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/height_complexity_collision/_index|height_complexity_collision]]
filing lives whole in the demand-law flank section below, at its
stated rungs, its evidence at
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/demand_law_flank/_index|evidence/demand_law_flank/]];
that entry is a link-target stub. The flank's CAP comparison is
the corrected cap law: under memberwise exponential complexity and
exponential height it excludes a collision only for all sufficiently
large `K` — eventual finite localization, **not** a categorical
positive-entropy residual fence; family cardinality supplies no
memberwise complexity bound. Neither page may infer from CAP that
every refinement misses the residual; the adaptive pointwise
nonavoidance obligation below remains open.

## Conventions

Anchors as on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]:
`x = 2^d m − 1` with `m` odd at each odd anchor; `d` shortcut-odd
steps then `g = v_2(3^d m − 1)` halvings give the hop law

```
2^{g + d'} m' = 3^d m + (2^g − 1),
```

the `+1` entering at the positive Mersenne carry. For a word
`(d_j, g_j)_{j >= 0}` (all `>= 1`) put

```
D_{N+1} = D_N + d_N,     H_{N+1} = H_N + g_N + d_{N+1},
C_{N+1} = 3^{d_N} C_N + 2^{H_N}(2^{g_N} − 1),
P_N = 3^{D_N},  Q_N = 2^{H_N},  S_N = C_N / P_N,
```

with `D_0 = H_0 = C_0 = 0`, so `2^{H_N} m_N = 3^{D_N} m_0 + C_N`
exactly on every realization (the anchor-layer lifting fence of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]).
The corner grammar is the gap-one depth-`{1,2}` NT∧H2 class of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/_index|post_floor_counting_fence]].

## (A) Digit extraction — candidate proof

The carry rational telescopes and converges 2-adically with exact
tail valuation:

```
S_N = Σ_{k<N} 2^{H_k}(2^{g_k} − 1)/3^{D_{k+1}},
v_2(S_2 − S_N) = H_N   exactly,
m_* := −S_2 ≡ −C_N 3^{−D_N}          (mod 2^{H_N}),
m_*        ≡ (2^{H_N} − C_N) 3^{−D_N} (mod 2^{H_N+1}).
```

The valuation is exact because `H_{k+1} − H_k >= 1` already makes the
normalized tail odd (here it is `>= 2`); the cutoff is sharp (the
finite rational and the seed differ exactly at bit `H_N`). General in
`(d, g)`; gap one is a corollary, not a restriction. The real limit
and the 2-adic limit are never identified.

## (B) The lift-correct zero-run/coset weld — candidate proof

For odd `P >= 3` and `C > 0` with `gcd(C, P) = 1` — the corner
specialization `C = C_N > 0` satisfies both — the lifted long-division
state `s_0 = C`, `ε_i = s_i mod 2`, `s_{i+1} = (s_i + ε_i P)/2`
produces the LSB-first binary digits of `−C/P`, with

```
s_i ≡ +C 2^{−i} (mod P);
ε_i = … = ε_{i+ℓ−1} = 0  ⟺  s_i = 2^ℓ s_{i+ℓ}
```

(the forward direction is the literal halving; the converse is
`s_{i+1} >= s_i/2` with equality iff `ε_i = 0`; the digit identity
and the zero-run biconditional hold even for signed `C` — only the
strip clause below consumes the sign). With `C > 0` every state is
positive, and inside the canonical strip (`0 < s_i < P`) the run-end
point is `[C 2^{−(i+ℓ)}]_P` with `s_{i+ℓ}/P < 2^{−ℓ}` — zero runs are
exactly coset-hugging events, the zero-run dictionary of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] with
the state on the `+b` coset, as that row already has it. (Re-scoped
at adjudication: the generic form — `gcd(C, P) = 1` alone, strip
written `s_i < P` with no lower fence — is refuted; brick 6 below
holds the signed counterexample. The corner object was never outside
the surviving scope.)

Two fences are load-bearing, each with a firing counterexample in
evidence: **the state runs on `+C`, not `−C`** (the `−C` state
computes the twin orientation), and **the integer lift must be
carried** (reducing a noncanonical state mod `P` can change the
digit: an odd-modulus reduction does not preserve parity).

*Scope.* The corner coset object needs `3 ∤ C_N`, and
`C_N ≡ 2^{H_{N−1}}(2^{g_{N−1}} − 1) (mod 3)`, so the exact condition
is **`g_{N−1}` odd** — gap one is sufficient, not necessary; at a
position with an even last gap the object is undefined (1,024 explicit
witnesses in evidence; smallest `d = [1,1,1,1,1]`, `g = [1,1,1,2]`,
`C_4 = 303 = 3·101`).

## (C) The transfer identity and its lift dichotomy — candidate proof

With `r̄_N = [−C_N P_N^{−1}]_{Q_N}` (the least cylinder
representative in mantissa coordinates) and
`a_N = (P_N r̄_N + C_N)/Q_N ∈ Z_{>0}` (the lifted division state after
`H_N` digits):

```
r̄_N = Q_N a_N / P_N − S_N                      (exact);
a_N >= P_N (high lift)  ⟹  r̄_N >= Q_N − B;
a_N <  P_N (low lift)   ⟹  a_N = [C_N Q_N^{−1}]_{P_N} = b_N,
   and  a_N >= P_N 2^{−L_N}  ⟹  r̄_N >= 2^{H_N − L_N} − B,
```

with `B = sup_N S_N` finite (real convergence of the positive carry
series; on the corner class this is the post-FLOOR package of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]],
cited — on the fixed-length `{P,Q}` family it is certificate-backed
per macroletter). The displayed lower bound holds for *every*
exponent `L_N` satisfying its hypothesis `2^{L_N} a_N >= P_N`; the
exponent of record is the **best** one,

```
L_N := min{L ∈ Z_{>=0} : 2^L a_N >= P_N},     F_N := H_N − L_N
```

(so `L_N = 0` on the high-lift branch, and on the low-lift branch
minimality reads `2^{L_N − 1} a_N < P_N <= 2^{L_N} a_N`). Once
`F_N >= 1` and `2^{F_N} >= 2B`, `bitlength(r̄_N) >= F_N`.

*Overlap, stated as required:* `b_N` is the **filed** endpoint coset
point of `floor_forced_word_law` (`m_N = b_N` once `m_N < 3^{D_N}`;
"the coset route's entire refutable content is the boundedness of
`(r_N)`"). The marginal content here is the high-lift branch as an
outright kill (vacuous past `Q_N > B`: no word with bounded carry is
eventually high lift, see (E5)), the hypotheses weakened to `B` alone
(no growth band needed), and the frontier rate.

*Live-branch scope (three independent implementations, 3,000+ hops):*
on the live corner words — named and adversarially chosen — every
observed hop is LOW lift; the high-lift branch is the dichotomy's
exhaustiveness leg, exercised only on synthetic affine cases, and is
not an operative kill mechanism on the corner.

*Cross-cite (from the L529 research collection):*
[[research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/_index|all_low_endpoint_transport]]
carries an exact anchor↔tape dictionary confining this page's
high-lift branch to the boundary `a_N = P_N`, and
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]](ii)
(tier 0) empties that boundary inside that lead's own scope fence —
**necessary, never sufficient**, and the scope fence rides the
cross-cite: the confinement is a structural increment on the (C)
dichotomy's exhaustiveness leg, not an operative kill on the corner.

## (D) The interface identity — proved statement

With `L_N` the best exponent of (C), multiplying its minimality
bracket by `Q_N / P_N` and applying the exact identity
`Q_N a_N / P_N = r̄_N + S_N` gives, on the low-lift branch,

```
2^{F_N} <= r̄_N + S_N < 2^{F_N + 1},   i.e.   F_N = ⌊log_2(r̄_N + S_N)⌋
```

exactly (on the high-lift branch `L_N = 0`, and `0 <= r̄_N < Q_N` with
bounded `S_N` gives the same one-bit localization eventually); hence
on the hypothesis class

```
F_N → ∞   ⟺   r̄_N → ∞   ⟺   no positive-integer realization,
```

and on a word realized by `m_0` the quantity is `log_2(m_0 + S_N)`,
bounded. Minimality is load-bearing (re-anchored at adjudication):
the anchored lower bound of (C) alone does not define `F_N` — every
`L >= L_N` satisfies it, and at the word `(d_0, g_0, d_1) = (1, 1, 2)`
(`r̄_1 + S_1 = 5 + 1/3 = 16/3`) the admissible choices `L_1 = 1` and
`L_1 = 4` give `F_1 = 2` (the floor) and `F_1 = −1`; at sequence
level `L'_N = L_N + H_N` is admissible at every index with
`H_N − L'_N <= 0`, so the displayed equivalence fails for non-minimal
choices. **Proving the anchored floor on a class IS proving the kill
on that class**: no arithmetic engine blind to realizability can
supply it, and the transfer is an equivalent formulation of the kill
on the corner class, never a reduction to an importable lemma. This
is the anchored-form sharpening of the filed
`floor_forced_word_law` sentence, and it retires the
"import a Stewart/Yu/Bugeaud engine" leg by theorem. The unanchored
full-coset variant is separately dead:
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]](ii)
(tier 0) makes `2` primitive modulo every `3^{D_N}`, so the full-coset
minimum is identically `1`.

*Adaptive rider (computational evidence):* an adaptive
least-representative minimizer inside the filed `{P,Q}` family ends at
a 1,123-bit representative at `H = 1123` (holding the floor flat at
only 75/403 hops); the unguarded greedy minimizer in the wider grammar
collapses onto the trivial cycle's word — the only bounded track a
minimizer can find is an actual realization.

## (E) The branch criterion — proved statement (the datum at modulus <= 16)

With `b_N = [C_N 2^{−H_N}]_{3^{D_N}}` (defined iff `g_{N−1}` odd;
automatic at gap one):

```
2^{g_N + d_{N+1}} b_{N+1} = 3^{d_N} b_N + (2^{g_N} − 1) + j_N 3^{D_{N+1}},
   j_N ∈ Z_{>=0} unique;
EXACT_N ⟺ v_2(3^{d_N} b_N + 2^{g_N} − 1) = g_N + d_{N+1}
        ⟺ (j_N = 0 and b_{N+1} odd).
```

1. Realization by `m_0 ∈ Z_{>0}` forces `EXACT_N` at every `N` with
   `2^{H_N} > m_0 + S_N`.
2. `EXACT_N` failing infinitely often ⟹ no positive-integer
   realization; each single failure certifies `m_0 + S_N >= 2^{H_N}`.
3. Eventual `EXACT_N` makes `(b_N)` the mantissas of the positive
   integer `2^{d_{N_0}} b_{N_0} − 1`, realizing the word's *tail*; the
   full word is realized iff additionally the pullback
   `(2^{H_{N_0}} b_{N_0} − C_{N_0})/3^{D_{N_0}}` is positive.
4. On the gap-one depth-`{1,2}` corner `EXACT_N` is the congruence
   `3^{d_N} b_N + 1 ≡ 2^{1+d_{N+1}} (mod 2^{2+d_{N+1}})` on `b_N`, of
   modulus 8 at a depth-one target and 16 at a depth-two target; its
   divisibility half `j_N = 0` alone has modulus `2^{1+d_{N+1}} <= 8`,
   and the remaining bit is the oddness of `b_{N+1}`. The door's datum
   is thus a bounded-modulus (at most 16) congruence demand on the
   conductor-canonical representatives at every large `N`, replacing
   the exponential-scale anchored floor. Measured firing density on
   live corner words: 0.912 (member c), 0.925 (`P^∞`), 0.940
   (`(PQ)^∞`), 0.922 (`(QP)^∞`), with `b_N mod 8` empirically flat.
5. Sign: the test fires at every tested index on twin-realized words
   (negative-integer seeds inside the two nontrivial `3x−1` cycles) —
   correctly, since those have no positive realization. The plus/twin
   split is carried by `j_N`, not by the lift branch: once
   `2^{H_N} > |m_*| + S_N`, an integer seed `m_*` is low lift, with
   `a_N = m_N` for `m_* > 0` and `a_N = P_N + m_N` for `m_* < 0` (`m_N`
   the mantissa of the realizing orbit, negative in the second case);
   `m_* ∈ Z_{>0}` gives `j_N = 0` with `EXACT_N` at every such `N`,
   while `m_* ∈ Z_{<0}` gives `b_N = P_N + m_N`,
   `j_N = 2^{g_N + d_{N+1}} − 1` and `EXACT_N` failing at every such
   `N` (the constant control: `a_N = b_N = 3^{D_N} − 1`); the twin form
   reads the negated coset. Eventual high lift occurs on no word with
   bounded carry.
6. Cross-validation: on the corner words the last firing index
   certifies `m_0 >= 2^{1109} − S_N`, i.e. `m_0 >= 2^{1109} − 1` for an
   integer seed, against a directly computed least representative of
   1,103–1,109 bits at the same index — the one-hop certificate
   recovers the filed seed floor; its advantage is locality (modulus
   `<= 16` at a single hop), not strength.

Filed relation:
[[theory/g1_tower/L596_coset_minimum_duality_lemma/_index|L596]] (tier 0 —
live ledger tier; an outside tier-0 row informs, never supports)
carries THEOREM U at gap one and the exact floor form `m' = r + q·3^d`
(`r` the least positive representative of `2^{−(d'+1)}` mod `3^d`,
`q >= 0`) with its iff `m' = r ⟺ m' < 3^d` — only the direction
`m' < 3^d ⟹ m' = r` is used here, and it is elementary:
`m' ≡ r (mod 3^d)` with `0 < m' < 3^d` forces `m'` to be the least
positive residue of its class, proved in place by the division algorithm;
[[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557]]'s proof
carries representative wrap exclusion in a different conductor
setting.

## (E′) The parity criterion — proved statement (the datum at modulus 2)

If `b_N` is **even** for infinitely many `N`, the word has no
positive-integer realization; each even index certifies
`m_0 + S_N >= 2^{H_N}`. (A positive realization has `b_N = m_N` past
the onset, and mantissas are odd.) Sufficient, not claimed necessary:
145 indices of member c have `b_N` odd with the least representative
already astronomical — finite evidence against the pointwise converse
only; no infinite word that is non-realizable with only finitely many
even `b_N` is exhibited, so necessity is neither asserted nor
refuted. Measured densities on live corner words:
0.48–0.52 even; on the constant depth-two control
`b_N = 3^{D_N} − 1` in closed form — it fires everywhere there,
correctly (that word's seed is the integer `−1`).

*Adaptive stress (search data; no floor is certified):* the adaptive
block-level dodger (choosing each `{P,Q}` macroblock to minimize
even-`b_N` hops, inside the filed family) reaches even-density 0.052
once the harness's choice budget is freed — its 0.3886 plateau over
404 hops is a choice-budget artifact of the search harness, so the
hunt is withdrawn as no-cheap-counterexample evidence at modulus 2.
What the runs do show: the parity event fires infinitely often in
every measured run (no all-odd tail is produced); the forcing
adversary reached 0.5891; the NT-guarded letter-level dodger managed
only 0.4333, with the NT guard consuming 215/300 of its choices.

(Correction note, exact: the 0.3886 plateau is NOT a resistance floor
— it is choice-budget arithmetic: a coin model with the dodger's
choice budget gives even-densities of the same order (best of two
nine-hop fair-coin blocks: 0.41 and 0.59 against the measured 0.3886
and 0.5891), and a lookahead-20 dodger under true NT credit is
recorded as reaching even-density 0.052 (≈ 1/horizon, no floor
resolved) while still admitting no all-odd tail — a search figure with
no retained program under this lead's evidence; the adaptive-stress
"resistant" reading downgrades to
budget-limited-search; the extinction record is on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/parity_quota_extinction/_index|parity_quota_extinction]].)

The restatement chain, with standings:

| form | modulus | standing |
|---|---|---|
| anchored floor with `f(N) → ∞` | `2^{H_N}` | equivalent to the kill on the class (D) |
| branch exactness fails i.o. | `<= 16` on the corner (`<= 8` for the divisibility half `j_N = 0`) | equivalent up to the pullback-sign clause (E) |
| `b_N` even i.o. | `2` | sufficient, not claimed necessary (E′) |

## (E″) Failed: the greedy branch-violating construction

Choosing `d_{N+1}` at each hop to violate exactness degenerates when
a free hop (both choices violating) defaults to depth two: `b_N` is
then even at every hop, the rule never binds, and the word is the
constant depth-two word already closed by the periodic dichotomy
([[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]](a),
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]](c));
with control bits on the free hops the rule binds at a positive
fraction of hops (75 and 70 of 400 in the recorded controls) and the
output is an escaping word on which exactness fails at every hop by
construction.
Obstruction: steering to indices where the branch choice is
informative requires controlling the parity of `b_N`, which the
greedy rule does not have. Never re-walk without a parity-control
mechanism.

## (F) The diagonal escape subclass — candidate proof, with caveats

`B_m = 10(110)^m`, `P = B_3 B_4`, `Q = B_4 B_3` (the `{P,Q}` code of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]).
Greedily appending an exclusion macroblock differing from the current
least shortcut-cylinder seed's next 25 parity digits, then a free
block encoding a control bit, gives strict cylinder escape
`R_x(W_{n+1}) >= R_x(W_n) + 2^{|W_n|}`, aperiodic output for aperiodic
control, injectivity in the control, and — through the exact
coordinate weld `r_N = (R_x(W) + 1)/2` at `1 + H_N = L − 1` — mantissa
representatives escaping at `ρ_{n+1} − ρ_n >= 2^{50n−1}`: the seed
digits of every output word are not eventually zero.

Caveats that travel with it:

- **the existence half is classical**: realizable parity words are
  countable (a word pins `x mod 2^n` for every `n`), the `{P,Q}` class
  is continuum, so continuum-many aperiodic non-realizable members
  exist by cardinality alone (the Bernstein–Lagarias parity-vector
  reference class). The marginal content is effectivity, the explicit
  rate, and the coordinate weld;
- family-wide corner membership is inherited: NT is
  certificate-proved (`2^84 < 3^53` per macroletter); the
  occupancy leg is not closed family-wide — the measured cap
  `V_j <= 47` at `N = 600` on
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]
  is refuted (the exact maximum over all 24-macroletter codes at that
  horizon is 48, attained by `P^5Q^3P^16`; see that page's
  verification record), so it stands as an exact bounded-horizon
  computation, not a uniform law;
- it does **not** pass the
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/stabilization_bridge/_index|stabilization_bridge]]
  bar: the datum is consumed but not through an orbit-level law, and
  the class is self-selected rather than an adaptively chosen enemy.
  It is a first theorem *on* the datum, not the door's first
  instrument.

## Ghost, twin, divergence

- **Ghost.** The L34 ghost has no exact carry: its first marked odd
  transition gives `2·6 ≠ 3·4 + 1`, so it has no `C_N`, no lifted
  endpoint, and no fixed-integer cylinder — the instrument dies on it
  at a named exact step (upstream of the transfer, at the hop law).
- **Twin.** The `+1` enters at the positive Mersenne carry
  `2^{g_j} − 1`, making the plus seed `−S_2`; on `3x − 1` the carry
  reverses and the seed is `+S_2`. The constant `d = 2, g = 1` control
  has plus seed `−1` and twin seed `+1`, the latter realized by
  `5 → 7 → 10 → 5`. Sharper: on the twin lane
  `j_N = 2^{g_N + d_{N+1}} − 1` and `EXACT_N` fails at every large `N`,
  while a positive seed has `j_N = 0`, so the branch identity carries
  the sign; no law on this page is sign-blind.
- **Divergence** is consumed exactly once, upstream (the corner class
  encodes NT through
  [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0) +
  [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e)
  (tier 1)), and never invoked again here.

## Failed approaches (bricks; never re-walk)

1. **The naive signed weld** — the digit state for `−C/P` is
   `+C 2^{−i}`, never `−C 2^{−i}` (the `−C` state computes the twin).
   Brick: the long-division identity (B); mutation fires on all
   909,774 canonical positions.
2. **Early modular reduction** — an odd-modulus reduction of a
   noncanonical lifted state can change the digit; the integer lift is
   load-bearing. Brick: a theorem, 3,700/5,550 explicit witnesses.
3. **The full-coset floor at these conductors** — dead:
   L582(ii) (tier 0) makes the minimum identically 1.
4. **Fixed pure-power perturbation** (`C_N = P_N − k Q_N`, fixed `k`)
   — collapses: the carry law forces `k(3^{d_N} − 2^{1+d_{N+1}}) = 1`,
   whose only positive solution is `k = 1, d ≡ 2` — the constant word,
   closed by the periodic dichotomy. Brick: a theorem.
5. **Bounded varying perturbation** (`2^{1+d_{N+1}} k_{N+1} =
   3^{d_N} k_N − 1`) — an obstruction, not a theorem: classifying it
   globally would contain twin arithmetic (odd exact-depth paths are
   literal twin mantissas); the bounded graph to `k = 10,000` and the
   depth-word census to length 22 find only the constant control
   (finite evidence only).
6. **The unsigned canonical strip** — stating (B)'s strip clause with
   `gcd(C, P) = 1` alone and the strip written `s_i < P` admits
   `P = 3, C = −2, i = 0, ℓ = 1`: the hypotheses hold, `ε_0 = 0` and
   `s_1 = −1` give the zero-run equality `s_0 = 2 s_1`, and
   `s_0 = −2 < 3` satisfies the written strip, yet
   `[C 2^{−1}]_3 = 2 ≠ −1 = s_1` — the run-end point is not the least
   residue. The surviving scope is `C > 0` (equivalently the strip
   `0 < s_i < P`), which the corner object `C = C_N > 0` already
   satisfies; the digit identity and zero-run biconditional need no
   sign. Brick: an exact counterexample; the sign hypothesis or the
   strip's lower fence is load-bearing.

## The demand-law flank (folded from an independent construction)

This construction was filed on this ladder independently, from the
demand-law side; it is folded here whole, at its stated rungs. Evidence:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/demand_law_flank/_index|evidence/demand_law_flank/]]
— three exact-integer drivers (`main.py`, `middle_row_checks.py`,
`mutation_controls.py`), stdlib only, every verdict an integer or
Fraction comparison; run commands and green lines on its card.

**Rungs, per clause (tier 0, author-recorded).** The firing condition,
the exclusion law, the cap law, the `O(q^4)` factor bound and the
greedy kill are **candidate proofs**; every certificate table is
**computational evidence** at exactly its stated range; the trichotomy
reading is **prose judgment**, labeled where it appears.

**Reconciliation with (D): agreement in aim, not equivalence as
stated — open reconciliation item.** The cap law below and the
interface identity (D) above aim at the same post-FLOOR residual, but
they do not meet at the once-claimed corollary: the corrected cap law
yields only eventual finite localization (`K ≥ K_0`), so "no
refinement of this mechanism reaches the post-FLOOR positive-entropy
residual" is withdrawn. They are not equivalent as stated, and
neither implies the other. (D) is a
two-way statement on the corner hypothesis class: the transfer's
hypothesis, the anchored floor `F_N → ∞`, is *equivalent* to the kill,
consuming the transfer identity and carry convergence and mentioning
no complexity. The cap law is a one-way voiding on a growth-defined
class: memberwise exponential envelope plus memberwise exponential
complexity make the firing condition fail for all `K ≥ K_0`, consuming
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]'s
entropy count and the residual's linear `ρ`-drift, and mentioning no
cylinder representative. The collision's own hypothesis is not its
conclusion: firing implies seed escape (the exclusion law, one-way),
never conversely — so "this mechanism's hypothesis is its conclusion"
describes (D) alone, while the cap law's side is hypothesis-voiding,
not a hypothesis-equivalence. Where they compose: a corner word on which the
collision fires has `r̄_N → ∞`, so the collision is one engine
supplying (D)'s floor; the cap law localizes where that engine runs
(to `K < K_0` under memberwise hypotheses); (D)
shows every such engine is as strong as the kill. Open item: an older standing
note read the two as one statement seen from two sides; as stated
they are two statements aimed at the same residual, and no bridge
deriving either from the other is filed on either side.

Flank conventions: `T(x) = (3x+1)/2` at odd `x`, `x/2` at even. `w` is
the shortcut parity word read before each step, `p_w(K)` its subword
complexity. For a gap-one anchor schedule, `d_j ∈ {1,2}`, `g_j = 1`,
`D_j = Σ_{i<j}d_i`, `H_j = Σ_{i<j}(1+d_{i+1})`, `P_j = 3^{D_j}`,
`Q_j = 2^{H_j}`, anchor values `x_{r_j} + 1 = 2^{d_j}m_j`, and
`α = log₂3 − 1`, `κ = 1/α`, `λ = log₂(3/2)`.

### The firing condition

> **Firing condition.** Let `x_0` be a positive integer whose `T`-orbit
> `(x_n)` has pairwise distinct values and parity word `w`, and let `Φ` be
> nondecreasing with `x_n + 1 ≤ Φ(n)` for every `n`. Then
> ```
> 2^K + 2 <= Phi(p_w(K))        for every K >= 1.
> ```

**Proof.** Fix `K` and put `P = p_w(K) ≤ 2^K`. Among the `P+1` positions
`0,…,P` two, `i < j`, carry the same length-`K` factor of `w`. Parity
words of length `K` correspond bijectively to residues mod `2^K`
([[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 0), so
`2^K | x_j − x_i`. Distinctness gives `x_j ≠ x_i`, hence
`2^K ≤ |x_j − x_i| ≤ max(x_i,x_j) − 1 = max(x_i+1, x_j+1) − 2 ≤ Φ(j) − 2
≤ Φ(P) − 2`. ∎

> **Exclusion law.** If for *some* `K` a word `w` and a nondecreasing envelope
> `Φ` satisfy `2^K + 2 > Φ(p_w(K))`, then no positive integer with pairwise
> distinct `T`-orbit obeying `Φ` realizes `w`.

**What this is, and what it is not (cite, do not re-mint).** The mechanism is
already filed and is not new here. Setting `Φ(n) = 2^K` for `n < τ(K)`
recovers
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]'s
**Theorem A** (`p_w(K) ≥ τ(K)`); setting `Φ(n) = (x_0+1)2^{αn}` recovers its
**Corollary A1**, `p_w(K) > κ(K − log₂(x_0+1))`, the `1.7095` slope that
[[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544]](c)
records as its AM-9 complexity floor from quoted pages (attributed here to
Dubickas' lower bound for the complexity of Collatz words encoding
divergent trajectories, Theorem 5 of
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas (2009)]],
page 246, an attribution L544 does not carry and that card checks against
the print); taking the
two equal factors to be consecutive block copies recovers
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]'s
law at `K = L(j−1)`. What this flank adds is that **all three are one
inequality**, that the inequality is the *exact* firing condition of the
mechanism (nothing weaker fires, nothing stronger is available), and the two
consequences below.

### The greedy witness word is unrealizable

`floor_forced_word_law`'s near-critical witness is the gap-one depth word
with `d_j = 2` for `j < 74` and thereafter `d_j = 2` iff `ρ_j < τ_j`,
`ρ_j = λD_j − j`, `τ_j = 2log₂(j+2)`. That page proves the band
`|ρ_j − τ_j| < 1` for `j ≥ 74`, hence
`(j+2)²/2 < P_j/Q_j < 4(j+2)²`, and states its own remaining obligation:
realization is equivalent to boundedness of the least cylinder
representatives `(r_N)`, with "nothing here proves `(r_N)` unbounded".

> **Greedy seed escape.** `sup_N r_N = sup_N r̄_N = ∞`. Equivalently the
> word's unique point `m_* ∈ Z_2` is not a positive integer, and the
> witness word has no positive-integer realization.

Three ingredients, in order.

**(a) The height envelope.** With `S_N = Σ_{k<N}2^{H_k}/3^{D_{k+1}}` one has
`m_N = (P_N/Q_N)(m_0 + S_N)` and `0 < S_∞ < 2` (pre-seam the geometric sum
`Σ_{k<74}2^{3k}/3^{2k+2} = 1 − (8/9)^{74} < 1`; post-seam the band's lower
half gives each term `< 2/[3(k+2)²]`, tail `< 2/225`). So a hypothetical
positive realizer `M` gives, for every anchor `j ≥ 74`,
`0 < x_{r_j} < 16(M+2)(j+2)²`, and in parity-position coordinates
(anchor `j` sits at position `≥ 2j`; in-block values are `≤ 3^{d_j}m_j`)
`Φ(n) = 40(M+2)(n+4)²`.

**(b) The factor-complexity upper bound — the one genuinely new ingredient.**
Write `β = log₂(4/3)`, `F(x) = (βx + 2log₂(x+2))/λ = θx + κ'log(x+2)` with
`θ = β/λ` and `κ' = 2/log(3/2) < 6`. Then, for `j ≥ 74`,

```
1{d_j = 2} = ceil F(j) - ceil F(j-1).
```

*Proof.* `D_j = j + a_j` with `a_j = #{i<j : d_i = 2}`, so the greedy rule
reads `d_j = 2 ⟺ a_j < F(j)`. The base certificates `2^219·75² > 3^146` and
`2^220·75² < 3^147` give `73 < F(73) < 74`, so `a_74 = 74 = ⌈F(73)⌉`; the
seam certificate `8·76² < 9·75²` with monotonicity of
`2log₂((j+2)/(j+1))` gives `0 < F(j) − F(j−1) < 1` for `j ≥ 74`; induction
on the two cases `⌈F(j−1)⌉ < F(j)` and `⌈F(j−1)⌉ ≥ F(j)` yields
`a_j = ⌈F(j−1)⌉`. ∎

> **Factor bound.** The number of distinct length-`q` depth factors at
> starts `n ≥ 74` is at most
> ```
> C_q = (q+2)(binom(q+1,2)(6q+2) + 1) = O(q^4).
> ```

*Proof.* Put `x = n−1 ≥ 73`, `G_i(x) = F(x+i) − F(x)`,
`ε(x) = ⌈F(x)⌉ − F(x) ∈ [0,1)`. Then
`⌈F(x+i)⌉ − ⌈F(x)⌉ = ⌈G_i(x) − ε(x)⌉ = ⌊G_i(x)⌋ + 1{{G_i(x)} > ε(x)}`, so
the factor at `x` is determined by the integer-part vector `(⌊G_i(x)⌋)_{i≤q}`
together with the rank of `ε(x)` among the fractional parts
`({G_i(x)})_{i≤q}` — at most `q+2` cuts. Both data change only where some
`G_j − G_i ∈ Z` for `0 ≤ i < j ≤ q` (the pairs with `i = 0` are exactly the
integer-part changes, since `G_0 ≡ 0`). Each such difference
`θ(j−i) + κ'log((x+j+2)/(x+i+2))` is strictly decreasing on `x ≥ 73` with
total variation `κ'log((75+j)/(75+i)) ≤ κ'log(1+q/75) < 6q`, so meets at most
`6q+2` integers. Hence at most `K_q = binom(q+1,2)(6q+2)` critical points,
so at most `K_q + 1` regions, so at most `(q+2)(K_q+1)` factors. ∎

A length-`N` **parity** factor is fixed by its offset in its opening block
(`≤ 3` values) and the depth factor of the `≤ ⌈N/2⌉+1` blocks it meets, so
`p_w(N) ≤ 3·C_{⌈N/2⌉+1} + 3·74 = O(N^4)` as well (the constant covers the
windows overlapping the pre-seam prefix).

**(c) Firing.** The word is not eventually periodic: a period of length `p`
and depth sum `D` shifts `ρ` by the nonzero constant `log₂(3^D/2^{D+p})`
(nonzero by unique factorization), hence linearly, against
`ρ_j = τ_j + O(1) = O(log j)`. An orbit revisit would make it periodic, so a
positive realizer has pairwise distinct values. Now `Φ(p_w(K))` is polynomial
in `K` while `2^K` is exponential, so the firing condition fails for large
`K`: no realizer. Since realization is equivalent to boundedness of `(r_N)`
(`floor_forced_word_law`, seed-floor bullet) and `(r_N)` is nondecreasing,
`sup_N r_N = ∞`; and `r̄_N = [m_*]_{Q_N}` bounded would make `m_*` a positive
odd integer, already excluded. ∎

**Why the band is load-bearing.** Corollary A1 alone does **not** kill this
word: its parity complexity grows at slope ≈ 3.3 (`p_w(39) = 129`, measured),
above `κ = 1.7095`, so the floor `2^{K − αp_w(K)}` is vacuous. The quadratic
envelope is what makes the mechanism fire, and with `Φ(n) = 40(M+2)(n+4)²`
the inequality at `K = 39` already forces `M ≥ 776,973`, i.e. `M > 7.7·10^5`,
growing like `2^K/K²`.

**Effective finite-depth form.** For `q ≥ 1`, take the first equal pair
`s < t` of length-`q` depth factors among starts `74,…,74+C_q`, put
`p = t−s`, `D = Σ_{i∈[s,t)}d_i`, `A = 3^D`, `B₀ = 2^{D+p}` (`A ≠ B₀`), and

```
k = min{k>=1 : A^k (s+2)^2 >= 4 B_0^k (s+kp+2)^2}   if A > B_0,
    min{k>=1 : B_0^k >= 4 A^k}                      if A < B_0.
```

Equal anchor values at `s,t` would force `p`-periodicity through `kp`
anchors, whence `|k log₂(A/B₀) − 2log₂((s+kp+2)/(s+2))| < 2` from the strip
`|ρ − τ| < 1` at the two endpoints — contradicted by the choice of `k`. So at
any prefix depth `N` beyond the first index at which the two factors stop
agreeing (`N = t + b + 1` with `b` the maximal agreement length; the table
uses this `N`), or at `N_q = t + max(q, kp) + 1` through the band at `s` and
`s + kp`, the anchor values at `s, t` are distinct and congruent modulo
`2^ℓ`, `ℓ = Σ_{i∈[s,s+q)}(d_i+1) ≥ 2q`, giving
`r_{N_q} > 2^ℓ/(16(t+2)²) − 2`. For an input bound `R`,
`q_R = min{q : 2^{2q} > 16(R+2)(C_q+76)²}` and `N(R) = N_{q_R}` satisfy
`r_{N(R)} > R`. All comparisons are integer comparisons.

Certificates (computational evidence, at exactly these ranges):

| `q` | equal starts `(s,t)` | anchor period | `ℓ` | prefix depth | certified floor | least seed |
|---|---|---|---|---|---|---|
| 16 | (74, 91) | 17 | 44 | 117 | 27 bits | 338 bits |
| 64 | (236, 247) | 11 | 175 | 323 | 156 bits | 903 bits |
| 128 | (649, 730) | 81 | 348 | 870 | 325 bits | 2390 bits |
| 256 | (952, 1137) | 185 | 695 | 1450 | 671 bits | 3962 bits |

The explicit `q_R` search gives `q_{2^64} = 60`, `q_{2^1024} = 553`,
`q_{2^16297} = 8205` — evaluations of a deliberately loose construction, not
claims that its pigeonhole range was enumerated.

### The family, and where its constants are not uniform

The same proof covers the whole fixed-target greedy family of
`floor_forced_word_law`: for fixed `c > 1` replace `τ_j` by `c log₂(j+2)`.
The band lemma holds past a finite seam for every `c > 0`, giving
`(j+2)^c/2 < P_j/Q_j < 4(j+2)^c`; the carry series converges because
`2^{H_j}/3^{D_{j+1}} < 2/[3(j+2)^c]`; and the rounding function has the same
shape with `κ' = c/log(3/2)`, so only the constant in the total-variation
step changes. Certificates:

| `c` | seam `J` | strip failures | `q=64` pair | `ℓ` | certified floor |
|---|---|---|---|---|---|
| `3/2` | 51 | 0 / 849 | (156, 167) | 175 | 157 bits |
| `2` | 74 | 0 / 11925 | (236, 247) | 175 | 156 bits |
| `3` | 123 | 0 / 777 | (142, 146) | 176 | 158 bits |
| `11/10` | 34 | 0 / 866 | (119, 130) | 175 | 157 bits |

**Non-uniformity, stated.** The seam *shrinks* as `c ↓ 1` (34 at `c = 11/10`),
because a lower target is crossed sooner. The non-uniformity is in the
**carry**: `S_∞(c) → ∞` as `c ↓ 1` (the series diverges at `c = 1`;
`S_∞(11/10)` exceeds 1.6 and is below 3.4 by the band, against
`S_∞(2) < 1.002`). Harmless at each fixed `c` — the
contradiction is exponential against polynomial — but the transfer's `S`
constant is unbounded on the family, so no statement here is uniform in `c`.

### Corrected cap law: eventual finite localization

> **Cap law (corrected).** If `Φ(n) ≥ 2^{γn}` and
> `p_w(K) ≥ 2^{hK}` for fixed memberwise constants `γ,h > 0`, then there is
> `K_0 = K_0(γ,h)` such that
> ```
> Φ(p_w(K)) ≥ 2^{γ 2^{hK}} > 2^K + 2       for every K ≥ K_0.
> ```

*Proof.* Choose `K_0` with
`γ2^{hK_0} > K_0+1` and
`2^h ≥ (K_0+2)/(K_0+1)`. The latter ratio decreases, so induction gives
`γ2^{hK} > K+1` for all `K ≥ K_0`; exponentiation gives the displayed
inequality. ∎

This is **eventual**, not an every-`K` statement. For the discarded
quantifier take `h=1`, `γ=1/4`, `p_w(K)=2^K`, and
`Φ(n)=2^{1+n/4}`. At `K=1`, fourth powers give
`Φ(p_w(1))^4=64<256=(2^1+2)^4`, so the collision test fires. The simpler
boundary `Φ(n)=2^n`, `γ=h=K=1`, gives equality `4=4`, also refuting the old
strict inequality.

Thus genuine memberwise exponential hypotheses reduce possible firing indices
to the finite set `1 ≤ K < K_0`; they do not show that set empty. Nor can the
finite-word cardinality statement in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]
be transported to each infinite member's subword complexity. Its period
`(10)(110)^3` has seven ones in length eleven and hence positive drift
`3^7>2^11`, but its memberwise complexity is at most eleven. The categorical
post-FLOOR residual fence and the claim that no refinement can reach it are
therefore withdrawn. The mechanism's class boundary is
exactly the set of `(w, Φ)` admitting some `K` with `2^K + 2 > Φ(p_w(K))`.
The evidence retains only a finite high-complexity prefix: it has positive
finite-prefix drift and no firing at the tested `K < 24`. That is
computational evidence, neither positive entropy nor an asymptotic boundary
theorem.

**Trichotomy (prose judgment).** `NT` forces `ρ_j → ∞`, so the corner grammar
splits by the *rate*:

| `ρ_j` growth | envelope `Φ` | complexity the mechanism reaches |
|---|---|---|
| `O(log j)` — the greedy family | polynomial | up to `2^{K/c}`: nearly all |
| `j^θ`, `0 < θ < 1` | `2^{Θ(j^θ)}` | up to `≈ (K/γ)^{1/θ}` |
| `Θ(j)` — the counting fence | `2^{Θ(j)}` | below slope `κ` only |

The low row is dead on the conditional fragments above; the high row
receives only the corrected finite-localization statement when memberwise
hypotheses are separately supplied; the middle row is
charted on both ends in the next subsection — inhabited at every rate, and
dead below the explicit boundary exponent `θ* = (√13−3)/2`.

### The middle row: inhabited at every rate, dead below θ* = (√13−3)/2

Rungs per clause: the construction, strip, corner-conjunction membership,
factor bound, and the kill below `θ*` are **candidate proofs** (tier 0);
the `θ = 1/4` certificate tables are
**computational evidence** at exactly their stated ranges; the two closing
readings are **prose judgment**, labeled. Extra conventions here:
`μ = log₂3`, `β = log₂(4/3) = 2 − μ`, `θ₀ = β/λ = 0.7095…`.

#### The θ-bracket family

For `0 < θ < 1` put

```
F_θ(x) = (x^θ + βx)/λ,
x₀(θ)  = (θ/(2λ−1))^{1/(1−θ)},      J₀ = max(2, ⌈x₀(θ)⌉ + 1),
```

and define the word `w^{(θ)}` by `d_j = 2` for `j < J₀` and

```
d_j = 1 + (⌈F_θ(j)⌉ − ⌈F_θ(j−1)⌉)        (j ≥ J₀).
```

(`2λ − 1 = log₂(9/8)`. At `θ = 1/4`: `x₀ = 1.673…`, `J₀ = 3`.)

**(i) Well-defined.** `F_θ'(x) = (θx^{θ−1} + β)/λ > 0`, and
`θx^{θ−1} < 2λ−1` for `x > x₀(θ)`, so by the mean value theorem
`0 < F_θ(j) − F_θ(j−1) < 1` for `j ≥ J₀`; hence the ceiling increments lie
in `{0,1}` and `d_j ∈ {1,2}`. **Nonresonance hypothesis (load-bearing;
the unrestricted claim is refuted — see the scope repair below):** call θ
*nonresonant* when no comparison `Aμ − B = x^θ` holds exactly with
integers `A ≥ 1, B, x ≥ 1`. Under nonresonance, `F_θ(x)` is never an
integer at integer `x ≥ 1` and every comparison `Aμ − B ≷ x^θ` is strict,
which is what lets a driver generate the word *exactly* by
escalating-precision interval arithmetic on `μ` with guaranteed
termination. For rational θ (in particular the evidence driver's
`θ = 1/4`) nonresonance is a theorem: `F_θ(x) = a ∈ Z` reads
`(a+x)μ − (a+2x) = x^θ`, i.e. `3^{a+x}/2^{a+2x} = 2^{x^θ}`; `x^{1/4}` is
an integer or an algebraic irrational, so the right side is rational
only if `x^θ = n ∈ Z`, and then `3^{a+x} = 2^{a+2x+n}` contradicts
unique factorization (`a + x ≥ 1`); the irrational-algebraic case is
transcendental by Gelfond–Schneider.

**Scope repair (the θ = 1/4 word and every retained certificate
surviving).** For arbitrary REAL θ the
never-integer claim and its strict-strip consequence are FALSE:
Gelfond–Schneider needs an algebraic irrational exponent, and resonant
real θ exist — exact witness `x = 100`, `a = 88` with
`100^θ = 188μ − 288` (three integer-power comparisons certify
`0 < θ < 1/2`, `x₀ < 100`, `J₀ ≤ 101`), where `F_θ(100) = 88` exactly and
the strict strip fails at `j = 101`. Every general-real-θ statement on
this page therefore carries the nonresonance hypothesis; alternatively
the half-open error interval `[0,1)` with the correspondingly half-open
drift strip retains arbitrary real θ.

**(ii) Two-count identity.** For `j ≥ J₀` the number of twos is
`a_j = ⌈F_θ(j−1)⌉ + Δ₀`, `Δ₀ = J₀ − ⌈F_θ(J₀−1)⌉` (telescoping; at
`θ = 1/4`, `Δ₀ = 3 − 4 = −1`).

**(iii) Drift strip.** With `δ_j = ⌈F_θ(j−1)⌉ − F_θ(j−1) ∈ (0,1)` and
`D_j = j + a_j`,

```
ρ_j = λa_j − βj = (j−1)^θ + (λΔ₀ − β) + λδ_j,
```

so, strictly,

```
ρ_j − (j−1)^θ ∈ (c⁻, c⁺),   c⁻ = λΔ₀ − β,   c⁺ = c⁻ + λ        (j ≥ J₀).
```

At `θ = 1/4` this is `ρ_j − (j−1)^{1/4} ∈ (−1, −β)`. The strip is an exact
identity of the construction, not a tracked estimate: the word IS the
bracket word of its own target.

**(iv) Membership: the corner conjunction is inhabited at every rate.**
For every `θ ∈ (0,1)`, `w^{(θ)}` is an aperiodic gap-one word satisfying
the FLOOR-compatible corner conjunction `NT ∧ H2 ∧ Σ_j 2^{−ρ_j} < ∞` of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]:

- **NT**: `ρ_j = (j−1)^θ + O(1) → ∞`.
- **H2 at V = 1**: `floor_forced_word_law` proves it from
  `S_j − S_{j+1} = 5d_j + 2 − 3d_{j+1} ≥ 1`, an inequality over the
  alphabet alone (minimum 1 at `(d_j,d_{j+1}) = (1,2)`), so it holds for
  every gap-one word, this one included.
- **Ledger series**: `2^{−ρ_j} < 2^{−(j−1)^θ − c⁻}`, and `Σ_j 2^{−j^θ}`
  converges for every `θ > 0`.
- **Aperiodic**: an eventually periodic word shifts `ρ` by
  `log₂(3^D/2^{D+p}) ≠ 0` (unique factorization) per period, hence
  `|ρ_j|` grows linearly or `ρ` is eventually constant — both contradict
  the sublinear unbounded strip.
- **Carry**: `S_∞ = Σ_k 2^{H_k}/3^{D_{k+1}}` converges:
  `−log₂ term_k = ρ_k + λd_k + 2 ≥ (k−1)^θ + c⁻ + λ + 2`. (Unlike the
  `c`-family, this holds *uniformly better* as `θ` varies — the series is
  stretched-exponentially convergent for every `θ > 0`; at `θ = 1/4` the
  exact partial is `S_{2200} = 14.90…` with certified `S_∞ < 64`.)

This settles the **existence half** of the trichotomy's middle-row
question: the corner grammar admits aperiodic words with
`ρ_j = Θ(j^θ)` at *every* `θ ∈ (0,1)` — the row is not vacuous, at any
rate. It also sharpens the demand-law reading on
[[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]:
the corner conjunction admits inhabitants that are provably unrealizable
(below), so the word-level conjunction alone cannot detect realization —
with witnesses now *inside* the conjunction, not merely at its boundary.

**(v) Factor bound.** For `j ≥ J₀` the number of distinct depth factors
of length `q` is at most

```
C^{(θ)}_q = (q+2)·(binom(q+1,2)·(κq^θ + 2) + 1) = O(q^{3+θ}),
```

and `κ < 2` (`λ > 1/2` since `9 > 8`), so `C^{(θ)}_q ≤
(q+2)(binom(q+1,2)(2q^θ+2)+1)`. *Proof:* the counting scheme above
transports verbatim with `g(x) = x^θ` in place of `log(x+2)`:
`G_i(x) = F_θ(x+i) − F_θ(x) = θ₀i + κ[(x+i)^θ − x^θ]`; each pair
difference `G_j − G_i` is strictly decreasing in `x` (`θ − 1 < 0`) with
total variation over `[J₀−1, ∞)` at most `κ[(J₀−1+j)^θ − (J₀−1+i)^θ] ≤
κ(j−i)^θ ≤ κq^θ` (subadditivity of `x^θ`), so it meets at most `κq^θ + 2`
integers; at most `K_q = binom(q+1,2)(κq^θ+2)` critical points, `K_q + 1`
regions, `q + 2` cuts per region. ∎ Parity conversion as above:
`p_w(K) ≤ 3·C^{(θ)}_{⌈K/2⌉+1} + 3(J₀+1)` (the constant covers
seam-overlapping windows).

**(vi) The kill below θ\*.** Let `θ* = (√13 − 3)/2 = 0.302775…`, the
positive root of `θ(3+θ) = 1`.

> **Middle-row seed escape.** For every `θ ∈ (0, θ*)`:
> `sup_N r_N = sup_N r̄_N = ∞` for `w^{(θ)}`; its unique 2-adic seed is
> not a positive integer; no positive integer realizes it.

*Proof.* Suppose `(r_N)` bounded; nestedness and monotonicity make it
eventually constant, `M ∈ Z_{>0}`, which then realizes the whole word from
`X₀ = 4M − 1` (`d₀ = 2`). An orbit revisit would make the parity word — and
hence the depth word, since `0`s delimit blocks — eventually periodic,
excluded by (iv): the orbit has pairwise distinct values. Envelope: parity
position `n` lies in block `j(n) ≤ n/2` (blocks have length `≥ 2`), and
in-block values satisfy `x_n + 1 ≤ 3^{d_j}m_j ≤ 9·2^{(j−1)^θ + c⁺ + 1}(M +
S̄)` by the strip, so `Φ(n) = 9·2^{c⁺+1}(M+S̄)·2^{(n/2)^θ}` is a
nondecreasing envelope. The firing condition then demands, for
every `K`,

```
2^K + 2 ≤ Φ(p_w(K)) ≤ 9·2^{c⁺+1}(M+S̄)·2^{(p_w(K)/2)^θ},
```

and `p_w(K) = O(K^{3+θ})` by (v), so the right side's exponent is
`O(K^{θ(3+θ)}) + O(1) = o(K)` exactly when `θ(3+θ) < 1`, i.e. `θ < θ*` —
contradiction at large `K`. So `(r_N)` is unbounded; and `r̄_N` bounded
would make `m_*` a positive odd integer, forcing `(r_N)` eventually equal
to it — already excluded. ∎

At `θ = 1/4`: `θ(3+θ) = 13/16`, and the exponent arithmetic in the
effective form below is exact in integers (denominator 16), no interval
step needed.

**(vii) Effective form at θ = 1/4.** Mirroring the finite-depth
construction above with the quartic window in place of the
quadratic one: equal length-`q` factors at `s < t` give
`|k·log₂(A/B₀) − ((s+kp−1)^{1/4} − (s−1)^{1/4})| < λ < 1` for `k`-fold
period continuation (the strip has width `λ`, and the `ρ`-route needs no
endpoint-depth cancellation), so the integer-safe break index

```
k = min{k ≥ 1 : A^k ≥ B₀^k·2^{⌈(s+kp−1)^{1/4}⌉ − ⌊(s−1)^{1/4}⌋ + 1}}   (A > B₀)
    min{k ≥ 1 : B₀^k ≥ 2A^k}                                          (A < B₀)
```

forces distinct anchor values, and for an input bound `R = 2^b` (`b ≥ 6`)

```
q_R = min{q : 2q ≥ ⌈(C_q + q + 3)^{1/4}⌉ + b + 10}
```

(with `C_q = C^{(1/4)}_q` in its integer-rounded form and `S̄ = 64`)
gives an explicit depth `N(R)` with `r_{N(R)} > R`. Exact evaluations:
`q_{2^64} = 51`, `q_{2^1024} = 614`, `q_{2^16297} = 8995`.

#### Middle-row certificates (computational evidence, at exactly these ranges)

Word depth 3000, factor starts 2700, every decision exact
(`middle_row_checks.py`, 41 checks, 0 failures; the `μ`-oracle is a
Stern–Brocot interval refined by integer power comparisons):

| leg | result |
|---|---|
| word | increments in `{0,1}`, 0 bad of 2997; twos 2140 / ones 860 (`θ₀ ≈ 0.7095`) |
| strip | `ρ_j − (j−1)^{1/4} ∈ (−1, −β)` at every `j ∈ [3, 3000)`, 0 bad |
| aperiodicity | no period `p ≤ 400` in range |
| cylinders | `r_N` odd, nested, monotone; hop-exact at `N = 320`; 5970 bits at `N = 2200` |
| carry | `S_{2200} = 14.9007…` exact; certified `S_∞ < 64` |
| corner | H2 alphabet inequality; NT witness; ledger series certified convergent |

Collision certificates (first repeated pair per `q`, starts `≥ 3`):

| `q` | `(s,t)` | `ℓ` | `v₂(X_t−X_s)` | certified floor | actual seed |
|---|---|---|---|---|---|
| 16 | (13, 17) | 44 | 51 | `2^38` | 98 bits |
| 64 | (150, 203) | 174 | 182 | `2^166` | 734 bits |
| 128 | (182, 284) | 348 | 357 | `2^340` | 1128 bits |
| 256 | (728, 794) | 695 | 704 | `2^686` | 2857 bits |

Each certificate: the `T`-walk from `X₀ = 4r_N − 1` realizes the blocks
`1^{d_j}0` to its stated depth, the closed form `Q_j m_j = P_j m_0 + C_j`
matches the walk at `s` and `t`, and `X_s ≡ X_t (mod 2^ℓ)` with
`X_s ≠ X_t`.

Measured factor complexity: 16 / 45 / 120 / 314 / 937 / 2194 at
`q = 8 / 16 / 32 / 64 / 128 / 256` — far inside the proved `O(q^{3.25})`
at every measured `q`. (Correction note: the last-doubling growth
exponent `≈ 1.23` as printed is a truncation artifact of the short
census (word depth 3000, factor starts 2700) — the exponent climbs to
≈ 1.67 by N = 60000; treat the measured census as a lower envelope
only, never as evidence of an `O(q^{1.23})`-class bound.)

Mutation controls (`mutation_controls.py`, 6 controls, 0 escaped): a
flipped letter breaks the exact strip; `r_N + 2` fails hop realization;
`X_t + 2^{ℓ−1}` breaks the collision congruence; each paired with its
true-data control. The `μ`-oracle's Stern–Brocot denominator is capped at
`2·10^6` (a cost guard only — every decision is still settled by exact
integer power comparisons, with on-demand escalation inside the cap; the
final run used denominator 1,826,035 and no decision hit the cap).

#### What the extension changes, and what it leaves

**The trichotomy's middle row is now charted on both ends** (prose
judgment): inhabited at every rate `θ ∈ (0,1)` — by canonical bracket-word
inhabitants sitting inside the corner conjunction — and *dead below
`θ*`*: every `w^{(θ)}` with `θ < θ* = 0.3027…` is unrealizable by the same
firing condition that killed the greedy family, with effective depths. The
mechanism's reach is therefore not confined to the logarithmic row; it
penetrates the middle row up to an explicit boundary exponent.

**The open half `[θ*, 1)`, with its exact lever** (prose judgment). For
`θ ≥ θ*` the construction still inhabits the row, but the proved
complexity bound `O(q^{3+θ})` exceeds the firing threshold `q^{1/θ}`. The
lever is purely a complexity question about a fixed explicit word: **any
proved bound `p_{w^{(θ)}}(q) = O(q^γ)` with `γ < 1/θ` extends the kill to
that `θ`**; a bound of degree `< 1/θ` for all `θ < 1` — e.g. the `O(q²)`
shape the bracket-word literature (Adamczewski–Konieczny,
arXiv:2203.10814) makes plausible but is **not** here checked to cover
(the measured census exponent is a window-truncation artifact and
supports no specific degree) — would kill the entire middle row. That named question, not a new mechanism, is the honest next
target on this ladder. The corrected cap law only localizes high-row
firing to finitely many `K` under separate memberwise exponential
hypotheses; it does not establish untouchability. New in the extension
(tier 0 throughout): the `θ`-family
construction, the exact-identity strip (no greedy induction needed),
corner-conjunction membership at every rate, the kill below the explicit
boundary `θ*`, and the exact-arithmetic generation method for
irrational-target bracket words (termination under the nonresonance
hypothesis; Gelfond–Schneider for rational θ). No
Stewart, Senge–Straus, Dubickas, or Konieczny–Müllner theorem is consumed
by the extension.

### Novelty, stated

The collision mechanism is **published** (Dubickas' complexity lower bound
for Collatz words encoding divergent trajectories,
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas (2009)]],
Theorem 5, page 246, with the proof on pages 249–250 — the `1.7095`
slope L544(c) records from quoted pages, as `escape_time_complexity_floor`
notes) and **filed** (that page's Theorem A and Corollary A1).
Subexponential subword complexity for words of the form
`⌈θn + κ'log(n+2)⌉`-increments is very
likely **published in strictly greater generality**: Konieczny and Müllner,
*Bracket words along Hardy field sequences* (Ergodic Theory Dynam. Systems 44
(2024) 2621–2648; arXiv:2302.09626) prove bracket words along Hardy field
sequences are deterministic, i.e. have subexponential subword complexity, and
the greedy witness's depth word (the rounding identity of (b)) is such a
bracket word; a conventions-level check against that paper is
**not** done here. The residue of novelty in the factor bound is therefore
**effectivity** — `O(q^4)` with explicit constants where the literature gives
`e^{o(q)}`. What has no located precedent is the composition: this
valuation-forced word class has no positive-integer realizer, with an
effective seed floor. Stewart 1980 and Senge–Straus 1973 are **not** consumed:
they bind digit counts of known integers across two bases, and `m_*` is a
2-adic limit.

### Scope of the flank

Nothing here proves L528, G2′, or Collatz; the corrected cap law does not
say that this mechanism cannot reach the residual. No claim id is minted.
No L596, L594, L577 or L568 clause is consumed: the conclusion is absolute
seed escape. L568, refuted as stated and re-scoped in place, carries an
elementary coset dictionary and a conditional reduction that asserts no
windowed lower bound; its sieve lemma is a full-period statement only,
never a windowed one (the window-scope counterexample `39/3 = 13` has its
quotient at offset 202742, outside the ruled `[0, 200000)` window). The
periodic-word case is not touched and does not need to be:
`floor_forced_word_law`'s periodic closure (L268(a)'s sign criterion in
anchor coordinates) already kills every periodic word outright, so the
corner's live enemy set is aperiodic words only.

## Verification record

The exact layer's four sections were adjudicated on the report of an
independent fresh-context verifier (
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify/report|its report for the four sections retained under evidence/verify/]]), one verdict per section, this page repaired to
surviving strength:

- **(A) digit extraction — refutation-failed.** Telescope, exact tail
  valuation, both congruences, sharp cutoff, and the
  general-`(d, g)` scope survived a structurally disjoint terminal-first recomputation.
  One ancillary defect: an unused float computation in
  `evidence/review_audit.py` falsified the evidence card's all-exact
  description; the dead line is deleted and the description is exact
  again. No mathematical clause moved.
- **(B) zero-run/coset weld — refuted-as-stated.** The corner
  specialization `C = C_N > 0` with all four fences (sign, lift,
  zero-run, odd-`g`) survived; the generic hypotheses admitted the
  signed counterexample `P = 3, C = −2` against the `s_i < P` strip
  clause. Repair applied: (B) re-scoped to `C > 0` (strip
  `0 < s_i < P`), the counterexample filed as brick 6.
- **(D) interface identity — refuted-as-stated.** The frozen text
  quantified `L_N` only by the anchored lower bound, which non-minimal
  exponents also satisfy, breaking the one-bit identity and the
  reverse implication. Repair applied: the best exponent is defined in
  (C) and (D) is re-anchored on it — the repaired statement is the one
  the verifier's harness verified at every state.
- **(E′) parity criterion — refutation-failed.** The sufficient
  criterion, onset, and exact per-index certificate survived every
  attack; "never necessary" is re-worded to "not claimed necessary" —
  the 145 odd indices refute only the pointwise converse, and no
  infinite-word counterexample to necessity is on file.

## Aiming

The exact remaining obstruction, in its three coordinates: prove, for
every word of the adaptive aperiodic corner class, the anchored floor
(equivalent to the kill, (D)) — or the bounded-modulus (at most 16)
branch demand failing infinitely often ((E), equivalent up to the
pullback clause) — or the mod-2 parity demand `b_N` even infinitely
often ((E′), sufficient).
The cheapest target is (E′): one parity bit per hop, certificate
`m_0 + S_N >= 2^{H_N}` per even index, measured at coin-flip density
on every live corner word (the adversarial-hunt resistance datum is
withdrawn as a search artifact — see the adaptive-stress note at
(E′)). The standing fence:
aggregate/Weyl machinery is walled for pointwise minima (L545(d), an
open row quoted with no proof in this tree), so an equidistribution
theorem does not discharge it; what is needed is
pointwise non-avoidance at a fixed small modulus on the adaptive
class. Nothing on this page shortens the primary sketch — the
instrument space is re-coordinatized, not the chain of reductions.

**The pullback-sign qualifier on (E).** A consuming scope lemma — the
eventually-all-odd leg of the composition refutation filed on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/_index|band_escape_entropy_pinch]]
— reads (E) as an unqualified equivalence, while the criterion holds
only up to the pullback-sign clause; every consumer of (E) carries the
qualifier.

## Current review

The exact layer's four sections (A), (B), (D) and (E′) were adjudicated, as
the Verification record above states, on the six-claim batch report of an
independent fresh-context verifier dated 2026-07-30, whose retained copy of
2026-09-09 is
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify/report|report]]:
(A) and (E′) refutation-failed; (B) and (D) refuted-as-stated and repaired in
place, (B) to the scope `C > 0` with brick 6 and (D) to the best exponent
`L_N`. The middle row's nonresonance hypothesis was re-checked independently,
with the unrestricted real-θ sentence refuted by the witness `x = 100`,
`a = 88` and the θ = 1/4 word and every retained certificate surviving; the
adjudication of 2026-07-31 and the scope repair are both recorded on this
page.

The page as it stood on 2026-10-02 was re-reviewed blind, from an extraction
of this page and its evidence index kept outside the repository, by an
independent reviewer charged with refutation and then by a distinct grader;
the records are
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify/rereview|rereview]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/verify/rereview_grade|rereview_grade]],
and the grade's outcome is review status reviewed and research state ready,
with no closed outcome. Every statement the route rests on is
refutation-failed: the conventions and hop law; (A), with the exact tail
valuation and both seed congruences; (B) in its `C > 0` scope, with the
odd-last-gap condition and its witness `C_4 = 303`; (C), with its four
displays, the best exponent and the all-low-lift census; (D), with the one-bit
localization, the equivalence under the finite-carry premise and the
`(1, 1, 2)` example; (E) items 1 to 3, with the branch identity and `j_N`
unique; (E′), with its onset and per-index certificate; (F), with the strict
escape, the coordinate weld and the rate `2^{50n−1}`; the ghost, twin and
divergence bullets; bricks 1 to 6; and the flank's firing condition and
exclusion law, the greedy seed escape with its band envelope, rounding
identity and `O(q^4)` factor bound, the `c`-family as scoped, the corrected
cap law with its two mutations, the θ-bracket family (i) to (v) and the kill
below `θ*`. Every quoted count was reproduced, by the lead's programs rerun
outside the repository and by independent exact-integer code: the firing
densities 0.912 to 0.940; the 1,123-bit representative at `H = 1123` with the
floor flat at 75 of 403 hops; the parity densities 0.48 to 0.52 and the 145
odd indices; the stress figures 0.3886, 0.4333 and 0.5891 with 215 of 300
guarded choices; the 1,103 to 1,109-bit representatives at `H = 1109`;
`p_w(39) = 129`; the equal pairs, `ℓ` values and certified floors of both
collision tables; the seams 51, 74, 123 and 34; `S_2200 = 14.9007…`; the
factor counts 16 to 2194; the `q_R` values of both effective forms; and the
evidence index's counts. The refuted sentences are expository, none
load-bearing, and each is corrected above in the grade's exact text: `EXACT_N`
on the corner is a congruence of modulus 8 at a depth-one target and 16 at a
depth-two target, not a mod-8 demand (two corner words with `b_12 ≡ 5 (mod 8)`
at `(d_12, d_13) = (1, 2)` take both values), so (E) item 4, the restatement
table and this page's other modulus words now read at most 16; the sign is
carried by `j_N`, not by the lift branch, since every integer seed is low lift
once `2^{H_N} > |m_*| + S_N`, the constant control included, so the
eventual-high-lift reading in (E) item 5 and in the Twin bullet ends; the
greedy rule of (E″) binds at 75 and 70 of 400 hops in the recorded controls
and degenerates only when a free hop defaults to depth two; the certificate
table's prefix depth is `t + b + 1` with `b` the maximal agreement length, not
the displayed `N_q`; `S_∞(11/10)` exceeds 1.6 and is below 3.4, not about 4.6;
the `K = 39` inequality forces `M ≥ 776,973`, not `M > 7.8·10^5`; the
coin-model and lookahead-20 figures of the (E′) correction note have no
retained program under this lead's evidence and are now so marked; and the
evidence index's two run lines, the audit's run order and the stress driver's
runtime, now name the seven primary drivers the audit reads and the measured
runtime of about one second. Landed as well, as the grade's suggested text:
the `>= 1` reason for the odd normalized tail in (A); the vacuity of the
high-lift kill past `Q_N > B` in (C); the `− S_N` in (E) item 6's certificate;
the pre-seam constant in the flank's parity conversion; and `checks=41` on the
flank card's green line. The route rests on three stated premises, none proved
here: the finite carry `B = sup_N S_N` on every adaptive corner word, cited
from
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
and recomputed for the greedy family through the band and for the `{P,Q}`
family through `3^53 > 2^84`; the band `|ρ_j − τ_j| < 1` of the greedy
witness, an author-recorded proof on that page, read and found sound and
recomputed exactly to depth 3000; and the rows L683, L325(e), L582(ii),
L268(a), L440(c), L260(T1) and L545(d), consumed at their live ledger
standing (L545 is an open row, quoted with no proof in this tree), which
neither record read. Owed program maintenance, not executed by
this review: `independent_audit.py` reads each driver's results file beside
the drivers while `main.py` writes under `output/`, so the two should share
one set of paths, and the "~3 min" in `main.py`'s docstring should follow the
index. The named gap is unchanged: the anchored floor, equivalently the kill
on the adaptive aperiodic corner class, remains open, with (E′)'s pointwise
parity demand as the cheapest target. No tier is assigned by this review, and
no claim's status changes.
