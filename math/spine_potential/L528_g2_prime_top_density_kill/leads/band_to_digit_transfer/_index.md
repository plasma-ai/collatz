---
name: spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer
desc: |
  Lead: the band-to-digit transfer — the named missing object of the
  dual-completion demand law and the stabilization_bridge door —
  constructed at the exact layer. Digit extraction with exact tail
  valuation makes the corner seed's 2-adic digits computable from the
  finite carry rationals; the lift-correct zero-run/coset weld runs
  the long-division state on the +C coset with the integer lift
  load-bearing; the transfer identity's lift dichotomy and the
  interface identity prove the anchored-floor engine hypothesis is
  EQUIVALENT to the kill on the class (no importable engine exists
  below the kill's strength); the branch criterion restates the
  door's datum at modulus <= 8 on the corner and the parity
  criterion at modulus 2 (sufficient); an effective diagonal
  subclass with explicit escape rate is the first theorem on the
  datum. The demand-law flank, folded from the root front's
  independent construction: the firing condition
  2^K + 2 <= Phi(p_w(K)) with its exclusion law, the greedy-witness
  kill, the O(q^4) factor bound, the theta-bracket middle row dead
  below theta* = (sqrt(13)-3)/2, and the corrected cap law --
  eventual finite localization only, not a post-FLOOR residual
  fence. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T18:52:00Z
updated: 2026-07-31T02:20:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence/_index|evidence/]]: Four independent implementations of the band-to-digit transfer's
exact layer (attack primary, two verification-seat rebuilds, one
audit rebuild), all stdlib exact integers/Fraction, every
load-bearing leg with a firing mutation: digit extraction with exact
tail valuation, the lift-correct zero-run/coset weld (sign and
lift mutations), the transfer identity with its lift dichotomy,
the CV1 interface identity, the CV2 branch criterion, the CV4
parity criterion, the diagonal escape class with the coordinate
weld, the failed-approach witnesses, and the adaptive stress
(macro and NT-guarded letter adversaries, four objectives). The
demand-law flank's three exact-integer drivers (the root front's
independent construction, folded into this lead) live under
demand_law_flank/ with their own card.

***

**Lead, tier 0 (author-recorded).** Every result below is at the
mathematical rung stated in place — candidate proof awaiting
adversarial audit unless marked otherwise — verified in-thread by two
independent fresh-context seats and an audit re-derivation (four
implementations total), which is chain hygiene, not a tier. The cited
rows are consumed at their live `math/lemmas.md` standing.

**Reconciliation note (discharged by the fold).** The root front's
independent filing formerly at
[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index|height_complexity_collision]]
lives whole in the demand-law flank section below, at its stated
rungs, its evidence at
[[spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence/demand_law_flank/_index|evidence/demand_law_flank/]];
that entry is now a link-target stub. The flank's CAP comparison is
the corrected cap law: under memberwise exponential complexity and
exponential height it excludes a collision only for all sufficiently
large `K` — eventual finite localization, **not** a categorical
positive-entropy residual fence; family cardinality supplies no
memberwise complexity bound. Neither page may infer from CAP that
every refinement misses the residual; the adaptive pointwise
nonavoidance obligation below remains open.

## Conventions

Anchors as on
[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]]:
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
[[spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]).
The corner grammar is the gap-one depth-`{1,2}` NT∧H2 class of
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|post_floor_counting_fence]].

## (A) Digit extraction — candidate proof

The carry rational telescopes and converges 2-adically with exact
tail valuation:

```
S_N = Σ_{k<N} 2^{H_k}(2^{g_k} − 1)/3^{D_{k+1}},
v_2(S_2 − S_N) = H_N   exactly,
m_* := −S_2 ≡ −C_N 3^{−D_N}          (mod 2^{H_N}),
m_*        ≡ (2^{H_N} − C_N) 3^{−D_N} (mod 2^{H_N+1}).
```

The valuation is exact because `H_{k+1} − H_k = g_k + d_{k+1} >= 2`
makes the `2^{H_N}`-normalized tail odd; the cutoff is sharp (the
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
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]] with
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
[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]],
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
outright kill, the hypotheses weakened to `B` alone (no growth band
needed), and the frontier rate.

*Live-branch scope (three independent implementations, 3,000+ hops):*
on the live corner words — named and adversarially chosen — every
observed hop is LOW lift; the high-lift branch is the dichotomy's
exhaustiveness leg, exercised only on synthetic affine cases, and is
not an operative kill mechanism on the corner.

