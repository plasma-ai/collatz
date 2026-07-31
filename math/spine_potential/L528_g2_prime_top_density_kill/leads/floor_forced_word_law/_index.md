---
name: spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law
desc: |
  Lead: the imported reciprocal-sum FLOOR forces a finite even
  bank, convergent anchor-ledger and carry-mass series, and L325's
  odd-clock word laws on every divergent positive orbit, and
  discharges L325(e): no divergent positive orbit is cofinally
  tame, so NT is a theorem there, consuming no L393 clause. The
  old divergent-ledger CARRY corner is orbit-dead; a greedy band
  family with threshold at exactly c = 1 shows the surviving
  convergent-ledger corner abuts the sieve with no margin, its
  near-critical member witnessed at c = 2. The finite bank makes
  the directly derived mantissa-telescope error an orbit constant. At
  the mantissa layer the witness word's forced growth is exactly quadratic and
  consistent, its computable seed floor puts any realization above
  2^16297, the endpoint-coset route closes at every finite index by
  an exact identity, and an eventually periodic corner word has no
  divergent positive realization.
  Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T07:00:00Z
updated: 2026-07-30T11:00:43Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/_index|evidence/]]: Exact-integer evidence for the FLOOR-forced word-law lead: the
target-2 greedy band's certificates and 10,000-block replay, the
H2 score law, anchor factorisation and carry comparisons on honest
orbit prefixes, L325's finite odd-clock identities, an algebraic
model separating finite factor mass from unbounded mantissas, the
L325(e) tame-ledger identities and W-tame/R_p dictionary, the
telescope's exact product bound, and the band family on a ladder
of targets straddling c = 1, plus the mantissa layer: the hop
law and lifting cylinder by orbit walk, the twin lane, the
periodic-word sign dichotomy, the seed floor to N = 6000, and
the coset-floor identity. Every family carries a firing
mutation.

***

**Adopted and graded by the owning front, with a fence.** The forced
package (PACKAGE) is a tier-0 composition: the front's residual of record
([[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index|post_floor_residual]])
keeps it OUT of the residual's statement (conjoining it weakens the
negation onto tier-0 warrant) and admits it only as an optional prover
hypothesis; and the
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]
witnesses satisfy (PACKAGE) too, so the conjunct buys no word-level
separation.

**Lead, tier 0 (author-recorded).** The forced package, the cofinal-tameness
discharge, the band family, and the telescope consequence are compositions at
the mathematical rungs stated in place, awaiting adversarial audit. The
imported FLOOR statement and L325/L379 are cited at their live standing; no
verification tier is asserted for any composition here.

## Conventions

Let \(T(x)=(3x+1)/2\) at odd \(x\) and \(T(x)=x/2\) at even \(x\).
On a divergent positive orbit, write consecutive anchors as \(x_{r_j}\), with

```
x_{r_j} + 1 = 2^{d_j} m_j,
A_j = 3^{d_j} m_j,
g_j = v_2(A_j - 1),
u_j = (2^{g_j} - 1)/A_j.
```

Put `D_j = sum_{i<j}d_i`, `E_j = sum_{i<j}g_i`,

```
rho_j = (log_2 3 - 1)D_j - E_j,
P^ev_N = product_{j<N}(1 + u_j).
```

The letter `rho` prevents collision with L325's Syracuse ratio
`R_p = 3^p/2^{e_p}`.

## The forced package

The imported theorem
[[spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]]
gives

```
sum_p 1/z_p < infinity
```

over all odd points `z_p` of every divergent positive orbit. The anchors are
a subseries, and the odd run from an anchor grows by more than `3/2` at each
step, so

```
sum_j 1/x_{r_j} <= sum_p 1/z_p <= 3 sum_j 1/x_{r_j}.
```

L379's upper factor bracket gives `0 < u_j < 1/x_{r_{j+1}}`. Therefore
`sum_j u_j < infinity` and

```
P^ev_infinity < infinity.
```

The exact factorisation already filed on
[[spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]]
is

