---
name: spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual
desc: |
  The E-steady residual as an exact return system, with its obstruction
  record and instrument fences. The steady-drift automaton kill (P5): no
  positive z-orbit keeps d_j = v2(z_j) in {2,3} under
  z -> ((3/2)^d z + 1)/2 forever; block identity 3^d u + 1 = 2^{d'+1} u'
  with eight exact CRT residue classes; the cylinder-lift criterion
  (realizer iff lifts eventually zero) and the Phi-equivalence (kill iff
  Phi_j -> infinity on every binary code) at L647's tier-0
  hypotheses-bank standing. The uniform-waiting-time lock is false: the
  steering family 2^J,3 with J = 2^{3r-1}-1 buys r free depth-two zero
  lifts, governed by the exact law run = floor(v2(z+4)/3); the level-K
  census prices the true worst case Theta(K), killing o(K)-horizon
  instruments. The constant-depth run calculus reformulates the kill as
  an infinite alternating 2-adic valuation chain. Fences: the 3-adic
  finite-memory lemma, the two-observable pricing, the computed
  measure/dimension null. All candidate/tier 0; prior-art reading owed.
tags: []
sources: []
status: open
created: 2026-08-01T01:50:00Z
updated: 2026-08-01T02:07:55Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/steady_drift_return_residual/evidence/_index|evidence/]]: Exact stdlib-only drivers for the steady-drift return system, the
zero-run laws and the instrument fences, each taking its output-report
path as an argument; main.py is the exit-determining green gate. It
runs all five drivers with pinned arguments, sends every JSON report to
a fresh temporary directory outside evidence/ (nothing writes into
evidence/ at run time), and exits 0 iff every driver exits 0 and prints
its verdict line. p5_steady_drift_return.py: the 18-block cylinder
tree, seeds through 2^20, residue tables, two mutations.
p5_zero_run_counterfamily.py: the steering counterfamily r <= 64, full
integers through r = 6, finite-horizon universality, one mutation.
nw_zero_run_law.py: the zero-run law, the steering family J = 1..399,
the level-K census through 18. nw_run_calculus.py: the unified run and
run-exit laws, periodic fixed points. r10_triadic_memory.py: the
3-adic finite-memory lemma with 400/400 mutation control.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: the return-system
derivation, the residue tables, the cylinder-lift criterion, the
Φ-equivalence, the uniform-waiting-time obstruction, the zero-run LAW and
COROLLARY, the UNIFIED RUN LAW, RUN-EXIT LAW, REFORMULATION, UPPER BOUND,
and the 3-adic finite-memory LEMMA are *candidate proofs awaiting
adversarial audit* (own chain). The CENSUS tables and the driver tallies
are *computational evidence* at exactly their stated finite ranges. The
enemy-set-size ratio against the exhausted census is a *calibration
heuristic*. No clause is asserted at any verification tier and none is
promoted by its author.