*Cross-cite (adopted from the spine commons):*
[[spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/_index|all_low_endpoint_transport]]
carries an exact anchor↔tape dictionary confining this page's
high-lift branch to the boundary `a_N = P_N`, and
[[g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]](ii)
(tier 1) empties that boundary inside that lead's own scope fence —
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
[[g2_divergence/div/L582_finite_word_convergent_completion/_index|L582]](ii)
(tier 1) makes `2` primitive modulo every `3^{D_N}`, so the full-coset
minimum is identically `1`.

*Adaptive rider (computational evidence):* an adaptive
least-representative minimizer inside the filed `{P,Q}` family ends at
a 1,123-bit representative at `H = 1123` (holding the floor flat at
only 75/403 hops); the unguarded greedy minimizer in the wider grammar
collapses onto the trivial cycle's word — the only bounded track a
minimizer can find is an actual realization.

## (E) The branch criterion — proved statement (the datum at modulus <= 8)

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
4. On the gap-one depth-`{1,2}` corner the modulus is `<= 8`: the
   door's datum is a prescribed **mod-8 congruence demand on the
   conductor-canonical representatives** at every large `N`, replacing
   the exponential-scale anchored floor. Measured firing density on
   live corner words: 0.912 (member c), 0.925 (`P^∞`), 0.940
   (`(PQ)^∞`), 0.922 (`(QP)^∞`), with `b_N mod 8` empirically flat.
5. Sign: the test fires at every tested index on twin-realized words
   (negative-integer seeds inside the two nontrivial `3x−1` cycles) —
   correctly, since those have no positive realization. The plus/twin
   split is the lift dichotomy: `m_* ∈ Z_{<0}` ⟺ eventual high lift;
   `m_* ∈ Z_{>0}` ⟺ eventual low lift with `EXACT_N`; the twin form
   reads the negated coset.
6. Cross-validation: on the corner words the last firing index
   certifies `m_0 >= 2^{1109}` against a directly computed least
   representative of 1,103–1,109 bits at the same index — the one-hop
   certificate recovers the filed seed floor; its advantage is
   locality (modulus `<= 8` at a single hop), not strength.

Filed relation:
[[g1_tower/L596_coset_minimum_duality_lemma/_index|L596]] (tier 0 —
live ledger tier; an outside tier-0 row informs, never supports)
carries THEOREM U at gap one and the one-way floor
"`m' < 3^d` ⟹ `m'` is the least representative" (its iff-form recorded
false) — only that one-way direction is used here, and it is elementary:
`m' ≡ m (mod 3^d)` with `0 < m' < 3^d` forces `m'` to be the least
positive residue of its class, proved in place by the division algorithm;
[[g2_divergence/L557_any_defect_pointwise_identity/_index|L557]]'s proof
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
choice budget reproduces 0.3886/0.4333/0.5891 to the digit, and a
lookahead-20 dodger under true NT credit reaches even-density 0.052
(≈ 1/horizon, no floor resolved) while STILL admitting no all-odd
tail — the adaptive-stress "resistant" reading downgrades to
budget-limited-search; the extinction record is on
[[spine_potential/L528_g2_prime_top_density_kill/routes/parity_quota_extinction/_index|parity_quota_extinction]].)

The restatement chain, with standings:

| form | modulus | standing |
|---|---|---|
| anchored floor with `f(N) → ∞` | `2^{H_N}` | equivalent to the kill on the class (D) |
| branch exactness fails i.o. | `<= 8` on the corner | equivalent up to the pullback-sign clause (E) |
| `b_N` even i.o. | `2` | sufficient, not claimed necessary (E′) |

## (E″) Failed: the greedy branch-violating construction

Choosing `d_{N+1}` at each hop to violate exactness degenerates:
`b_N` is even at every hop, so both choices violate, the rule never
binds, and the word drifts into the constant depth-two neighbourhood
already closed by the periodic dichotomy
([[g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]](a),
[[g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]](c)).
Obstruction: steering to indices where the branch choice is
informative requires controlling the parity of `b_N`, which the
greedy rule does not have. Never re-walk without a parity-control
mechanism.

## (F) The diagonal escape subclass — candidate proof, with caveats

`B_m = 10(110)^m`, `P = B_3 B_4`, `Q = B_4 B_3` (the `{P,Q}` code of
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]).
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
  certificate-proved (`2^84 < 3^53` per macroletter), the
  H2/occupancy leg is filed family-wide as **measurement**
  (`V_j <= 47` at `N = 600`,
  [[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|post_floor_counting_fence]])
  (clause re-scoped at adjudication — the <= 47 cap is
  refuted, exact maximum 48 at that horizon; see that page's
  verification record);
- it does **not** pass the
  [[spine_potential/L528_g2_prime_top_density_kill/doors/stabilization_bridge/_index|stabilization_bridge]]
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
  `5 → 7 → 10 → 5`. Sharper: the twin lane is the eventual-high-lift
  branch of (E5), so the transfer's own dichotomy carries the sign; no
  law on this page is sign-blind.
