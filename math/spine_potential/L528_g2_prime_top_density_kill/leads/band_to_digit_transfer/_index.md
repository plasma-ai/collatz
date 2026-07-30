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
  datum. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T18:52:00Z
updated: 2026-07-30T18:41:27Z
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
(macro and NT-guarded letter adversaries, four objectives).

***

**Lead, tier 0 (author-recorded).** Every result below is at the
mathematical rung stated in place — candidate proof awaiting
adversarial audit unless marked otherwise — verified in-thread by two
independent fresh-context seats and an audit re-derivation (four
implementations total), which is chain hygiene, not a tier. The cited
rows are consumed at their live `math/lemmas.md` standing.

**Reconciliation note (standing obligation).** The root front filed a
lead of this same name on this ladder in its 1.12 wave, built
independently from the demand-law side (radio steer of record:
message 6BC8EFC5; its findings at radio standing: the firing condition
subsumes escape-time floor/A1/repetition-rigidity instruments; the
near-critical greedy witness of
[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]]
is dead at candidate strength; a theta-bracket row dies below
theta* = (sqrt 13 − 3)/2; a CAP LAW places the positive-entropy
exponential-height residual beyond every refinement of this
mechanism). Where the two constructions overlap they agree: the CAP
LAW and the interface identity (D) below say the same thing from two
sides — this mechanism's hypothesis is its conclusion, so no
refinement of it reaches the residual. That filing now lives whole at
[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index|height_complexity_collision]]
(relocated at integration; its evidence tree is intact there). The
fold of that page into this one is owed; until then its findings
inform and are not built on here.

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

For odd `P >= 3`, `gcd(C, P) = 1`, the lifted long-division state
`s_0 = C`, `ε_i = s_i mod 2`, `s_{i+1} = (s_i + ε_i P)/2` produces the
LSB-first binary digits of `−C/P`, with

```
s_i ≡ +C 2^{−i} (mod P);
ε_i = … = ε_{i+ℓ−1} = 0  ⟺  s_i = 2^ℓ s_{i+ℓ}
```

(the forward direction is the literal halving; the converse is
`s_{i+1} >= s_i/2` with equality iff `ε_i = 0`). Inside the canonical
strip (`s_i < P`) the run-end point is `[C 2^{−(i+ℓ)}]_P` with
`s_{i+ℓ}/P < 2^{−ℓ}` — zero runs are exactly coset-hugging events, the
zero-run dictionary of
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]] with
the state on the `+b` coset, as that row already has it.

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
per macroletter). Once `F_N = H_N − L_N >= 1` and `2^{F_N} >= 2B`,
`bitlength(r̄_N) >= F_N`.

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

## (D) The interface identity — proved statement

`Q_N a_N / P_N = r̄_N + S_N` gives, up to one bit,
`F_N = log_2(r̄_N + S_N)`; hence on the hypothesis class

```
F_N → ∞   ⟺   r̄_N → ∞   ⟺   no positive-integer realization,
```

and on a word realized by `m_0` the quantity is `log_2(m_0 + S_N)`,
bounded. **Proving the anchored floor on a class IS proving the kill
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
[[g1_tower/L596_coset_minimum_duality_lemma/_index|L596]] (tier 1)
carries THEOREM U at gap one and the one-way floor
"`m' < 3^d` ⟹ `m'` is the least representative" (its iff-form recorded
false) — only that one-way direction is used here;
[[g2_divergence/L557_any_defect_pointwise_identity/_index|L557]]'s proof
carries representative wrap exclusion in a different conductor
setting.

## (E′) The parity criterion — proved statement (the datum at modulus 2)

If `b_N` is **even** for infinitely many `N`, the word has no
positive-integer realization; each even index certifies
`m_0 + S_N >= 2^{H_N}`. (A positive realization has `b_N = m_N` past
the onset, and mantissas are odd.) Sufficient, never necessary: 145
indices of member c have `b_N` odd with the least representative
already astronomical. Measured densities on live corner words:
0.48–0.52 even; on the constant depth-two control
`b_N = 3^{D_N} − 1` in closed form — it fires everywhere there,
correctly (that word's seed is the integer `−1`).

*Adaptive stress (computational evidence):* an adaptive block-level
dodger (choosing each `{P,Q}` macroblock to minimize even-`b_N` hops,
inside the filed family) reached even-density 0.3886 over 404 hops —
shaving ≈ 0.10 off the coin-flip rate and approaching no all-odd
tail; the forcing adversary reached 0.5891; the NT-guarded
letter-level dodger managed only 0.4333, with the NT guard consuming
215/300 of its choices.

The restatement chain, with standings:

| form | modulus | standing |
|---|---|---|
| anchored floor with `f(N) → ∞` | `2^{H_N}` | equivalent to the kill on the class (D) |
| branch exactness fails i.o. | `<= 8` on the corner | equivalent up to the pullback-sign clause (E) |
| `b_N` even i.o. | `2` | sufficient, not necessary (E′) |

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
  [[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]);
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

## Aiming

The exact remaining obstruction, in its three coordinates: prove, for
every word of the adaptive aperiodic corner class, the anchored floor
(equivalent to the kill, (D)) — or the mod-8 branch demand failing
infinitely often ((E), equivalent up to the pullback clause) — or the
mod-2 parity demand `b_N` even infinitely often ((E′), sufficient).
The cheapest target is (E′): one parity bit per hop, certificate
`m_0 + S_N >= 2^{H_N}` per even index, measured at coin-flip density
on every live corner word, and resistant to its first adversarial
hunt. The standing fence:
aggregate/Weyl machinery is walled for pointwise minima (L545(d)), so
an equidistribution theorem does not discharge it; what is needed is
pointwise non-avoidance at a fixed small modulus on the adaptive
class. Nothing on this page shortens the map of record — the
instrument-space is re-coordinatized, not the chain.