**Dependency disclosure, stated at the standing actually consumed.** The
Φ-equivalence consumes L647's storage identity A1
(`Φ_j = n_min(j) + Γ_j`) and nesting mechanisms (a)/(b) — labelled tier-0
candidate **inside that row's own hypotheses bank** — at that standing,
never at the row's ledger tier; the realizer-side implication also uses
L647's finite-bank/B1 side at its recorded tier-0 standing. The kill half
of any deficit statement quoted here consumes the bridge package
(`band_deficit_partition`'s TRANSFER and THEOREMs, and through them the
bridge's N1/R2) at tier-0. L527/L528 are used only for their statements as
pinned in `math/lemmas.md`. No clause here implies L528 or the Collatz
conjecture.

**Fence.** Every statement is about depth words in `{2,3}^ℕ`, their
cylinders, least representatives and lift streams, or about explicitly
computed integers. No member of the family is asserted to have a
positive-integer realizer — asserting one would be asserting an L528
counterexample — and no L528 conclusion is drawn. Cylinder-cardinality
counting is never used as a kill (`break_ledger_rate`'s pre-kill, computed
exactly in the ENEMY-SET SIZE block below), and a class-wide
virtual-height estimate is never invoked (`reanchor_realizer_pinch`,
LEMMA R): both stay pre-killed.

## 1. The residual statement and the exact return system

For a positive integer `z` put `d(z) = v₂(z)` and define the partial map
`F(z) = (3^{d(z)}(z/2^{d(z)}) + 1)/2`; the numerator is even because
`z/2^d` is odd. The **steady-drift automaton kill** (P5 throughout this
page) is:

> There is no `z₀ ∈ ℤ_{>0}` for which the forward sequence
> `z_{j+1} = F(z_j)` is defined with `d_j := v₂(z_j) ∈ {2,3}` for every
> `j ≥ 0`.

Equivalently, no positive integer's `z`-orbit satisfies

    z_{j+1} = ((3/2)^{d_j} z_j + 1)/2 ,   d_j = v₂(z_j) ∈ {2,3}      (P5.1)

forever. This is a claim statement/pose, not a proved exclusion.

**Exact derivation from the shortcut orbit.** Put `x = z − 1`. If `x` is
odd and `d = v₂(x+1)`, then during each of the next `d` odd shortcut steps
`x + 1 ↦ (3/2)(x+1)`. After exactly `d` such steps the new `z` is odd and
the corresponding `x` is even. One even shortcut step sends
`z ↦ (z+1)/2`. Their composition is (P5.1). If its output has depth two or
three, then the new `x = z − 1` is odd, so the intervening zero-run has
length exactly one. Thus every infinite P5 path realizes the parity word

    W_d = 1^{d_0} 0 1^{d_1} 0 1^{d_2} 0 ⋯ ,   d_j ∈ {2,3} ,          (P5.2)

and conversely a positive realization of (P5.2) obeys (P5.1). There are no
spurious paths and no lost quantifiers.

The sign-site is literal. The even step contributes the `+1` in `(z+1)/2`;
changing it to `−1` changes the next integer. At `z = 40`, depth three,
the plus orbit gives `z' = 68`, whereas the sign-flipped recurrence gives
`67`. Every hypothetical path diverges, since
`z_{j+1} = (3^{d_j}/2^{d_j+1}) z_j + 1/2 ≥ (9/8) z_j + 1/2`. Every word
(P5.2) is a bounded-run corner word in the L528 shape at `V = 3` and lies
on the E-steady face: it is exactly the `(2+ε_j, 1)` family of
`band_deficit_partition`'s witness table.

**Mantissa return system and the fixed-modulus face.** Write
`z_j = 2^{d_j} u_j` with `u_j` odd. Equation (P5.1) is exactly

    3^{d_j} u_j + 1 = 2^{d_{j+1}+1} u_{j+1} ,                        (P5.3)

or

    v₂(1 + 3^{d_j} u_j) = d_{j+1} + 1 ∈ {3,4} .                      (P5.4)

The one-step 2-adic demand is therefore exact and finite:

| transition | condition on `u_j` |
|---|---|
| `2 → 2` | `u_j ≡ 15 (mod 16)` |
| `2 → 3` | `u_j ≡ 23 (mod 32)` |
| `3 → 2` | `u_j ≡ 5 (mod 16)` |
| `3 → 3` | `u_j ≡ 29 (mod 32)` |

Once the current state is itself a return image, reducing the preceding
equation modulo three gives `u_j ≡ 2 (mod 3)` at depth two and
`u_j ≡ 1 (mod 3)` at depth three. CRT sharpens the table to

| transition | joint class |
|---|---|
| `2 → 2` | `u_j ≡ 47 (mod 48)` |
| `2 → 3` | `u_j ≡ 23 (mod 96)` |
| `3 → 2` | `u_j ≡ 37 (mod 48)` |
| `3 → 3` | `u_j ≡ 61 (mod 96)` |

There is also an automatically spent output constraint

    u_{j+1} ≡ 2^{−(d_{j+1}+1)}  (mod 3^{d_j}) ,                      (P5.5)

obtained by reducing (P5.3) modulo `3^{d_j}`. These are sign-sensitive
mantissa data, not deficit sign.

The mod-8 face converges exactly with the depth-two return system of
`gap_a_mod8_branch_criterion`: `u_j ≡ −3^{−d_j} (mod 8)`, namely class `7`
at depth two and class `5` at depth three. That route then asks for an odd
valuation at least three and retains arbitrarily deep reset valuations. P5
is the bounded-depth sibling: valuation five or more is an immediate exit,
so only exact valuations three and four survive. The shared fresh carrier
is `v₂(1 + 3^r u)`; the quantifiers differ.

**Exact equivalence with the `Φ` obligation (conditional standing).** For
each depth code `d`, let `W_d` be (P5.2). The tier-0 A1 and
mechanism-(a)/(b) content recorded inside L647 gives, on this corner
family,

    W_d has a positive integer realizer  ⟺  Φ_j(W_d) is bounded.     (P5.6)

The implication from a realizer also uses L647's finite-bank/B1 side at
its recorded tier-0 standing. Since `Φ_j` is strictly increasing,
unboundedness means convergence to positive infinity. Combining the
no-spurious-path derivation with (P5.6) gives the exact conditional
equivalence

    steady-drift automaton kill
      ⟺  ∀ε ∈ {0,1}^ℕ :  Φ_j(W_ε) → ∞ .                              (P5.7)

This is an equivalent formulation, not a reduction, and inherits the
tier-0 standing of the A1/mechanism carrier (carrier-standing note, §6).

**Cylinder-lift criterion (first non-archimedean instrument).** The first
construction step can be made without probability. For a finite depth
prefix of `J` complete blocks, let `N_J = Σ_{i<J}(d_i + 1)` and let `n_J`
be the least positive integer in its parity cylinder modulo `2^{N_J}`.
Cylinder nesting gives a unique integer `τ_J ≥ 0` with

    n_{J+1} = n_J + τ_J 2^{N_J} ,   0 ≤ τ_J < 2^{d_J+1} .            (P5.8)

This is L647's **plain** `n_min` endpoint convention, not the route's
augmented minimum: appending `1^d 0` to the letter-stepped carry changes
it by `c' = 3^d c + 2^N(3^d − 2^d)` and changes the clock by `d + 1`,
exactly L647's block carry and completed-prefix modulus. Thus no
terminal-lookahead bit is being silently added. This lift is an
unbounded-germ sign reader: the residue is computed from the literal plus
carry; flipping the deposit changes it. It also answers the ghost —
without integer cylinders there is no `n_J` or `τ_J` stream.

There is an elementary exact criterion:

    W_d has a positive integer realizer
      ⟺  n_J is eventually constant
      ⟺  τ_J = 0 eventually.                                         (P5.9)

Indeed a fixed realizer `n` becomes the least representative once
`2^{N_J} > n`; conversely an eventually constant nested representative
belongs to every cylinder. On P5 words the carry increment series is
summable, so A1 `Φ_J = n_J + Γ_J` also yields

    Φ_J → ∞  ⟺  n_J → ∞  ⟺  τ_J ≠ 0 infinitely often.               (P5.10)

This is the precise contact with `psi_shift_escape_display`'s zero-shift
language. Equality of that route's DICT-normalized `t_j` with the present
raw cylinder lift requires an explicit coordinate weld and is not silently
asserted here; (P5.8)–(P5.10) stand independently.

**Why counting still fails.** At one step, exact valuation three has
density `1/8` in odd mantissas and exact valuation four density `1/16`,
suggesting the familiar `3/16` factor. But successive events pull back to
nested digits of one cylinder. They are not independent charges on a fixed
seed. This is the same structural obstruction recorded by
`event_stream_reload_floor`: reload phases live in deficit digits above
the current cylinder window, while adjacent events can reuse or reset
supply coordinates. Therefore `X·(3/16)^J` is a heuristic count, not a
pointwise exclusion. The lift stream (P5.8), rather than branch
cardinality, is the data a successful instrument must control.

**Wall tests.** *Twin:* replacing `+1` by `−1` changes every residue
table. No plus-lane conclusion transports; the twin cycle is not attacked.
*Ghost:* (P5.8) requires exact positive integer cylinders and the literal
affine carry, absent on L34. *Creature:* P5's block multipliers are all
greater than one, so any path is divergent. Periodic depth codes are
already ruled out on the plus lane by L260's sign law, but that fact is
not extrapolated to the aperiodic bulk.

## 2. The uniform-waiting-time obstruction record

**Uniform-waiting-time obstruction (tier-0 candidate).** The natural local
claim that every admissible prefix sees a nonzero least-cylinder lift
within some fixed number of blocks is false. For every `r ≥ 1`, put
`J = 2^{3r−1} − 1`. The prefix of `J` depth-two blocks followed by one
depth-three block has least representative `12·8^J − 5` and terminal
`z = (9^{J+2} − 25)/4 ≡ −4 (mod 8^r)`. Since the depth-two return
satisfies `A₂(x) + 5 = (9/8)(x + 5)`, its next `r` depth-two extensions
all retain the same least representative. Thus their raw cylinder lifts
are zero. The witness depends on `r`, so this supplies no infinite P5 path
and does not weaken the exact target `n_J → ∞` along each fixed infinite
code. It instead forbids uniform-prefix waiting-time instruments and
forces the surviving arm to use germ-dependent or asymptotic lift growth.
The plain-lift/DICT weld is still owed before transporting this
obstruction to a differently normalized shift coordinate.

More strongly, every finite depth word in `{2,3}^s` is a zero-lift
continuation after some such steering prefix. If `z_* mod 2^N` is its
finite cylinder, solve `9^{J+2} ≡ 25 + 4z_* (mod 2^{N+2})`: the target is
`1 mod 8`, and powers of 9 exhaust that group. Thus no fixed finite
horizon can force a nonzero raw lift, even after conditioning on all
future depth labels in that horizon; the needed instrument is genuinely
unbounded-horizon or retains steering-prefix history. This does not claim
that arbitrary nonzero lift-digit patterns are realizable.

Two sharpenings, whose statements and proofs are §§3–4 below: (i) the
zero-run length obeys the exact law `run = ⌊v₂(z + 4)/3⌋`, with the
optimality corollary that `J = 2^{3r−1} − 1` is exactly the least `J` of
its shape achieving run `r` — the steering family is optimal in its own
shape, and `J + 1` odd gives run **zero**; (ii) the level-`K` census shows
the true worst case is **linear** in `K`, so instruments with `o(K)`
waiting horizons are dead against explicit finite witnesses, not merely
unproven.

This record's exact logical role is a disproof of one sufficient local
lemma and a route-pruning result; it is not filed as a P5 exclusion.

## 3. The depth-two zero-run law

Conventions as in the residual statement: `z = x + 1`; a gap-one block of
depth `d` is `z ↦ ((3/2)^d z + 1)/2` with `d = v₂(z)`; a P5 prefix is an
admissible finite depth word in `{2,3}`; `n_P` is the least positive
representative of its cylinder and a **zero lift** is an extension with
`n_{J+1} = n_J`.

**LAW (candidate proof, tier 0).** Let `z` be the terminal of an admissible
P5 prefix. The number of consecutive depth-two zero-lift extensions is exactly

    max( 0, ⌊ v₂(z + 4) / 3 ⌋ ).

*Proof.* `−4` is the unique fixed point of the depth-two block map
`z ↦ (9z + 4)/8`, so `z_i + 4 = (9/8)^i (z_0 + 4)` and
`v₂(z_i + 4) = v₂(z_0 + 4) − 3i`. Depth-two admissibility at step `i` is
`v₂(z_i) = 2`, i.e. `z_i ≡ 4 (mod 8)`, i.e. `v₂(z_i + 4) ≥ 3`. The run
therefore lasts exactly `⌊v₂(z_0+4)/3⌋` blocks. Each is a zero lift: the same
integer realizes the longer cylinder and lies below the previous modulus, so
it remains the least positive representative. ∎

**COROLLARY (the steering family is exactly optimal in its shape).** For the
prefix `2^J,3` the terminal is `z = (9^{J+2} − 25)/4`, so
`z + 4 = 9(9^{J+1} − 1)/4` and, by LTE (`v₂(9^m − 1) = 3 + v₂(m)`),

    v₂(z + 4) = 1 + v₂(J+1),      zero-run = ⌊ (1 + v₂(J+1)) / 3 ⌋  exactly.

Hence the run is `≥ r` iff `v₂(J+1) ≥ 3r − 1`; the least such `J` is
`2^{3r−1} − 1`; and `J+1` odd gives run **zero**. The uniform-waiting-time
obstruction's family is therefore exactly extremal for its own shape, and its
price `r = (log₂K + 1)/3` at `K = 2^{3r−1}` is the best that shape can give —
it is not a weak instance of a stronger construction of the same kind.

**CENSUS (computational evidence, exact, finite scope).** Maximizing
`v₂(z_P + 4)` over the `2^K` level-`K` least representatives, the cylinder
tree exhausted to `K = 18`:

| `K` | cylinders | `max v₂(z+4)` | depth-two zero-run | `K` the `2^J,3` shape needs | witness least `x` |
|---|---|---|---|---|---|
| 9 | 512 | 12 | 4 | 2048 | 6375039719 |
| 12 | 4096 | 12 | 4 | 2048 | 4046211570855 |
| 14 | 16384 | 12 | 4 | 2048 | 45773603864571 |
| 15 | 32768 | 17 | 5 | 16384 | 3942414969566299 |
| 17 | 131072 | 18 | 6 | 131072 | 222026230356426747 |
| 18 | 262144 | 18 | 6 | 131072 | 13218600177920922203 |

The observed slope is `max v₂(z_P + 4) ≈ K`, i.e. a worst-case zero-run
**linear** in the prefix length (`≈ K/3`), against the `(log₂K + 1)/3` the
steering shape proves. **Consequence for instrument design: any P5 instrument
whose waiting horizon is `o(K)` is already dead against explicit finite
witnesses, not merely unproven.** The linear rate itself is computational
evidence at `K ≤ 18` and a random-terminal heuristic beyond it — not a
theorem.

**STRUCTURAL COROLLARY (why the extremal deep survivors are small).** The
smallest 18-block least representative, `x = 45,773,603,864,571`, is the same
integer as the `K = 14` maximal-`v₂` witness: its 14-block terminal has
`v₂(z+4) = 12`, so the LAW hands it four further blocks free. The extremal
(smallest) deep cylinder representatives are exactly those whose terminal is
2-adically closest to the depth-two fixed point `−4`; this is a construction
principle for deep survivors, not a numerical accident.

**Wall pricing.** *Twin:* the fixed point `−4` is produced by the `+1`
deposit in `z ↦ (z+1)/2`; on the minus lane the depth-two map is
`z ↦ (9z − 4)/8` with fixed point `+4` and the valuation bookkeeping changes
sign — nothing transports. *Ghost:* the law consumes exact integer cylinders
and literal least representatives, which L34 does not possess. *Creature:*
every P5 block multiplier is `≥ 9/8`, so no member is a cycle; periodic depth
codes are separately excluded by L260 and nothing here is extrapolated from
them.

**Evidence.** `nw_zero_run_law.py` (stdlib only, exact integers, output path
as an argument): the law checked against literal iteration on 49,999 terminals
`z ≡ 0 (mod 4)` below 200,000 with **0 mismatches**; the steering family's
predicted-vs-literal run for `J = 1..399` with all matches and the least `J`
per run reproduced as 3, 31, 255; the level-`K` census above.

    python3 nw_zero_run_law.py --kmax 18 --output nw_zero_run_law.json

## 4. The constant-depth run calculus (same standing)

**UNIFIED RUN LAW (candidate proof, tier 0).** For depth `d` the gap-one block
map is `A_d(z) = (3^d z + 2^d)/2^{d+1}`, with unique fixed point
`z*_d = 2^d/(2^{d+1} − 3^d)`. With

    w_d(z) = (2^{d+1} − 3^d)·z − 2^d ,

`A_d` multiplies `w_d` by `3^d/2^{d+1}`, so `v₂(w_d)` drops by exactly `d+1`
per block; depth-`d` admissibility is `v₂(w_d(z)) ≥ d+1`, hence

    #{consecutive depth-d blocks from z} = ⌊ v₂(w_d(z)) / (d+1) ⌋ .

`d=1`: `w = z − 2`, run `⌊v₂(z−2)/2⌋`. `d=2`: `w = −(z+4)`, run
`⌊v₂(z+4)/3⌋`. `d=3`: `w = −(11z+8)`, run `⌊v₂(11z+8)/4⌋`. The law is not
alphabet-specific and applies to the corner grammar's depth-{1,2} runs as
written.

**RUN-EXIT LAW (candidate proof, tier 0).** Write `v₂(w_d(z)) = (d+1)r + e`,
`0 ≤ e ≤ d`. Then the run has length `r` and the exit terminal satisfies
`v₂(w_d(z_r)) = e`, so:

- after a maximal **depth-two** run the orbit stays in `{2,3}` only if
  `v₂(z+4) ≡ 2 (mod 3)`, and then only if the exit depth is exactly 3
  (`e = 0` exits odd, `e = 1` exits at depth 1, `e = 2` exits at depth `≥ 3`);
- after a maximal **depth-three** run the orbit stays in `{2,3}` iff
  `v₂(11z+8) ≡ 2 (mod 4)`, and then the next depth is **exactly 2**,
  deterministically (`e = 3` exits at depth `≥ 4`, outside the alphabet).

**REFORMULATION.** Every constant-depth run of a positive integer is finite
(an infinite run forces `z = z*_d < 0`), so a surviving code is
`2^{r_1}3^{s_1}2^{r_2}3^{s_2}⋯` with the run lengths *read off* by alternating
valuations. Hence: **the steady-drift kill is equivalent to — no positive
integer satisfies the infinite alternating chain `v₂(z+4) ≡ 2 (mod 3)` with
exit depth 3 at every depth-two run start and `v₂(11z+8) ≡ 2 (mod 4)` at every
depth-three run start.** Non-archimedean throughout, and each condition reads a
fresh window of `z`'s 2-adic expansion — the unbounded-scale sign/mantissa data
L321's separator demands. A reformulation, not a reduction.

**Soundness check, not a new result.** The same fixed-point argument shows no
positive integer follows an eventually periodic admissible code: the periodic
composite `z ↦ Az + B` has `|A|₂ = 2^{N_P} > 1`, so `|z_{k+mP} − z*|₂ → ∞`
unless `z_k = z* = B/(1−A) < 0`, impossible for a positive integer. **L260
(tier 2) already owns this exclusion**; it is recorded here only as evidence
the calculus is sound.

**Evidence.** `nw_run_calculus.py` (stdlib only, exact integers): the unified
law against literal iteration on 49,999 depth-two terminals, 24,999 depth-three
terminals and 8,000 random `z` of 20–400 bits — **0 mismatches**; the exit
table matching the run-exit law cell for cell on 75,000 samples; the six
periodic fixed points computed exactly and all negative.

    python3 nw_run_calculus.py --samples 200000 --output nw_run_calculus.json

**UPPER BOUND (candidate proof, tier 0).** After a `K`-block prefix with least
representative `n` and terminal `z_K`, the depth-two zero-lift run is at most
`log₂(z_K+4)/3`, because `2^{v₂(z_K+4)} ≤ z_K + 4`. Since `z_0 = n+1 ≤ 2^{N_K}`
gives `A_K z_0 ≤ 3^{D_K}` and the carry `C_K` is dominated by its first term
(successive ratios `(1/2)(3/2)^d ≥ 9/8`), `z_K = O(3^{D_K})`, so the run is
`≤ (D_K log₂3)/3 + O(1) ≤ 1.585K + O(1)` (and `≤ 1.057K + O(1)` on all-depth-two
codes). **With the census lower bound this prices the wait as `Θ(K)`: any
instrument with an `o(K)` horizon is dead against explicit witnesses, and no
witness family of this kind can force a horizon above `1.585K`.**

**ENEMY-SET SIZE (computed).** The `J`-block admissible set in `ℤ₂` has Haar
measure exactly `(3/16)^J`; the infinite enemy set is self-similar with
contraction ratios `2^{-3}, 2^{-4}` and Hausdorff dimension
`s₀ = −log₂ t₀ = 0.2877607870840288…`, `t₀³ + t₀⁴ = 1`. A null,
dimension-0.288 closed subset of `ℤ₂` can contain positive integers and the
integers are dense, so **no measure- or dimension-based instrument separates
the P5 enemy** — `break_ledger_rate`'s pre-kill, in this coordinate, with a
number attached. Calibration it does buy, matching the exhausted census within
a factor `[0.56, 3.8]` for `J ≤ 18`: the smallest positive integer surviving
`J` blocks grows like `(16/3)^J` (at `J = 18`, predicted `1.22e13` against the
observed `45,773,603,864,571`).

## 5. Instrument fences: the 3-adic finite-memory fence and the two-observable pricing

**LEMMA (candidate proof, tier 0).** Let `z_0, z_1, …` follow unit-gap
blocks `A_d(z) = (3^d z + 2^d)/2^{d+1}` with all depths `d_j ≥ 2` (the
steady-drift family `d_j ∈ {2,3}` included). Unrolling gives
`2^{N_j} z_j = 3^{D_j} z_0 + B_j` with `B_j = Σ_{i<j} 3^{D_j−D_{i+1}} 2^{p_i}`,
`p_i = N_i + d_i`. For every `m ≥ 1`, once `D_j ≥ m`,

    z_j ≡ Σ_{i : D_j − D_{i+1} < m} 3^{D_j − D_{i+1}} · 2^{−1 − (N_j − N_{i+1})}   (mod 3^m),

and every exponent on the right depends only on the depths
`d_{i+1}, …, d_{j−1}` of the participating suffix. Hence `z_j mod 3^m` is a
function of the minimal depth-word suffix of depth-sum `≥ m` alone — at most
the last `⌈m/2⌉` blocks — independent of the seed.

*Proof.* Mod `3^m` the seed term `3^{D_j} z_0` dies once `D_j ≥ m`, and a
deposit with `D_j − D_{i+1} ≥ m` dies the same way. For a surviving term,
`p_i − N_j = d_i − Σ_{k=i}^{j−1}(d_k+1) = −1 − (N_j − N_{i+1})`, so its
2-power is `2^{−1−(N_j−N_{i+1})}` — determined by the suffix beyond `i`,
as is `D_j − D_{i+1}`. Since all `d ≥ 2`, the surviving window has at most
`⌈m/2⌉` blocks. ∎

**Reading.** The two completions read the depth word in opposite
directions: `z_j mod 2^n` is the NEXT `≈ n/3.5` blocks (the cylinder
bijection — future-reading), while `z_j mod 3^m` is the LAST `≤ ⌈m/2⌉`
blocks (this lemma — past-reading). Neither retains the seed.

**CONSEQUENCE (instrument fence).** Any instrument whose seed input is
`z_j mod 3^m` at fixed `m` (or `z_j mod 2^a 3^m` at fixed levels, `j` deep
enough) is a word function; admissible words all have nonempty cylinders,
so no word function forces a nonzero cylinder lift or excludes a seed.
Fourth wall on the pricing board, beside: deficit-sign instruments
(the RULING), fixed-2-adic-horizon instruments (the steering-density
obstruction), and measure/dimension counting (the computed null/0.288
record).

**The two-observable synthesis (pricing, tier 0).** Along a realized
steady-drift orbit the seed survives in exactly two observables:

1. the **unbounded-scale 2-adic window** — the future-reading valuations
   `v₂(z_j + 4)`, `v₂(11 z_j + 8)` at run starts, whose scale grows with
   the run lengths being tested; and
2. the **conserved Archimedean offset** — by the exact block ledger
   (Lemma E0 form: `z_{N_j} = (n+1)·2^{ρ_j}·P_j` with `P_j ∈ [1, e²]`),
   the quantity `log₂ z_j − ρ_j = log₂(n+1) + O(1)` is conserved up to a
   bounded factor: it is the only coordinate carrying the seed at every
   scale forever.

Positivity couples them through the single inequality
`v₂(z+4) ≤ log₂(z+4)` — which is exactly the window-excess theorem
(`3r ≤ ρ_j + log₂(n+1) + O(1)`), and is never tested by bounded-run
codes. A successful instrument on the bounded-run face must therefore
extract MORE than the valuation from observable (1) — i.e. genuinely read
mantissa/digit structure of `z_j` against its size (the L321 separator's
coin), or retain prefix history. This sharpens "germ-dependent or
history-retaining" to: **couple the future-reading 2-adic window to the
conserved offset more finely than through the positivity inequality.**

**Wall pricing.** *Twin:* the lemma itself is sign-blind (the unrolled `B_j`
changes constants on the minus lane but the memory structure is identical);
the fence is therefore twin-safe to state — it prices instruments, not
orbits. *Ghost:* L34 has no integer cylinders, and the fence consumes only
word data — it says nothing a ghost could violate. *Creature:* no periodic
input is used; the fence applies to the aperiodic bulk and says so.

**Evidence.** `r10_triadic_memory.py` (stdlib, exact integers): 400 random
depth-24 words × moduli `3^1..3^8`, four 2-adic seed lifts each — residues
agree across seeds in all 3,600 checks; suffix-window invariance across
different words agreeing on the window (400/400); mutation control
(flipping the last depth inside the window) moves the residue 400/400.

    python3 r10_triadic_memory.py --words 400 --length 24 --mmax 8 --output r10_triadic_memory.json

## 6. Carrier standing of the Φ-equivalence

The equivalence (P5.6)–(P5.7) is stated at L647's A1/mechanism-(a)/(b)
tier-0 hypotheses-bank standing. A self-contained discharge exists
off-branch: the root front's `confinement_digit_ledger` lead on this
shell's ladder (THEOREM D) proves A1 and the B1 pinch unconditionally on
every unit-gap word with all depths `≥ 2` — this family included — via
`Φ_j = R_{N_j} + S_{N_j}` with `0 < S < 5`, `R_{N_j} ≤ 2^{N_j} − 5`; its
I.3 digit packets are exactly this page's cylinder lifts, and its I.5
finite-support criterion is the lift criterion in seed-digit form. Until
that lead's page is present in this tree, this reference is plain text, to
be upgraded to a wiki link when it lands; at that landing the equivalence
is to be re-stated unconditionally, at the lead's own tier-0 candidate
standing.

## 7. Prior-art debt

The ingredients here are classical and must be cited as such: the
parity-vector/cylinder bijection (Everett; Terras; named by Lagarias), the
2-adic shift conjugacy (Bernstein–Lagarias 1996, Canad. J. Math. 48,
1154–1169), and the subgroup fact that `9` generates `1 + 8ℤ₂` (textbook).
The composite — no uniform, no `o(log K)`, and now no `o(K)`
prefix-length-dependent waiting-time bound on the depth-{2,3}
sub-automaton — is unpublished **on present evidence only**; the owed
reading (Bernstein–Lagarias, Wirsching, Applegate–Lagarias, Rozier) binds
before any novelty language. This page states facts and claims no novelty
until that reading is paid.