- **Divergence** is consumed exactly once, upstream (the corner class
  encodes NT through
  [[spine_potential/L683_garcia_tal_floor/_index|L683]] +
  [[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e),
  both tier 1), and never invoked again here.

## Failed approaches (bricks; never re-walk)

1. **The naive signed weld** — the digit state for `−C/P` is
   `+C 2^{−i}`, never `−C 2^{−i}` (the `−C` state computes the twin).
   Brick: the long-division identity (B); mutation fires on all
   909,774 canonical positions.
2. **Early modular reduction** — an odd-modulus reduction of a
   noncanonical lifted state can change the digit; the integer lift is
   load-bearing. Brick: a theorem, 3,700/5,550 explicit witnesses.
3. **The full-coset floor at these conductors** — dead:
   L582(ii) (tier 1) makes the minimum identically 1.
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

## The demand-law flank (folded from the root front's independent construction)

The root front filed this construction on this ladder independently
from the demand-law side; it is folded here whole, at its stated
rungs. Evidence:
[[spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence/demand_law_flank/_index|evidence/demand_law_flank/]]
— three exact-integer drivers (`main.py`, `middle_row_checks.py`,
`mutation_controls.py`), stdlib only, every verdict an integer or
Fraction comparison; run commands and green lines on its card.

**Rungs, per clause (tier 0, author-recorded).** The firing condition,
the exclusion law, the cap law, the `O(q^4)` factor bound and the
greedy kill are **candidate proofs awaiting adversarial audit**; every
certificate table is **computational evidence** at exactly its stated
range; the trichotomy reading is **prose judgment**, labelled where it
appears. No tier is asserted; nothing here has been through an
independent pass.

**Reconciliation with (D): agreement in aim, not equivalence as
stated — open reconciliation item.** The cap law below and the
interface identity (D) above aim at the same post-FLOOR residual, but
they do not meet at the once-claimed corollary: the corrected cap law
yields only eventual finite localization (`K ≥ K_0`), so "no
refinement of this mechanism reaches the post-FLOOR positive-entropy
residual" is withdrawn. They are not equivalent as stated, and
neither implies the other. (D) is a
two-way pricing on the corner hypothesis class: the transfer's
hypothesis, the anchored floor `F_N → ∞`, is *equivalent* to the kill,
consuming the transfer identity and carry convergence and mentioning
no complexity. The cap law is a one-way voiding on a growth-defined
class: memberwise exponential envelope plus memberwise exponential
complexity make the firing condition fail for all `K ≥ K_0`, consuming
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]'s
entropy count and the residual's linear `ρ`-drift, and mentioning no
cylinder representative. The collision's own hypothesis is not its
conclusion: firing implies seed escape (the exclusion law, one-way),
never conversely — so "this mechanism's hypothesis is its conclusion"
describes (D) alone, while the cap law's side is hypothesis-voiding,
not hypothesis-pricing. Where they compose: a corner word on which the
collision fires has `r̄_N → ∞`, so the collision is one engine
supplying (D)'s floor; the cap law localizes where that engine runs
(to `K < K_0` under memberwise hypotheses); (D)
prices every such engine at the kill. Open item: an older standing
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
([[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 2), so
`2^K | x_j − x_i`. Distinctness gives `x_j ≠ x_i`, hence
`2^K ≤ |x_j − x_i| ≤ max(x_i,x_j) − 1 = max(x_i+1, x_j+1) − 2 ≤ Φ(j) − 2
≤ Φ(P) − 2`. ∎

> **Exclusion law.** If for *some* `K` a word `w` and a nondecreasing envelope
> `Φ` satisfy `2^K + 2 > Φ(p_w(K))`, then no positive integer with pairwise
> distinct `T`-orbit obeying `Φ` realizes `w`.

**What this is, and what it is not (cite, do not re-mint).** The mechanism is
already filed and is not new here. Setting `Φ(n) = 2^K` for `n < τ(K)`
recovers
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]'s
**Theorem A** (`p_w(K) ≥ τ(K)`); setting `Φ(n) = (x_0+1)2^{αn}` recovers its
**Corollary A1**, `p_w(K) > κ(K − log₂(x_0+1))`, the published `1.7095`
slope that page records from its source registry (Dubickas' lower bound for
the complexity of Collatz words encoding divergent trajectories); taking the
two equal factors to be consecutive block copies recovers
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]'s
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
`p_w(N) ≤ 3·C_{⌈N/2⌉+1} = O(N^4)` as well.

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
the inequality at `K = 39` already forces `M > 7.8·10^5`, growing like
`2^K/K²`.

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
prefix depth `N_q = t + max(q,kp) + 1` the anchor values at `s,t` are
distinct and congruent modulo `2^ℓ`, `ℓ = Σ_{i∈[s,s+q)}(d_i+1) ≥ 2q`, giving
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
`S_∞(11/10) ≈ 4.6` against `S_∞(2) < 2`). Harmless at each fixed `c` — the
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
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]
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
factor bound, and the kill below `θ*` are **candidate proofs awaiting
adversarial audit** (tier 0); the `θ = 1/4` certificate tables are
**computational evidence** at exactly their stated ranges; the two closing
readings are **prose judgment**, labelled. Extra conventions here:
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