```
x_{r_j} + 1 = (x_{r_0} + 1) 2^{rho_j} P^ev_j.
```

Consequently

```
2^{-rho_j}
  = (x_{r_0}+1)P^ev_j/(x_{r_j}+1)
  <= (x_{r_0}+1)P^ev_infinity/(x_{r_j}+1),
```

and hence

```
sum_j 2^{-rho_j} < infinity.
```

Since `g_j >= 1`,

```
u_j <= 2^{g_j}/A_j <= 2u_j,
```

so the per-block carry mass also converges:

```
sum_j 2^{g_j}/A_j < infinity.
```

Finally apply
[[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](c)
directly to FLOOR. Its odd-step product `P^odd`, renormalised value `y`, and
Syracuse ratio `R_p = 3^p/2^{e_p}` satisfy

```
P^odd_infinity < infinity,
y_infinity < infinity,
sum_p 2^{e_p}/3^p = sum_p 1/R_p < infinity,
```

and the dyadic occupancy sum converges. The two products `P^ev` and `P^odd`
are different objects; no notation identifies them.

**Ledger contrast.** None of these convergence laws follows from the
depth/gap ledger alone. FLOOR is global non-ledger arithmetic, exactly the
escape class the face-freeze fences name.

## The cofinal-tameness discharge

L325(c) is not the only clause the import switches on. L325(e) is filed as a
**conditional whose hypothesis is the imported statement verbatim**:

> if `sum_j 1/x_j < infinity` on every divergent positive `T`-orbit, then
> every divergent orbit has, for every fixed `W`, only finitely many `W`-tame
> times `k` — where `k` is `W`-tame iff `3^{O_k} <= 2^{N+W}` for the elapsed
> count `N` and the odd-step count `O_k` from a fixed base.

The import discharges that hypothesis. Therefore, at the import's standing:

> **No divergent positive shortcut-`T` orbit is cofinally tame.** For every
> fixed `W` it has only finitely many `W`-tame times; equivalently
> `R_p -> infinity`, so `NT` holds on every divergent positive orbit.

*The identification with the cofinal-tameness clock is one line.* Between the
base and odd point `p` the elapsed time is `N = e_p` and the odd-step count is
`O = p`, so `W`-tameness there is `3^p <= 2^{e_p + W}`, i.e.
`R_p = 3^p/2^{e_p} <= 2^W`. Hence "some `W` has infinitely many `W`-tame times"
is exactly `liminf_p R_p < infinity`. Nothing on
[[g2_divergence/L393_exact_factorization/_index|L393]]'s ladder is consumed:
the dictionary is derived here and machine-checked in the evidence.

**Ledger reading.** In L393(a)'s two-by-two classification of divergent
orbits, the import empties the divergent-reciprocal-sum column and this clause
empties the **cofinally-tame row**, both cells of it. The single surviving
cell is `NT` together with a convergent reciprocal sum — which is exactly the
corner the rest of this page prices.

**A second, independent route to `NT`.** The forced package above already
gives `sum_j 2^{-rho_j} < infinity`, hence `rho_j -> infinity` along anchors;
and the slope excess is minimised over a block at its two endpoints (it rises
by `log_2 3 - 1` per odd step and falls by one per even step), so
anchor-`rho` runaway is `R_k -> infinity` on the whole clock. The two routes
agree.

**Standing.** Tier 0 as composed here. The conclusion inherits the import's
standing and L325's in-row tier; no clause of L393 is used, so the conclusion
is independent of that row's repair state.

## The old corner is orbit-dead

For any anchor grammar word, divergence of `sum_j 2^{-rho_j}` contradicts the
forced package if the word is realized by a divergent positive orbit.
Conversely, convergence of the series is only the absence of this
FLOOR-derived contradiction in the single `rho` coordinate; it does not
imply realizability or say that FLOOR has no further consequences once
mantissas are supplied. Thus FLOOR's exact sieve locus *in this
one-coordinate test* is the ledger-divergent side.

In particular, the target-`1/2` adaptive word on `even_bank_ledger_cap` is
orbit-unrealizable by a divergent positive orbit. Conditional on the tier-0
candidate proof of
[[spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/_index|near_critical_sparse_selection_fence]],
every Family-N word of its band sub-family (`G_n ≡ 0`, `Δ_0 ≥ 7`) — the
members for which that page proves a divergent ledger series for every `n` —
is likewise orbit-unrealizable. On the two-letter family the page asserts no
all-`n` statement, so no exclusion is claimed there. Both grammars remain
valid ledger countermodels.

## The moved corner has an all-step grammar witness

The band technique is `even_bank_ledger_cap`'s adaptive-greedy word, whose
induction and whose alphabet-level pd/`Q in {1,4}` argument are carried
verbatim; only the target changes. Satisfiability of
`NT AND H2 AND sum_j 2^{-rho_j} < infinity` is already witnessed by that
page's clause (c) fence-witness stream and by the constant word
`d_j ≡ 2, g_j ≡ 1` (ledger series `sum_{j>=1} (8/9)^j = 8` exactly). What the
construction below adds is **near-criticality**: the witness tracks
`2 log_2(j+2)`, so its anchor values grow polynomially, adjacent to the FLOOR
boundary rather than deep inside the convergent regime — one member of the
`c > 1` family of the next section.

Set

```
alpha = log_2(9/8),
beta  = log_2(4/3),
tau_j = 2log_2(j+2).
```

Take `g_j = 1` and `d_j in {1,2}`. A depth-two block adds `alpha` to `rho`;
a depth-one block subtracts `beta`. Choose `d_j = 2` for `j < 74`, and for
`j >= 74` choose

```
d_j = 2  if rho_j < tau_j,
d_j = 1  if rho_j >= tau_j.
```

Then

```
|rho_j - tau_j| < 1  for every j >= 74.
```

The base crossing is certified exactly by

```
9^73 < 8^73 75^2,       9^74 > 8^74 76^2.
```

For `Delta_j = tau_{j+1}-tau_j`, monotonicity and

```
8*77^2 < 9*76^2,        2*77^2 < 3*76^2
```

give `Delta_j < alpha` and `beta+Delta_j < 1` for `j >= 74` (the second
inequality also follows from the first via
`alpha + beta = log_2(3/2) < 1`; it is kept as a direct integer check, not an
independent requirement). If the current
error lies in `(-1,0)`, adding `alpha` and subtracting `Delta_j` keeps it in
`(-1,1)`; if it lies in `[0,1)`, subtracting `beta+Delta_j` does the same.
This proves the band by induction.

The lower side gives `rho_j > 2log_2(j+2)-1 -> infinity`, hence NT, and

```
2^{-rho_j} < 2/(j+2)^2,
```

so the ledger series converges. If `p_j` are anchor positions and
`S_j = 3d_j-2p_j`, then

```
S_j-S_{j+1} = 5d_j+2-3d_{j+1} >= 1.
```

Every anchor is a strict suffix record, the next anchor attains the clearance,
and `Q_j = 3d_{j+1}-2 in {1,4}`. Inside a block the score drops by five per
odd step, so its depth-one point exceeds the next anchor score by
`7-3d_{j+1} in {1,4}`. Hence every block contains a depth-one pd point and
the formal grammar has H2 at `V=1` (the anchor itself may have depth two).

**Scope.** This is a depth/gap grammar object. It assigns no mantissa, asserts
no THEOREM-U realization, and constructs no divergent orbit. It proves that
the FLOOR-compatible corner

```
NT AND H2 AND sum_j 2^{-rho_j} < infinity
```

is satisfiable at the ledger level.

## The band is a family, and the threshold is exactly one

Write `alpha = log_2(9/8)`, `beta = log_2(4/3)`, and note
`alpha + beta = log_2(3/2) < 1` exactly, since `(4/3)(9/8) = 3/2`. The greedy
construction is therefore governed by a single certificate, not two.

> **Band lemma.** Let `tau` be nondecreasing with increments
> `Delta_j = tau_{j+1} - tau_j` in `(0, alpha)` for `j >= J_0`, with
> `sum_{j >= J_0} (alpha - Delta_j) = infinity` (automatic whenever
> `Delta_j -> 0`), **and with the initial-error fence `rho_{J_0} < tau_{J_0}`**
> (equivalently: the first-crossing base condition
> `0 <= rho_J - tau_J < alpha` holds, certified per target family). On the
> alphabet `{(2,1),(1,1)}` take `d_j = 2` until the
> first index `J >= J_0` with `rho_J >= tau_J`, and thereafter `d_j = 2` if
> `rho_j < tau_j`, else `d_j = 1`. Then `J` exists and
> `|rho_j - tau_j| < 1` for every `j >= J`.

*Proof.* Under the all-two prefix the error `rho_j - tau_j` gains
`alpha - Delta_j > 0` per step, and the gains sum to infinity, so the first
crossing index `J` exists; the initial-error fence puts the crossing strictly
after `J_0`, so the base error
`e_J = e_{J-1} + alpha - Delta_{J-1}` lies in `[0, alpha)`. If the error is
negative the step adds `alpha - Delta_j`, which lies in `(0, alpha)`, so the
error stays above `-1` and below `alpha < 1`. If the error is in `[0,1)` the
step subtracts `beta + Delta_j < beta + alpha < 1`, so the error stays above
`-1`. ∎

**Scope repair of record (pooled repair-regrade steward, verdict
refuted-as-stated on the unfenced form; mathematical core surviving).** The
lemma as previously displayed omitted the initial-error fence and is FALSE
without it — exact witness: `alpha = log_2(9/8)`, `J_0 = 10`,
`tau_j = 0` for `j <= 10` and `(j-10)alpha/2` beyond; the all-two prefix gives
`rho_j = j*alpha`, so `J = J_0 = 10` and
`|rho_J - tau_J| = 10*alpha > 1` by the integer certificate
`9^10 = 3486784401 > 2147483648 = 2*8^10`, contradicting the band. The
proof's base-error step silently assumed a below-target predecessor,
unavailable at `J = J_0`. The separately certified `c = 2` instance is not
refuted by this witness and stands; every consumer of the lemma must certify
the fence for its target family.

(The divergent-gains hypothesis is load-bearing for `J`'s existence: strict
per-step gain alone does not force the crossing — a target with
`sum (alpha - Delta_j) < infinity`, e.g. `tau_j = alpha*j + 2^{-j}`, satisfies
the increment hypothesis yet stays ahead of an all-two prefix started far
enough below it forever.)

For `tau_j = c log_2(j+2)` the increments tend to zero, so the lemma applies
for **every** `c > 0`, and `2^{-rho_j}` is within a factor two of
`(j+2)^{-c}`. Hence, on this alphabet:

- `c <= 1`: the ledger series diverges and the word is orbit-unrealizable by a
  divergent positive orbit;
- `c > 1`: the ledger series converges, `NT` holds, every anchor is pd with
  clearance in `{1,4}`, and the same depth-one margin
  `7-3d_{j+1} in {1,4}` gives `H2` at `V = 1`.

Slowly varying targets sit in the same lemma —
`tau_j = log_2((j+2)(log_2(j+3))^{1+eps})` still converges — so the
FLOOR-compatible corner reaches **arbitrarily close to the convergence
boundary**. The sieve is sharp and buys no margin: there is no ledger-level
distance between the surviving corner and the excluded region for a successor
argument to spend.

**Scope.** Every word here is a depth/gap grammar object: no mantissa, no
THEOREM-U hop constraint, no orbit.

## The two banks are compatible

The word “bank” names two different objects. FLOOR makes the even-factor bank
`P^ev` finite. On the depth-`{1,2}`, gap-one family treated here, a
hypothetical divergent realization has unbounded mantissas for the elementary
reason

```
m_j = (x_{r_j}+1)/2^{d_j} >= (x_{r_j}+1)/4 -> infinity.
```

Thus no clause of tier-0 L579 is a premise of this section. (L579 records a
stronger general bounded-recycling law at its live standing.) The two
statements are compatible: when `g_j=1`,

```
u_j = 1/(3^{d_j}m_j),
```

so summability of `u_j` does not bound `m_j` (the evidence's two-bank
separation exhibits this on an abstract sequence model with unbounded odd
mantissas and factor mass below `1/3` — an algebraic compatibility model, not
a THEOREM-U orbit). The self-contained corollary used below is only that a
divergent realization of this bounded-depth witness has a finite even-factor
bank and unbounded mantissas simultaneously. The naked gap-one separator
structure is not excluded by finiteness of `P^ev`.

## What the finite bank does to the mantissa telescope

Taking logarithms in the displayed mantissa hop law and summing gives, directly,
the telescope with error `sum_{n<N} eps_n`,
`eps_n = log_2(1+u_n)`.  No L579 clause is consumed.  On any distinct-value
orbit, ordering the distinct positive anchor values gives the elementary
bound `sum_{n<N} eps_n < log_2(N+1)`.  On a divergent orbit the forced package
removes even that loss: `eps_n <= u_n / ln 2` and
`sum_n u_n < infinity`, so

```
sum_{n<N} eps_n = log_2 P^ev_N <= (sum_n u_n)/ln 2 < infinity   for every N.
```

The telescope therefore reads exactly, up to one additive orbit constant: a
mantissa-bank spike of size `S` at hop `N` on a divergent orbit certifies
accumulated depth-deficit at least `S - log_2 m_0 - (sum_n u_n)/ln 2`, with no
dependence on `N`. The same identity read the other way is this page's
factorisation: `sum_{n<N}(L3 d_n - d_{n+1} - g_n) = rho_N + d_0 - d_N`, so the
two displays are one identity in two coordinates.

This is a statement about L579's row and belongs to the front that owns it;
it is recorded here as a consequence of the forced package, not filed there.

## The witness word at the mantissa layer

The words above are depth/gap grammar objects and this page says so: they
assign no mantissa. Assigning one is exact, and on the near-critical witness
it produces a growth law rather than an obstruction. Nothing below constructs
a divergent orbit; every mantissa statement quantifies over a hypothetical
positive realization of the word.

**The exact layer is cited, not new.** The mantissa hop law
`2^{g_j+d_{j+1}} m_{j+1} = 3^{d_j} m_j + (2^{g_j} - 1)`, its exact matching
condition `v_2(3^{d_j} m_j + 2^{g_j} - 1) = g_j + d_{j+1}`, and the
finite-prefix cylinder — the odd `m_0` realizing an `N`-hop word form exactly
one residue class modulo `2^{1 + H_N}`, `H_N = sum_{j<N}(g_j + d_{j+1})` — are
[[spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]'s
anchor-layer lifting fence, whose mechanism that page credits to
[[g2_divergence/b1/L10_parity_words_above_floor/_index|L10]](a′) and
[[models_computation/L115_bounded_excess_fragments/_index|L115]](i) at their
live tiers. The infinite-word limit — nested cylinders with `H_N >= 2N`,
hence one odd point `m_* in Z_2` per infinite word, realization equivalent to
`m_* in Z_{>0}` — is the classical parity-vector conjugacy the corpus holds
through the same rows. This section consumes those statements and adds
nothing at that layer. With `D_j` as above, `C_0 = 0`, and
`C_{j+1} = 3^{d_j} C_j + 2^{H_j}(2^{g_j} - 1)`, the unrolled form is

```
2^{H_N} m_N = 3^{D_N} m_0 + C_N.
```

**The growth law: exactly quadratic, and consistent.** At gap one the carry
telescopes into a rational series: with `S_N = sum_{k<N} 2^{H_k}/3^{D_{k+1}}`
one has `C_N/3^{D_N} = S_N`, hence the exact identities

```
m_N = (3^{D_N}/2^{H_N})(m_0 + S_N),      3^{D_N}/2^{H_N} = 2^{rho_N + d_0 - d_N}.
```

For the greedy witness (`d_0 = 2`, `g == 1`, `d_j in {1, 2}`) the band
`|rho_j - tau_j| < 1` proved above gives, for `N >= 74`,

```
(N+2)^2/2 < 3^{D_N}/2^{H_N} < 4(N+2)^2,
0 < 2^{H_k}/3^{D_{k+1}} < 1/[3(k+2)^2]      (k >= 74; the constant is exact:
                                             2^{-log_2 3} = 1/3),
0 < S_inf - S_N < 1/[3(N+1)],
```

so any positive realization satisfies, for `N >= 74`,

```
(m_0/2)(N+2)^2 < m_N < 4(m_0 + S_inf)(N+2)^2,
```

with `m_N/(3^{D_N}/2^{H_N}) -> m_0 + S_inf` at error below `1/[3(N+1)]`. The
forced growth is exactly quadratic — no contradiction at this layer. It is
consistent with the bank distinction above: `m_N -> infinity`, as
L579(iv)–(v) conditionally requires on a divergent gap-one tail, while
`u_N = 1/(3^{d_N} m_N) = O(N^{-2})` keeps the even-factor bank finite. And it
is orbit-honest: `x_{r_N} = 2^{d_N} m_N - 1 = Theta(N^2)` with block-interior
values a bounded fraction of their anchors, so a realization would be a
genuinely divergent positive orbit. The Archimedean read prices the word; it
does not exclude it.

**Sign site.** The `+1` enters twice: the completion
`x_{r_j} + 1 = 2^{d_j} m_j` (anchor depth is a commitment at the `-1`
center), and the positive Mersenne carry `2^{g_j} - 1` (at gap one the
constant `+1`, making the recursion `2^{1+d_{j+1}} m_{j+1} = 3^{d_j} m_j + 1`
itself Collatz-shaped). On the `3x - 1` twin the completion is `(x - 1)` and
the carry is `-(2^g - 1)`: the cylinder modulus is unchanged (the carry stays
odd), but the residue and the positivity law flip. The constant word
`d == 2, g == 1` exhibits the difference exactly: on the plus lane
`8m' = 9m + 1` has 2-adic seed `-1` and no positive realization; on the twin
`8m' = 9m - 1` has seed `+1`, realized by the `5 -> 7 -> 10 -> 5` cycle. No
law in this section is sign-blind.

**Two closures of the word class, both by filed mechanisms.** First, no
eventually periodic word survives at the mantissa layer: for a period block
with depth sum `D`, gap sum `G`, hop sum `H = G + D` and carry `C` (odd), the
period map `m -> (3^D m + C)/2^H` has the unique fixed point
`m† = C/(2^H - 3^D)`, a 2-adic integer (odd denominator), and
`v_2(m_{q+kp} - m†) = v_2(m_q - m†) - kH` forces any integer realization onto
`m_q = m†` exactly. The sign of `2^H - 3^D` decides: every period with
positive `rho`-drift — `(log_2 3 - 1)D > G` over the block, the constant word
among them — has `m† < 0` and is unrealizable outright. Below that drift,
`m† > 0`, but it need not be integral (the exact control
`8m'=3m+3` has fixed point `3/5`). A positive **integral** realization, if
one exists, is forced onto `m†` and is periodic, hence bounded. Thus no
eventually periodic corner word has a divergent positive realization. This is
[[g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]](a)'s sign
criterion (`d(W) = 2^E - 3^r` at `r = D`, `E = H`) in anchor coordinates;
[[g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]](c) is the
same forcing in parity-word coordinates. Within the corner grammar an
eventually periodic word is expanding (NT forces `rho_j -> infinity`), so
**the corner's live enemy set is aperiodic words only**. Second, the seed
layer carries margin the ledger layer does not: for the gap-one
depth-`{1, 2}` class (both witnesses above), the cylinder masses sum as

```
sum_w 2^{-H_N}         = 2 (3/8)^N,
sum_w 2^{-(d_0 + H_N)} = (3/4)(3/8)^N,
```

exactly. The elementary union bound for residue classes gives

```
#{odd seeds < M keeping N hops}
  <= M (3/4)(3/8)^N + 2^{N+1}.
```

Balancing the two terms gives
`O(M^{1/log_2(16/3)}) = O(M^{0.4141...})` seeds at
`N ~ log_2(M)/log_2(16/3)`. This derivation is self-contained; tier-0
[[wall/wallb/d4_d5/L205_terras_instrument/_index|L205]] is only the historical
instrument-class comparison and is not a proof edge. The ledger
threshold for the same corner sits at exactly `c = 1` with zero margin. A
measure-zero word class can still hold one realizing seed; these constants
exclude nothing alone — they locate the slack at the seed layer.

**The exact remaining obligation, and its computable floor.** In `Q_2` the
witness word's unique point is
`m_* = -S_inf = -sum_{k>=0} 2^{H_k}/3^{D_{k+1}}`, and realization is
precisely the statement that this point is a positive rational integer. Real
convergence of the same positive partial sums to `S_inf > 0` does not
identify the two completions' limits; the quadratic factor `3^{D_N}/2^{H_N}`
is exactly what balances them. Two instruments price the obligation:

- *Seed floor.* A positive realization lies in every cylinder, so
  `m_0 >= r_N` for every `N`, where `r_N` is the least positive
  representative of the length-`N` cylinder — computable and nondecreasing —
  and realization is **equivalent** to boundedness of `(r_N)`. The nested
  representatives satisfy
  `r_{N+1}=r_N+2^{H_N+1}t_N` with `t_N >= 0`: the floor is nondecreasing,
  but may stall; every nonzero jump is an integer multiple of the old
  modulus. Executed to
  `N = 6000` (`r_N` at full modulus length at every checkpoint): any
  positive-integer realization of the witness word has `m_0 >= r_6000`, a
  16,298-bit integer, so `m_0 >= 2^16297` and
  `x_{r_0} = 4 m_0 - 1 > 2^16298`. On genuine orbits the floor never exceeds
  the true mantissa and stabilises at it once the modulus passes it (the
  lemma's sharpness control). The exact mutation control
  `r_75=r_76=50549900000907449615000653288161807513069645792263573402069269217279`
  rules out any strict per-prefix-rise reading. Nothing here proves `(r_N)`
  unbounded, and nothing is claimed.

- *Endpoint coset, closed at finite depth by an identity.* With
  `b_N == C_N 2^{-H_N} (mod 3^{D_N})`, `0 <= b_N < 3^{D_N}`, every
  realization has `m_N == b_N (mod 3^{D_N})`, and once `m_N < 3^{D_N}` (true
  eventually, the growth being quadratic) `m_N = b_N` exactly — so
  `limsup_N b_N/N^2 = infinity` would exclude the word. That route is sound
  but quantifies over infinitely many indices, and **no finite truncation of
  it can fire**, by the **coset-floor identity**: every cylinder seed's
  endpoint `m_N(m_0) = (3^{D_N} m_0 + C_N)/2^{H_N}` is
  `== b_N (mod 3^{D_N})`, and successive cylinder seeds differ in endpoint by
  exactly `2 * 3^{D_N}`, so at most one seed — the least representative
  `r_N`, exactly when its endpoint is below `3^{D_N}` — is in the regime
  where the coset conclusion binds, and in that regime its endpoint IS
  `b_N`. The comparison is an identity on the one admissible candidate, for
  any word at any depth, with no observational hypothesis: the coset route's
  entire refutable content is the boundedness of `(r_N)` — the seed floor
  again. (Measured, the first index at which the coset condition can bite
  for a depth-`N_0` floor lands on `N_0` itself to within one index, at
  every checkpoint.) The demand the obligation reduces to — a
  multiplicatively defined least representative staying `O(N^2)` — has the
  small-least-representative shape of Mahler's Z-number and `floor((3/2)^n)`
  problems, where the individual direction is open and the direction a kill
  needs is the hard one. That reference-class reading is prose judgment, not
  a theorem; it prices the word-arithmetic escape rather than closing it.

**Design-law confirmation.** All of this is what
[[spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]'s
design law predicts: the H2 conjunct must be spent at the mantissa layer at
unbounded precision, never residue-locally. A full residue-local injection
priced in this route's own coordinates reproduces the lifting fence exactly
and stalls at the fence's named obligation. The corner's content demand is
unchanged: Archimedean/global integrality at unbounded precision, clearance
beyond L577's max-plus projection, or word-arithmetic rigidity.

**Scope.** No L393 clause is consumed. Nothing here empties the moved corner,
proves L528, or proves Collatz. The words remain grammar objects; every
mantissa statement is conditional on a hypothetical positive realization.

## Sign site and twin answer

The `+1` enters through the positive factors
`1+(2^g-1)/A`; positivity carries the plus-lane product/sum comparisons. On
the `3x-1` twin the factor is `1-(2^g-1)/A`, and the same one-line comparison
that gives L379's plus-lane bracket gives, on the twin,
`(2^g-1)/A < 1/(x'-1)`: with twin anchors `x' - 1 = (A+1-2^g)/2^g` it reduces
to `A > 2^{g+1} - 2^{2g} - 1`, whose right side is `<= 0` for `g >= 1`.
L379's row states its dagger promotions on the plus lane only; no twin
bracket is filed, and this one is derived here. A twin FLOOR is likewise
**not filed**: the import page boxes and warrants the plus-lane statement
only, and its verify leg R5 is a finite computational control whose verdict
is that the arithmetic sparsity theorem is sign-twin safe. Conditional on a
twin FLOOR obtainable by the same import route, the decrements are summable
after a finite prefix (a divergent integer orbit eventually exceeds every
fixed bound, else a bounded value repeats and the orbit is eventually
periodic), the signed tail product converges absolutely to a nonzero limit,
and the twin factorisation supplies the convergent-ledger direction; nothing
here asserts that twin import. The plus-lane bank-divergence equivalence does
not transport. L325's odd-clock package is cited only on the plus lane. The
moved-corner grammar is sign-blind and survives verbatim as a grammar, not as
an orbit.

## Aiming

FLOOR removes the divergent-ledger CARRY cell but does not empty the CARRY
face. The new enemy is the convergent-ledger corner above — and by the band
family, that corner reaches arbitrarily close to the convergence boundary:
the sieve buys no ledger-level margin for a successor to spend. Any further
kill must consume unbounded-precision mantissa/global-integrality content,
clearance structure beyond the L577 max-plus projection, or word-arithmetic
rigidity. L393(d)'s two-band residual targets the divergent-series cell and
has no direct purchase on this moved corner. The mantissa-layer section above
is the residue-local version of the first content priced to its fence: the
periodic sub-case is closed, the seed floor is effective, and the surviving
obligation is exactly the integrality of one 2-adic point per aperiodic word.

The tier-0
[[spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index|the
dual-completion demand-law lead]] records a candidate affine-square
equivalence between the conductor and endpoint coordinates, conditional on
this page's explicit growth band. It is not a held proof edge. This page's own
cylinder equivalence already identifies its exact target as unboundedness of
the least seed representatives; conditionally on the dual page, the conductor
coordinate loses no information and a further coordinate change buys nothing.

The tier-0
[[spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]:
records candidate exact digit extraction and a lift-correct L568 interface,
with a branch criterion phrased as a bounded-modulus congruence demand on the
endpoint coset points `b_N` (mod 8 on the corner; a mod-2 sufficient form).
Those external conclusions are not consumed here. The adaptive floor remains
open; the only unconditional target on this page is its own cylinder
unboundedness statement.