**Scope repair of record (pooled repair-regrade steward; verdict
refuted-as-stated on the unrestricted sentence; the θ = 1/4 word and
every retained certificate surviving).** For arbitrary REAL θ the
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
[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]]:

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
[[spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]:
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

The collision mechanism is **published** (Dubickas' complexity lower bound for
Collatz words encoding divergent trajectories — the `1.7095` slope
`escape_time_complexity_floor` already records from its source registry) and
**filed** (that page's Theorem A and Corollary A1). Subexponential subword
complexity for words of the form `⌈θn + κ'log(n+2)⌉`-increments is very
likely **published in strictly greater generality**: Konieczny and Müllner,
*Bracket words along Hardy field sequences* (Ergodic Theory Dynam. Systems 44
(2024) 2621–2648; arXiv:2302.09626) prove bracket words along Hardy field
sequences are deterministic, i.e. have subexponential subword complexity, and
(11) is such a bracket word; a conventions-level check against that paper is
**not** done here. The residue of novelty in the factor bound is therefore
**effectivity** — `O(q^4)` with explicit constants where the literature gives
`e^{o(q)}`. What has no located precedent is the composition: this
valuation-forced word class has no positive-integer realizer, with an
effective seed floor. Stewart 1980 and Senge–Straus 1973 are **not** consumed:
they bind digit counts of known integers across two bases, and `m_*` is a
2-adic limit.

### Scope of the flank

Nothing here proves L528, G2′, or Collatz; the corrected cap law does not
say that this mechanism cannot reach the residual. No claim id is minted. No L596, L594, L577 or L568 clause
is consumed: the conclusion is absolute seed escape, strictly weaker than
L568's windowed positive-proportion conclusion, and L568's own row records
that its unwindowed form is false (witness `39/3 = 13` at offset 202742,
outside the ruled `[0,200000)` window). The periodic-word case is not touched
and does not need to be: `floor_forced_word_law`'s periodic closure
(L268(a)'s sign criterion in anchor coordinates) already kills every periodic
word outright, so the corner's live enemy set is aperiodic words only.

## Verification record

The exact layer's four sections were adjudicated on the report of
verify steward main.collatz.g2p.verify_g2p_pool5 (report commit
048ffdbd), one verdict per section, this page repaired to surviving
strength:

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
  the steward's harness verified at every state.
- **(E′) parity criterion — refutation-failed.** The sufficient
  criterion, onset, and exact per-index certificate survived every
  attack; "never necessary" is re-worded to "not claimed necessary" —
  the 145 odd indices refute only the pointwise converse, and no
  infinite-word counterexample to necessity is on file.

## Aiming

The exact remaining obstruction, in its three coordinates: prove, for
every word of the adaptive aperiodic corner class, the anchored floor
(equivalent to the kill, (D)) — or the mod-8 branch demand failing
infinitely often ((E), equivalent up to the pullback clause) — or the
mod-2 parity demand `b_N` even infinitely often ((E′), sufficient).
The cheapest target is (E′): one parity bit per hop, certificate
`m_0 + S_N >= 2^{H_N}` per even index, measured at coin-flip density
on every live corner word (the adversarial-hunt resistance datum is
withdrawn as a search artifact — see the adaptive-stress note at
(E′)). The standing fence:
aggregate/Weyl machinery is walled for pointwise minima (L545(d)), so
an equidistribution theorem does not discharge it; what is needed is
pointwise non-avoidance at a fixed small modulus on the adaptive
class. Nothing on this page shortens the map of record — the
instrument-space is re-coordinatized, not the chain.

**Verification debt (standing).** The pullback-sign qualifier on (E)
is undischarged: a consuming scope lemma — the eventually-all-odd leg
of the composition refutation filed on
[[spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch/_index|band_escape_entropy_pinch]]
— reads (E) as an unqualified equivalence, while the criterion holds
only up to the pullback-sign clause. The qualifier rides the pooled
verification-debt list; every consumer of (E) carries it until
discharged.
