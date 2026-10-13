---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual
desc: |
  P5 on unit-gap depth-{2,3} germs: return system, lift criterion,
  scoped walls and conserved-offset window. Candidate proofs exclude
  quadratic-progression pair-balanced germs and sufficiently strong
  PB4 windows. Coprime exact-SP pairs can fail real separation at
  unbounded indices; modular witnesses exist at unbounded levels but
  need height control. P5 and rung (ii) remain open. All results tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T01:50:00Z
updated: 2026-10-07T20:29:39Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/evidence/_index|evidence/]]: Fifteen exact stdlib drivers cover the return system, zero-run
laws, instrument walls, two-shell weld, Theorem W, PB4, modular
selection and coprime separation. main.py runs pinned arguments
with reports outside evidence/ and requires every exit code and
verdict. Computational scopes are finite; proofs are on the leads.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: the return-system
derivation, the residue tables, the cylinder-lift criterion, the
Φ-equivalence, the uniform-waiting-time obstruction, the zero-run LAW and
COROLLARY, the UNIFIED RUN LAW, RUN-EXIT LAW, the SWITCH RENEWAL LAW
with its continuation gates (corollaries of the run laws, at their
standing), REFORMULATION, UPPER BOUND,
the 3-adic finite-memory LEMMA, the fifth and sixth walls with the
decoder and the coherent-tower lemma, the two-shell weld (W1)–(W4), and
Lemmas S/T/T′ with THEOREM W, Lemma TQ with THEOREM QP and its
collision placement and Lemma SP (§7b), Proposition TP with Corollary
TW (§7c), and the normalization, conditional criterion SR and real-place
factor construction (§7d), are
*candidate proofs awaiting adversarial audit* (own chain). The CENSUS tables and the driver tallies are
*computational evidence* at exactly their stated finite ranges. The
enemy-set-size ratio against the exhausted census is a *calibration
heuristic*. No clause is asserted at any verification tier and none is
promoted by its author.

**Dependency disclosure, stated at the standing actually consumed.** The
Φ-equivalence consumes L647's storage identity A1
(`Φ_j = n_min(j) + Γ_j`) and nesting mechanisms (a)/(b) — labeled tier-0
candidate **inside that row's own hypotheses bank** — at that standing,
never at the row's ledger tier; the realizer-side implication also uses
L647's finite-bank/B1 side at its recorded tier-0 standing. The kill half
of any deficit statement quoted here consumes the bridge package
(`band_deficit_partition`'s TRANSFER and THEOREMs, and through them the
bridge's N1/R2) at tier-0. L527/L528 are used only for their statements as
pinned in `wiki/lemmas.md`. The two-shell weld (§6) consumes L647's
finite-bank standing exactly as already disclosed and reads
`confinement_digit_ledger`'s THEOREM D `(e)`-form informs-only, at that
lead's own tier-0 candidate standing — no tier here rides on it. Theorem
W and Lemmas S/T (§7) consume only the block recursion (P5.3); Lemma T′
additionally uses the weld's (a)⟺(b) at its own candidate rung. Lemma TQ
and THEOREM QP (§7b) consume the carry lead's THEOREM U at its tier-0
candidate standing — load-bearing, not informs-only — together with the
confinement lead's I.5/(0.1); their published confirmation
(Väänänen–Wallisser 1991, carded at
[[../library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]],
claims checked there for Theorem 1) is recorded as prior art at the standing the
L527-side ramp lead records for it. The all-QP collision placement
additionally consumes collision-face PB3 at its tier-0 candidate standing.
TP and TW consume section 7b plus the literal block ledger. PH is an
elementary sufficient criterion; SP constructs small-height approximants
for every source word but leaves value-nonvanishing open. No clause here implies L528 or the Collatz conjecture.

**Fence.** Every statement is about depth words in `{2,3}^ℕ`, their
cylinders, least representatives and lift streams, or about explicitly
computed integers. No member of the family is asserted to have a
positive-integer realizer — asserting one would be asserting an L528
counterexample — and no L528 conclusion is drawn. Cylinder-cardinality
counting is never used as a kill (`break_ledger_rate`'s pre-kill, computed
exactly in the ENEMY-SET SIZE block below), and a class-wide
virtual-height estimate is never invoked (`reanchor_realizer_pinch`,
LEMMA R): both stay pre-killed. Naive multi-context multiplication is
pre-killed with them: multiplying a shared-future 2-power divisibility
`2^F | z_t − z_s` against a shared-past 3-power divisibility multiplies
the Archimedean height in tandem with the divisor, pigeonhole return
times on radius-`R` contexts are exponentially on the wrong side of the
comparison — and, more exactly, there is no second prime channel to
combine at all: on this family the 3-adic past datum IS the 2-adic past
datum (the collapse identity on `collision_face_ceiling`, seventh wall,
§5), so the naive product is one channel multiplied by itself, not a
balanced coupling a sharper constant could rescue. A successful
extension needs an algebraic object whose divisibility multiplies across
*different* contexts while its Archimedean height does not multiply in
tandem.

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
tier-0 standing of the A1/mechanism carrier (carrier-standing note, §8).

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
shape, and `J + 1` odd gives run **zero**; (ii) the level-`K` census through `K = 18` shows a worst case growing
like `K/3` on that range, so the observed waits already exceed the
`(log₂K + 1)/3` the steering shape proves; the census supplies no infinite
family, so it disproves no asymptotic `o(K)` bound.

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
obstruction's family is therefore exactly extremal for its own shape, and the
run length `r = (log₂K + 1)/3` it attains at `K = 2^{3r−1}` is the best that
shape can give — it is not a weak instance of a stronger construction of the
same kind.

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
steering shape proves. **Consequence for instrument design: a P5 instrument whose waiting
horizon is below the observed `≈ K/3` at `K ≤ 18` is dead against these
explicit finite witnesses; an asymptotic `o(K)` horizon is not excluded by
them, because the census supplies no infinite family.** The linear rate
itself is computational evidence at `K ≤ 18` and a random-terminal
heuristic beyond it — not a theorem.

**STRUCTURAL COROLLARY (why the extremal deep survivors are small).** The
smallest 18-block least representative, `x = 45,773,603,864,571`, is the same
integer as the `K = 14` maximal-`v₂` witness: its 14-block terminal has
`v₂(z+4) = 12`, so the LAW hands it four further blocks free. The extremal
(smallest) deep cylinder representatives are exactly those whose terminal is
2-adically closest to the depth-two fixed point `−4`; this is a construction
principle for deep survivors, not a numerical accident.

**Wall tests.** *Twin:* the fixed point `−4` is produced by the `+1`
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

**THE SWITCH RENEWAL LAW (proved statements, tier 0; corollaries of
the UNIFIED RUN LAW plus one identity).** The RUN-EXIT LAW says
*whether* a maximal run can be followed in alphabet; this says *what
the next run length is*, in closed form. Everything follows from `A_d`
multiplying `w_d` by `3^d/2^{d+1}` together with

    w_3 = 11·w_2 + 36        (identically: 11(z+4) − 36 = 11z + 8)

— and within a run the law is purely multiplicative, hence sign-free:
**the `+1` enters this face only at switches**, which is I7's
sign-site claim (on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/_index|fifth_wall_kick_forcing]])
visible as an identity rather than a judgment. Throughout, "exit
terminal" is the RUN-EXIT LAW's `z_r` — the state reached by the run's
last block, where `v₂(w_d(z_r)) = e`; in-run states have
`v₂(w_d) ≥ d+1`, so the formulas below do not apply to them.

**R23.** At the exit terminal of a maximal depth-two run **with exit
valuation `e = 2`** — the only exit that can stay in alphabet; at the
dead exits `e ∈ {0,1}` the orbit leaves at depth `e` and no switch
happens — `v₂(w_2) = 2`, so `w_2 = 4μ` with `μ` odd, and

    v₂(w_3) = 2 + v₂(11μ + 9) .

The switch is survived — the next depth is exactly 3 — iff
`v₂(11μ + 9) ≥ 2`, i.e. **iff `μ ≡ 1 (mod 4)`** (`μ` odd makes
`11μ + 9` even, so `v₂ ≥ 1` always; `v₂ = 1` exits at depth `≥ 4`,
outside the alphabet). The depth-three run length from that state is
then `s = ⌊(2 + v₂(11μ + 9))/4⌋`.

**R32.** At the exit terminal of a maximal depth-three run **with exit
valuation `e = 2`** (dead exits: `e ∈ {0,1}` leave at depth `e`,
`e = 3` at depth `≥ 4`), `v₂(w_3) = 2`, so `w_3 = 4ν` with `ν` odd and
`11 | ν − 9` (automatic: `2^4 ≡ 3^3 (mod 11)`), and

    v₂(w_2) = 2 + v₂(ν − 9) ,

the next depth is exactly 2 (deterministically, per the RUN-EXIT LAW),
and the depth-two run length is `⌊v₂(w_2)/3⌋ = ⌊(2 + v₂(ν − 9))/3⌋`.

**Continuation gates.** Composing with the RUN-EXIT LAW, continuing
*past* the next run is gated as follows, and the RUN-EXIT LAW's
iff/only-if asymmetry propagates one level up:

- after a **2→3** switch, continuation past the depth-three run holds
  **iff** `v₂(11μ + 9) ≡ 0 (mod 4)` — an iff because a depth-three
  `e = 2` exit continues deterministically (R32);
- after a **3→2** switch, `v₂(ν − 9) ≡ 0 (mod 3)` is **necessary but
  not sufficient**: it is exactly the `e = 2` condition at the
  following depth-two exit, where the orbit still faces that exit's
  own `μ′ ≡ 1 (mod 4)` filter. The exact iff is
  `v₂(ν − 9) ≡ 0 (mod 3)` **and** `μ′ ≡ 1 (mod 4)` at the next exit
  terminal. (Witness for the gap: `z = 20648` clears the 3→2
  congruence with `v₂(ν − 9) = 3` and dies at depth 5 past the
  depth-two run.)

Since `9 = 36/4`, both renewals read `v₂` of an "odd ± 9" expression:
the germ's entire future is spent against the single I7 switch
constant. In the REFORMULATION below, the run lengths are thereby
*supplied* rather than merely read off: an infinite in-alphabet germ
of a positive integer is an infinite alternating sequence of runs
linked by R23/R32, every link clearing its congruence gate, and every
gate reads a fresh 2-adic window of the ×3-semigroup orbit of the
run's odd part (the odd part is multiplied by exactly `3^d` per block
within a run) — precisely the unbounded-scale data L321's separator
demands, with W5 ruling out window-reading imports.

**Census (computational evidence; the geometric model behind it is a
HEURISTIC — successive valuations are not proved independent).** Over
seeds below 3,000,000: of 348,217 maximal depth-two runs, 321,430 exit
with `e ≠ 2`, 26,787 die at the switch, 26,783 survive it, and 3,570
survive the following depth-three run. Measured frequencies: continue
past the depth-three run after a 2→3 switch (a true iff) 0.13329
against the geometric heuristic `2/15`; clear the 3→2 renewal
congruence (necessary, not sufficient) 0.14258 against `1/7`. The
valuation histograms are exactly geometric. The two-congruence product
per full 2-run/3-run cycle is `2/105`; full-cycle survival multiplies
further by the depth-two exit's `μ′ ≡ 1 (mod 4)` filter
(heuristically another `1/2`). **Scope honesty: this census quantifies
the renewal door's demand; it is not an attack on it** — a
density/counting argument over seeds is what this route's
`not measure/counting` fence and L545(d) forbid as a kill: the germ is
one orbit, not a sample, and successive valuations are correlated
through the ×3-semigroup. What it gives is a quantified statement of
how much a renewal argument must deliver, and the exact gates it must
engage.

**Evidence.** `nw_switch_renewal.py` (stdlib, exact integers): R23,
R32, both run-length laws, both gates, and the census, on every
in-alphabet seed below the stated bounds — 198,803 exact checks, zero
failures. A third independent implementation (different code, the
two-condition 3→2 iff included, every in-alphabet seed below 500,000)
is the renewal section of the route-side
`fifth_wall_kick_forcing/evidence/nw_echo_battery_settlement.py` —
534,488 exact checks, zero failures.

    python3 nw_switch_renewal.py output/nw_switch_renewal.json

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
(tier 0) already owns this exclusion**; it is recorded here only as evidence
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
codes). **Read with the census: on `K ≤ 18` the observed worst-case wait is
linear in `K` and this bound caps it at `1.585K + O(1)`, so no witness
family of this kind can force a horizon above `1.585K`; the census supplies
no infinite family, so the lower half of a `Θ(K)` law remains computational
evidence, not a theorem, and an asymptotic `o(K)` horizon is not excluded.**

**ENEMY-SET SIZE (computed).** The `J`-block admissible set in `ℤ₂` has Haar
measure exactly `(3/16)^J`; the infinite enemy set is self-similar with
contraction ratios `2^{-3}, 2^{-4}` and Hausdorff dimension
`s₀ = −log₂ t₀ = 0.2877607870840288…`, `t₀³ + t₀⁴ = 1`. A null,
dimension-0.288 closed subset of `ℤ₂` can contain positive integers and the
integers are dense, so **no measure- or dimension-based instrument separates
the P5 enemy** — `break_ledger_rate`'s pre-kill, in this coordinate, with a
number attached. Calibration it does give, matching the exhausted census within
a factor `[0.56, 3.8]` for `J ≤ 18`: the smallest positive integer surviving
`J` blocks grows like `(16/3)^J` (at `J = 18`, predicted `1.22e13` against the
observed `45,773,603,864,571`).

## 5. Instrument fences: the 3-adic finite-memory fence and the two-observable synthesis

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
Fourth wall in the instrument inventory, beside: deficit-sign instruments
(the RULING), fixed-2-adic-horizon instruments (the steering-density
obstruction), and measure/dimension counting (the computed null/0.288
record).

**THE FIFTH WALL — the fixed-prime affine/CRT wall (candidate proof,
tier 0).** Let `d = (d_0, …, d_{J−1}) ∈ {2,3}^J`, `J ≥ 1`, with `N_J`,
`D_J`, `p_i`, `B_J` as in the LEMMA above, and let `C_d` be the set of
positive integers whose first `J` unit-gap blocks have depths `d`. Then:

1. `C_d` is one complete positive residue class modulo `2^{N_J}`, namely
   `z_0 ≡ c_d := −B_J·3^{−D_J} (mod 2^{N_J})`.
2. If `q = p^m` with `p ∉ {2,3}`, then on this germ prefix
   `z_J ≡ α_d·z_0 + β_d (mod q)` with `α_d = 3^{D_J}·2^{−N_J}`,
   `β_d = B_J·2^{−N_J}`, and `z_0 ↦ z_J` is a bijection on `ℤ/qℤ`.
3. For every `a mod q`, the intersection `C_d ∩ (a + qℤ)` is an infinite
   positive arithmetic progression, of modulus `2^{N_J}·q`. The same is
   true with a prescribed terminal residue in place of `a`.

Consequently a finite-horizon exclusion whose certificate is the
emptiness of one of these germ/congruence fibers can never fire. This is
the **fixed-prime CRT wall**.

*Proof.* Unrolling the block recurrence gives
`2^{N_J}·z_J = 3^{D_J}·z_0 + B_J`, so every realizer satisfies (1).
Conversely, (1) modulo `2^{N_J}` implies all the intermediate depth
conditions, not merely final integrality: for `k < J`,
`B_J ≡ 3^{D_J−D_k}·B_k (mod 2^{N_k})`, because every later deposit has
exponent at least `N_k`; hence (1) reduces to the corresponding prefix
congruence and defines an integer `z_k`, and reducing the
`(k+1)`-prefix congruence after division by `2^{N_k}` gives
`3^{d_k}·z_k + 2^{d_k} ≡ 0 (mod 2^{d_k+1})`. Since `3^{d_k}` is odd,
this is `z_k ≡ 2^{d_k} (mod 2^{d_k+1})`, so `v₂(z_k) = d_k`. Because
`p ≠ 2`, reduction of the unrolled identity modulo `q` gives (2);
because also `p ≠ 3`, `α_d` is a unit, proving bijectivity. Finally
`gcd(2^{N_J}, q) = 1`, so CRT gives exactly one joint class modulo
`2^{N_J}·q` for (1) and any prescribed `a mod q`; adding positive
multiples of the joint modulus gives infinitely many positive members. A
prescribed terminal residue is pulled back uniquely through (2). ∎

*Scope audit.* The proof does **not** show that every pair
`(infinite germ, z0 mod q)` has a positive integer realizer. It only
shows that every *finite prefix* has witnesses, and the witness can
change with the horizon. Cross-level coherence plus an Archimedean bound
is precisely what the P5 problem asks for. Any wording that drops
"finite-horizon fiber-emptiness" from the wall is unsupported by CRT and
is rejected here. The tempting global inference — from levelwise CRT
witnesses to an infinite-germ/residue realizer — is a failed approach,
and its walling brick is prose judgment / elementary, not a theorem.

*Sign and creature audit.* The `+1` enters the unrolled identity in each
positive deposit `2^{p_i}` of `B_J`, and therefore changes the cylinder
class (1). The CRT mechanism itself is an instrument wall and remains
valid with the altered minus-lane constant; it does not assert a
plus-only orbit exclusion. The deposit-free ghost also has finite
congruence fibers, so the wall does not falsely kill it. Periodic germs
and cycles are not used.

**Evidence.** `q1_crt_wall.py` (stdlib, exact integers, output path as
an argument): a deterministic grid of depth words through seven blocks,
primes `{5, 7, 11, 13}`, exponents 1–3 and requested residue cells —
950,736 checks and 237,236 CRT cells verifying the literal recurrence,
the cylinder class, the affine map and the CRT witnesses, with two
deliberately corrupted formulas required to fail.

    python3 q1_crt_wall.py q1_crt_wall.json

**THE DECODER (effective odd seed precision; candidate proof, tier 0) —
the strict generalization of the finite-memory LEMMA.** Fix a finite
depth word `d ∈ {2,3}^J` with unrolled identity `2^N·z_J = 3^D·z_0 + B`.
Let `Q = 3^m·h` with `m ≥ 0` and `(h,6) = 1`, and put
`e = max(m − D, 0)`, `E = h·3^e`. Among residues `t mod Q` attainable as
`z_J mod Q`, the map `z_0 mod E ↦ t mod Q` is a bijection. Its image is
exactly

    t ≡ B·2^{−N}   (mod 3^{min(m,D)}),

and the inverse is explicit: `z_0 ≡ (2^N·t − B)·3^{−D} (mod h)` and, if
`m > D`, `z_0 ≡ 2^N·(t − B·2^{−N})/3^D (mod 3^{m−D})` (the difference
taken modulo `3^m`; the image condition makes division by `3^D`
well-defined modulo `3^{m−D}`).

*Proof.* Modulo `h`, both `2^N` and `3^D` are units, so the unrolled
identity is the first bijection. Modulo `3^m`,
`t − B·2^{−N} ≡ 3^D·2^{−N}·z_0`; if `m ≤ D` the right side vanishes and
no seed digit survives, and if `m > D` its image is the stated coset and
division gives the second bijection. The two decoded moduli `h` and
`3^e` are coprime, so CRT combines them into exactly one class modulo
`E`; conversely the identity sends each such class to one image residue.
Equivalently, two seeds have the same terminal residue modulo `Q` iff
their difference is divisible by both `h` and `3^e`, hence by `E`. ∎

The existing fixed-`m` fence is exactly the `m ≤ D` degeneration: for a
fixed-`3^m` reader the seed is forgotten once `D ≥ m`, which is the
finite-memory LEMMA above — so the decoder is that fence's strict
generalization, filed beside it rather than as a new wall. Read forward:
a growing-`3^{m(J)}` reader retains exactly `max(m(J) − D_J, 0)` ternary
digits of seed precision, never `m(J)`; at primes outside `{2,3}` all
requested precision survives and is just an affine recoding of `z_0`;
and a terminal observation modulo `2^a·Q` adds no third channel — once
enough future germ letters are supplied, its `2^a`-part is the unique
shifted parity-cylinder class, and without those letters observing that
part is precisely observing the missing future letters, while its odd
part is this decoder.

**THE SIXTH WALL — the finite-fiber adaptive wall and the coherent-tower
lemma (candidate proofs, tier 0).** A **finite-fiber adaptive congruence
reader** may, at each level `J`, choose arbitrarily large odd moduli
(the choices may depend on all earlier answers), read seed or terminal
residue classes, and use the finite germ prefix; its exclusion
certificate is required to be emptiness of the final finite fiber, and
it does not impose that witnesses selected at different levels remain
one Archimedean-bounded integer. No such reader excludes any
steady-drift cylinder. More strongly, every finite compatible transcript
is realized by infinitely many positive integer seeds following the
stated finite germ prefix.

*Proof.* Apply the decoder to each terminal query: it becomes a seed
congruence modulo an odd effective modulus. "Compatible transcript"
means exactly that these finitely many seed congruences have a common
class `a mod E_*`, where `E_*` is their odd least common multiple (the
generalized CRT supplies the class). The germ prefix is one class
`c_d mod 2^N`. Since `(E_*, 2^N) = 1`, CRT gives one joint class modulo
`2^N·E_*`, and adding positive multiples gives infinitely many positive
witnesses. Adaptivity has no effect after the reader halts: its
transcript is still finite. ∎

*Scope note.* The one-line framing — this reader class is dead for
**every** growth schedule — carries its qualifier in the word
*compatible*: the wall's strength is supplied by that word, and a reader
whose halting rule is "stop when the transcript is incompatible" is
outside the theorem, not walled by it. The wall covers fixed or growing
`p`-adic precision, arbitrary mixtures of odd primes, and mixed 2-odd
readers after their 2-part is charged as finite future germ data; it
does **not** cover a reader whose decisive predicate is a cross-level
limit or a common bounded seed.

**COHERENT-TOWER LEMMA (candidate proof, tier 0).** Let `E_J | E_{J+1}`,
`E_J → ∞`, and let canonical residues satisfy `0 ≤ a_J < E_J` and
`a_{J+1} ≡ a_J (mod E_J)`. Then the tower is the residue tower of a
nonnegative ordinary integer iff `(a_J)` is bounded, iff it is
eventually constant.

*Proof.* If the tower comes from `n ≥ 0`, then `a_J = n` once
`E_J > n`. Conversely, if `a_J ≤ M`, choose `J₀` with `E_{J₀} > M`; for
`k ≥ J₀`, both `a_k, a_{J₀}` lie in `[0, M]` and are congruent modulo
the larger number `E_{J₀}`, hence are equal. Coherence handles earlier
levels. ∎

A growing-modulus reader therefore has exactly two possibilities: it
treats levels separately, and the finite-fiber wall above walls it; or
it retains a coherent unbounded tower and tests boundedness/eventual
constancy — thereby reconstructing the Archimedean seed itself. On the
2-side, the nested cylinder representatives reconstruct a positive
integer under the identical eventual-constancy criterion, and their
increments are the cylinder lifts (P5.8). The still-missing criterion is
therefore not a third completion: it must prove a pointwise mismatch or
non-stabilization between the future-reading 2-adic cylinder tower and
the same bounded seed reconstructed from retained odd/prefix history.
This settles the observable-class dichotomy, not P5; nothing here forces
the required non-stabilization.

*Sign, ghost and creature audit (decoder and sixth wall together).* The
`+1` is spent in `B`, hence in the image coset, the decoder, and the
cylinder class; the factorization and the saturation wall remain valid
with altered minus-lane constants — they constrain readers rather than kill
orbits. The deposit-free ghost survives finite fibers, as it must. No
periodicity or cycle premise is used, so the creature is untouched.

**Evidence.** `q2_adaptive_dichotomy.py` (stdlib, exact integers, output
path as an argument): the decoder on a word/modulus/residue grid —
1,270,066 checks and 422,076 decoder cells, including the
fixed-`3^m` forgetting and the mixed 2-adic suffix factor — plus 254 compatible
multi-query CRT transcripts for the sixth wall, with off-by-one
effective precision and future-cylinder mutations required to fail. It
cannot prove an infinite limit theorem.

    python3 q2_adaptive_dichotomy.py q2_adaptive_dichotomy.json

**THE SEVENTH WALL — the equal-factor collision family (short row).**
The recurrence/complexity instrument family — exact context returns,
repeat excess, complexity floors — is ruled out whole on the sibling
lead
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]]:
its collision face reaches exactly the germs whose equal-factor excess
is infinite (Theorem CF there), a Bernoulli-generic germ has finite
excess (Theorem CG), so the face cannot close P5 at any sharpening of
its constants (Corollary CG′) — a stratum instrument with its stratum
named exactly. The face spends the `+1` only through the single
positivity step `0 < z_t − z_s`, so it is drift-only in precisely the
sense the synthesis below describes; the collapse identity, the ceiling and
the constants live on that lead.

**The two-observable synthesis (tier 0).** Along a realized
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

**Wall tests.** *Twin:* the lemma itself is sign-blind (the unrolled `B_j`
changes constants on the minus lane but the memory structure is identical);
the fence is therefore twin-safe to state — it constrains instruments, not
orbits. *Ghost:* L34 has no integer cylinders, and the fence consumes only
word data — it says nothing a ghost could violate. *Creature:* no periodic
input is used; the fence applies to the aperiodic bulk and says so.

**Evidence.** `r10_triadic_memory.py` (stdlib, exact integers): 400 random
depth-24 words × moduli `3^1..3^8`, four 2-adic seed lifts each — residues
agree across seeds in all 3,600 checks; suffix-window invariance across
different words agreeing on the window (400/400); mutation control
(flipping the last depth inside the window) moves the residue 400/400.

    python3 r10_triadic_memory.py --words 400 --length 24 --mmax 8 --output r10_triadic_memory.json

## 6. The two-shell weld: germ-side lifts are seed-side digit packets

**The weld (candidate proof, tier 0; recorded as a notational
identification).** This section identifies two tier-0 constructions; the
`confinement_digit_ledger` lead informs the correspondence
at its recorded candidate standing and is not used to assert a tier or
an L528 conclusion. Let `W_ε = 1^{d_0}0 1^{d_1}0 ⋯`, `d_j = 2 + ε_j`,
and let `N_j` be the completed-prefix clock. Use the same endpoint
convention on both pages: `R_{N_j} ∈ [0, 2^{N_j})` is the canonical
parity-cylinder residue of the original seed `x_0`, and `n_j` is its
least positive representative. Since the word begins odd, `R_{N_j}` is
odd and nonzero for `j ≥ 1`, so

    n_j = R_{N_j}   for every j ≥ 1 .                                (W1)

(At the empty prefix `j = 0` the canonical residue is `R_0 = 0` while the
least positive representative modulo one is `n_0 = 1`; the identities of
this section are stated for `j ≥ 1`, or equivalently after normalizing the
empty prefix to `R_0 = 0` as the weld driver does. Every eventual-constancy
and infinite-support statement below is unaffected.)

The germ-side lift and the seed-side digit packet are not merely
analogous — they are the same integer. The two increments share one
coefficient range,

    n_{j+1} = n_j + 2^{N_j}·τ_j ,        0 ≤ τ_j < 2^{d_j+1} ,
    R_{N_{j+1}} = R_{N_j} + 2^{N_j}·H_j ,   0 ≤ H_j < 2^{d_j+1} ,

so by (W1) and uniqueness of the coefficient in this range,

    τ_j = H_j   for every j ≥ 1 .                                    (W2)

Given the shared endpoint convention, (W2) is a base-`2^{N_j}` digit
uniqueness, not a theorem. The binary digits of `H_j`, low to high, are
exactly the seed digits in the packet `[N_j, N_{j+1})`, and these
packets partition all nonnegative digit positions. Therefore the
following are equivalent for each fixed germ:

    (a)  the germ has a positive integer realizer;
    (b)  R_{N_j} = n_j is eventually constant;
    (c)  τ_j = H_j = 0 eventually;
    (d)  ν(W_ε) has finite binary support.                           (W3)

The implications are elementary: a positive integer realizer becomes the
least member of its cylinder once `2^{N_j}` exceeds it; eventual
constancy lies in every nested cylinder and hence realizes the whole
word; (b)⟺(c) is the increment identity; (c)⟺(d) is the packet
partition. The confinement lead's THEOREM D adds, on this unit-gap
depth-`≥2` family, the exact fifth equivalent form

    (e)  Φ_j is bounded,                                             (W4)

because there `Φ_j = R_{N_j} + S_{N_j}`, `0 < S_{N_j} < 5`, is strictly
increasing, and boundedness is equivalent to finite seed support; the
`(e)`-form is read informs-only, at that lead's own tier-0 candidate
standing — no tier here rides on it. Thus the germ-shell obstruction
"force `τ_j ≠ 0` infinitely often" and the seed-shell obstruction "force
infinitely many nonzero digits / defeat tail carry-annihilation" are one
mechanism read from opposite ends. In the same sense, that lead's
THEOREM C / THEOREM E seed-side face and this page's cylinder-lift /
zero-run germ-side face are one obstruction read from opposite ends —
the weld makes the identification exact.

**The same Archimedean pinch.** The constant-depth run law supplies the
exact lower endpoint: if a depth-two zero-lift run of length at least
`r` starts at block `j`, then

    v₂(z_{N_j} + 4) ≥ 3r ,        2^{3r} ≤ z_{N_j} + 4 .             (W5)

The seed-side Lemma E0 supplies the exact upper shell for a hypothetical
positive realizer `n`:

    z_{N_j} = (n+1)·2^{ρ_j}·P_j ,        1 ≤ P_j ≤ e² .              (W6)

Combining (W5) and (W6) gives

    2^{3r} ≤ (n+1)·2^{ρ_j}·e² + 4 ,                                  (W7)

which is precisely the confinement lead's THEOREM E sharpened
window-excess fence. Hence the germ-side valuation bound and the
seed-side effective floor have the same left endpoint and the same
conserved-offset upper endpoint. The mechanism is sharp (that lead
records equality at `n = 507`, window `(0,3)`) and reaches only windows
with `3r − ρ_j` larger than the seed constant. It cannot force (W2) to
be nonzero on bounded-run germs.

**What remains after the weld.** The missing object can now be stated
once:

> **Pointwise packet non-stabilization.** For every fixed infinite
> `{2,3}`-depth germ, the uniquely determined block packets `H_j = τ_j`
> are nonzero infinitely often; equivalently, the carry-annihilation
> recursion cannot have an all-zero output tail.

The fifth and sixth walls show why adding finite residue coordinates
does not provide this object: fixed or levelwise-adaptive odd
congruences are CRT-saturated, and a coherent growing odd tower survives
only by testing Archimedean boundedness, which reconstructs the same
seed appearing in (W6). The surviving shapes remain exactly those
already identified in §5: a genuinely pointwise coupling of the
future-reading 2-adic packets to the conserved size, or retained prefix
history strong enough to force their mismatch.

**Sign and wall scope.** The `+1` enters the unrolled ledger as each
deposit `2^{p_i}`, and those deposits determine both the cylinder
residue and the packet `H_j = τ_j`. On the minus lane the constants and
fixed points change, so no plus-lane non-stabilization transports. The
deposit-free ghost has a formal germ but no literal plus deposit packets
tied to a diagonal positive seed. No periodic argument is used; periodic
codes remain separately covered by L260 (tier 0).

**Honesty fence.** The weld is an exact identification and obstruction
statement. It proves neither pointwise packet non-stabilization, P5, nor
L528.

**Evidence.** `q3_weld_check.py` (stdlib, exact integers and fractions,
output path as an argument): independently constructs the original-seed
cylinders, checks `τ = H` against the closed packet formula (8,190
packets), checks the finite block partition and the Lemma E0
factorization on literal integer prefixes (3,066 factors) and the
depth-two run endpoint (50,000 endpoints); three sign/endpoint mutations
must fail. Its finite scope does not check the infinite equivalence or
the open non-stabilization statement. `independent_bruteforce.py`
(stdlib, output path as an argument): a small-domain brute audit
independent of the closed-form constructions — literal schedules and
full residue scans, 346,200 literal seeds and 14,940 odd-map points
against the cylinder, decoder and image-size statements of this section
and §5's fifth and sixth walls.

    python3 q3_weld_check.py q3_weld_check.json
    python3 independent_bruteforce.py independent_bruteforce.json

## 7. Theorem W: the conserved-offset window

This section meets the surviving-shape requirement stated at the end of
§5 — couple the future-reading 2-adic window to the conserved offset
more finely than through the positivity inequality — and states below,
exactly, in what sense it does.

**Lemma S (candidate proof, tier 0; elementary).** On a steady-drift
orbit,

    z_j = 2^{ρ_j}·(z_0 + S_j) ,   2^{ρ_j} = 3^{D_j}/2^{N_j}  (exactly rational),
    S_j = Σ_{i<j} 2^{N_i+d_i}/3^{D_{i+1}}   (a positive rational).

*Proof.* `B_j = Σ_{i<j} 3^{D_j−D_{i+1}}·2^{p_i}` with `p_i = N_i + d_i`,
so `B_j/3^{D_j} = S_j`; divide the unrolled ledger
`2^{N_j}·z_j = 3^{D_j}·z_0 + B_j` by `2^{N_j}`. ∎

`S_j` increases to `S_∞ = Σ_{i≥0} 2^{N_i+d_i}/3^{D_{i+1}}`, which
depends only on the germ, not on the seed. So the conserved offset is
exactly

    Θ := lim_j z_j·2^{−ρ_j} = z_0 + S_∞ ,        Θ_j := 2^{ρ_j}·Θ .

(This is the exact form of §5's conserved observable
`log₂ z_j − ρ_j = log₂(n+1) + O(1)`: the `O(1)` is
`log₂(1 + S_∞/z_0)`, and `S_∞` is a germ invariant.)

**Lemma T (candidate proof, tier 0; elementary, both endpoints
attained).** Write `Σ^{(j)} := 2^{ρ_j}·(S_∞ − S_j)`, the tail read from
block `j`. Then

    Σ^{(j)} = (2^{d_j+1}/3^{d_j})·(1/2 + Σ^{(j+1)}) ,   and   Σ^{(j)} ∈ [8/11, 4] .

*Proof.* The recursion is the definition. It is the overlapping IFS
`f₂(x) = 4/9 + (8/9)x`, `f₃(x) = 8/27 + (16/27)x`, whose fixed points
are `f₂(4) = 4` and `f₃(8/11) = 8/11`; both maps carry `[8/11, 4]` into
itself and each is increasing, so the attractor is contained in
`[8/11, 4]`, with `4` attained exactly by the all-2 tail and `8/11`
exactly by the all-3 tail. (The contraction ratios sum to
`8/9 + 16/27 = 40/27 > 1`, so the attractor is the **whole** interval —
there is no gap in the range to exploit.) ∎

**Lemma T′ (candidate proof, tier 0; endpoint strictness).** Under
Theorem W's hypothesis — a positive integer realizes the infinite
steady-drift germ — `Σ^{(j)} ∈ (8/11, 4)` strictly, for every `j`.

*Proof.* By Lemma T's recursion `Σ^{(j)} = f_{d_j}(Σ^{(j+1)})` with both
maps increasing on `[8/11, 4]`, and `f₃(4) = 8/3 < 4`,
`f₂(8/11) = 12/11 > 8/11`: `Σ^{(j)} = 4` forces `d_j = 2` and
`Σ^{(j+1)} = 4`, hence inductively the shifted germ from `j` is all-2;
dually `Σ^{(j)} = 8/11` forces the shifted germ all-3. But a realizer of
the full germ makes the integer `z_j` a realizer of the shifted germ,
and a realizer is the shifted germ's unique 2-adic cylinder point (the
weld's (a)⟺(b), i.e. the Bernstein–Lagarias conjugacy content); for the
all-2 germ that point is the fixed point of `z ↦ (9z+4)/8` in `ℤ₂`,
namely `−4`, and for the all-3 germ the fixed point of
`z ↦ (27z+8)/16`, namely `−8/11` — neither a positive integer. ∎

> **THEOREM W (the conserved-offset window; candidate proof, tier 0).**
> Let a positive integer `n` realize a steady-drift germ. Then for every
> `j ≥ 0`:
>
> 1. `z_j = Θ_j − Σ^{(j)}` with `Σ^{(j)} ∈ (8/11, 4)` a function of the
>    shifted germ alone (Lemma T for the closed bound on germs, Lemma T′
>    for strictness on realized germs);
> 2. `z_j` is the **unique** multiple of 4 in `[Θ_j − 4, Θ_j − 8/11]` —
>    an interval of length `36/11 = 3.2727… < 4`;
> 3. equivalently and exactly, `Θ_j mod 4 = Σ^{(j)}`; in particular
>    `Θ_j mod 4 ∉ [0, 8/11]` for every `j`.

*Proof.* (1) is Lemmas S, T and T′. (2): `v₂(z_j) = d_j ≥ 2` so
`4 | z_j`, and an interval of length `< 4` holds at most one multiple of
4. (3): `Σ^{(j)} ∈ (8/11, 4)` by Lemma T′, so it *is* the residue of
`Θ_j` modulo 4, and the residue avoids `[0, 8/11]` — closed at the right
end, since `8/11` is also unattained. ∎

**What (3) says.** The orbit of the single real number `Θ` under the
adaptive semigroup generated by `×9/8` and `×27/16` — the multipliers
are chosen by the orbit itself — must, at every step and forever, avoid
a fixed window of relative measure `2/11 = 0.1818…` modulo 4. This is a
Mahler Z-number-shaped condition: Mahler's problem asks for `ξ` whose
`×(3/2)` orbit avoids `[1/2, 1)` mod 1; here the multipliers are
`{9/8, 27/16}` and the forbidden window is `[0, 8/11]` mod 4.

**Honest accounting: this is a reformulation, and here is the proof.**
Theorem W is **not** an extra constraint. Substituting
`Θ_j = 4k_j + Σ^{(j)}` into `Θ_{j+1} = (3^{d_j}/2^{d_j+1})·Θ_j` and
using Lemma T's recursion gives

    Θ_{j+1} − Σ^{(j+1)} = 3^{d_j}·k_j/2^{d_j−1} + 1/2 ,

which for `d_j = 2` is `(9k_j+1)/2`, i.e. exactly
`z_{j+1} = (9z_j+4)/8` with `z_j = 4k_j`. So the window condition at
step `j+1` is *equivalent* to the integrality/depth condition at step
`j+1`, and carries neither more nor less information than P5 itself. Any
claim that Theorem W "constrains" a germ beyond the block recursion
would be false, and is not made.

**What it is worth anyway, and why it is not the collision face again.**

1. **It meets this page's stated surviving-shape requirement in form.**
   The two-observable synthesis (§5) identifies the seed as surviving in
   exactly two observables and asks for a coupling finer than the
   positivity inequality `v₂(z+4) ≤ log₂(z+4)`. Theorem W couples the
   2-adic datum (`4 | z_j`) to the conserved offset through the *exact*
   two-sided bound `Σ^{(j)} ∈ [8/11, 4]`, not through positivity. It is
   the first instrument recorded here that does.
2. **It is provably not drift-only — it reads the deposits.** The whole
   content is the window's positive width, and that width is `S_∞`, the
   deposit series `Σ 2^{N_i+d_i}/3^{D_{i+1}}` — the accumulated images
   of the `+1`. For the deposit-free ghost
   (`g_{j+1} = 3^d·g_j/2^{d+1}`, L34's class) `S ≡ 0`, so
   `Σ^{(j)} ≡ 0`, the window collapses to the point `Θ_j = g_j`, and
   Theorem W degenerates to "`g_j` is a multiple of 4" — no content.
   **The ghost test is passed in the strong sense: remove the `+1` and
   the instrument vanishes.** Contrast the collision face, whose entire
   content survives the removal of the deposits (it spends the `+1`
   only through `0 < z_t − z_s`).
3. **It changes the register.** P5 becomes: *no `Θ` of the form
   `z_0 + S_∞` has its `{×9/8, ×27/16}` orbit avoid a
   measure-`2/11` window mod 4 forever.* That is the register of Mahler's Z-numbers,
   Flatto–Lagarias–Pollington's `×(p/q)` orbit-gap bounds, and the
   `⌊(3/2)^n⌋` literature — a body of technique the shelf touches
   only at
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
   (a different application: small least representatives). The heuristic
   "`(9/11)^J` and hence no infinite germ" becomes a precise statement
   about a real orbit rather than a probabilistic slogan, which is what
   makes the published technique applicable at all.

**Wall tests.** *Twin:* on the minus lane the deposits change sign, so
`S_∞ ↦ −S_∞` and the window moves to `[Θ_j, Θ_j + 4]`-shaped constants;
the mechanism survives with different constants and asserts nothing
plus-only — it is a reformulation, so it cannot falsely kill the twin.
*Ghost:* see (2) — the instrument is empty on the ghost, by construction
rather than by accident. *Creature:* periodic germs are not used and no
periodicity is assumed; a periodic `{2,3}` germ would give a periodic
`Σ^{(j)}` and is already covered by L260 (tier 0). *Steering
counterfamily:* no seed is excluded before its free lifts — the
condition is satisfied by every realized prefix, verified on seven
families to `J = 200`. *Honest-prefix universality:* every finite
`{2,3}` word has a cylinder and the condition holds on all of them (same
verification).

**The effective-avoidance question this poses.** The published `×(3/2)`
results give measure-zero and countability of the avoiding set — both
useless here on their own, since the realizable `Θ`'s are already
countable. The usable question is effective and arithmetic: given that
`Θ = z_0 + S_∞` with `z_0` a positive integer and `S_∞` the germ's own
deposit series, is there an **effective** bound `J(z_0)` beyond which
the window condition must fail? Equivalently: does the *arithmetic* form
of `Θ` (integer plus a `{2,3}`-adic deposit series) forbid the
orbit-avoidance that a generic real can achieve? A well-posed
sub-problem of claim size, and the first recorded here whose failure
mode is *not* "the instrument is drift-only".

**Evidence.** `offset_window.py` (stdlib, exact `Fraction` arithmetic;
no arguments, prints only): seven germ families, 200-block words,
cylinder seeds of 600–800 bits built by bit-lifting (not by the cylinder
formula), tail truncation bracketed exactly — both endpoints of
`[8/11, 4]` are attained and neither is crossed (the all-2 family sits
at `4.000000` and the all-3 family at `0.727273`), so the interval is
exactly tight on both sides and the "length `< 4`" step in Theorem W(2)
has no slack to give away. `resolve_check.py` (stdlib, exact
int/`Fraction`, output path as an argument): an independent
implementation written from the statements alone; its section B verified
W(1)/T/W(2)/W(3) on 7 families × 2 exact extremal continuations × 121
positions (6,752 checks), located the endpoint defect Lemma T′ repairs
(123 endpoint failures under the all-2 continuation, each exactly at
`Σ^{(j)} = 4` and exactly on all-2 suffixes), and confirmed the repaired
statement; its remaining sections re-verify the collapse identity, the
conversion inequality and the certified constants filed on
`collision_face_ceiling`.

    python3 offset_window.py
    python3 resolve_check.py resolve_check.json

## 7b. The PB4 verdict: quadratic-progression pair-balanced germs have irrational seeds

This section settles the realizability question that
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]]'s
Theorem PB4 poses — whether its explicit pair-balanced germ `d*`,
provably outside the collision face's reach `{E = ∞}`, has a positive
integer realizer — and settles it for a countable class of germs of the
same shape. It is a partial result short of the door's rung (ii): pair
balance forbids three consecutive depth-2 blocks, so no germ here contains
the steering counterfamily's shape `2^J 3 2^r`, `J ≥ 3`. Nothing here is
P5 or L528.

**Consumed, load-bearing, at tier-0 candidate standing.** THEOREM U of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]
— for every `ξ ∈ {0,1}^ℕ`, with `μ(ξ)_{2n} = ξ_n`, `μ(ξ)_{2n+1} = 1 − ξ_n`
and `T_ξ(z) = Σ_n (−1)^{ξ_n} z^n`,

    ν(W_{μ(ξ)}) = −269/115 − (2/27)·T_ξ(α) ,   α := 128/243 ,   |α|₂ = 2^{−7} ,   (U)

together with I.5/(0.1) of the confinement lead: a germ has a positive
integer realizer iff its seed `ν` is a non-negative integer, so an
irrational seed excludes every realizer. Unlike §6 and §8, where the
confinement lead only informs, (U) is consumed by the seed exclusions
here, which inherit its tier-0 candidate standing. The scalar Lemma TQ
below has its own argument and does not depend on (U).

**Link standing, in the sketch's vocabulary.** *Held:* Lemma TQ (candidate
proof below, own chain) and the elementary zero-set arithmetic of `ξ*`.
*Provisional premises:* THEOREM U at its tier-0 candidate standing, and
I.5/(0.1) at the confinement lead's tier-0 candidate standing; the
published Väänänen–Wallisser confirmation enters only as prior art, its
hypothesis check author-recorded. *Gap:* none inside THEOREM QP; the open
ground is value-nonvanishing of short forms for arbitrary
source words: (PH) is sufficient and (SP) supplies height without that
nonvanishing. The recurrence placement additionally consumes PB3 at tier 0;
TP and TW below are author-recorded consequences of the displayed integer
forms and the actual-orbit ledger. Section 7d's SR is conditional: the
required infinite selection satisfying (SR2) remains unsupported.

**The PB4 seed is a Tschakaloff value (elementary).** `ξ* = ∏_{n≥1} 1^n 0`
has zeros exactly at `o_k = (k² + 3k − 2)/2 = C(k,2) + 2k − 1`, `k ≥ 1`
(positions 1, 4, 8, 13, 19, …). Ones contribute `−1` to `T_{ξ*}`, so
`T_{ξ*}(α) = −243/115 + 2θ` with `θ := Σ_{k≥1} α^{o_k}`, and by (U)

    ν(W_{d*}) = −251/115 − (4/27)·θ .

Since `o_k = C(k,2) + 2k − 1`, `θ = α^{−1}·(T(α²) − 1)` for the Tschakaloff
series

    T(z) := Σ_{k≥0} α^{C(k,2)} z^k ,      T(z) = 1 + z·T(αz) ,

convergent in `Z₂` for `z ∈ Z₂`; hence `ν(W_{d*}) = −6997/3680 − (9/32)·T(α²)`
and `ν(W_{d*}) ∈ Q ⟺ T(α²) ∈ Q`. (Driver: the I.1 ledger of `d*`, built
letter by letter, agrees with the closed form modulo `2^{3000}`, with the
controls `μ(0^∞) ↦ −287/115` and `μ(1^∞) ↦ −251/115`.)

> **Lemma TQ (candidate proof, tier 0).** For integers `m ≥ 1` and `a ≥ 0`
> the 2-adic number `T_{α^m}(α^a) := Σ_{k≥0} α^{m·C(k,2) + a·k}` is
> irrational. In particular `T(α²) ∉ Q`.

*Proof.* Fix `m ≥ 1`, `a ≥ 0`, and put `q = α^m`, `u = α^a` and
`B = 243`. All Padé degrees below satisfy `n ≥ 1`. Write `[n;k]_q` for the
Gaussian binomial and `(x;q)_n = Π_{i=0}^{n−1}(1 − q^i x)`.

*(i) The Padé pair.* Set

    Q_n(z) = Σ_{k=0}^n (−1)^k [n;k]_q q^{kn} z^k ,
    P_n(z) = the degree-≤n truncation of Q_n(z) T_q(z) .

For `ℓ ≥ n`, the `z^ℓ` coefficient of `Q_n T_q` is, by the q-binomial
identity and `C(ℓ−k,2) = C(ℓ,2) − ℓk + C(k+1,2)`,

    r_ℓ = q^{C(ℓ,2)} Σ_k (−1)^k [n;k]_q q^{C(k,2)} (q^{n+1−ℓ})^k
        = q^{C(ℓ,2)} (q^{n+1−ℓ};q)_n .

The product vanishes exactly for `n+1 ≤ ℓ ≤ 2n`. Consequently

    R_n(z) = Q_n(z) T_q(z) − P_n(z) = Σ_{ℓ≥2n+1} r_ℓ z^ℓ ,
    r_{2n+1} = (−1)^n q^{n(3n+1)/2} (q;q)_n .

*(ii) Exact nonvanishing.* Gaussian binomials and `(q;q)_n` are
polynomials in `q` with constant term 1, hence 2-adic units. Rewriting
the negative powers in the product gives, for `ℓ ≥ 2n+1`,

    v₂(r_ℓ u^ℓ) = 7m [C(ℓ,2) − Σ_{j=ℓ−2n}^{ℓ−n−1} j] + 7aℓ .

The difference between consecutive valuations is `7m(ℓ−n)+7a > 0`.
Thus the first remainder term is the unique term of least valuation:

    V_n(m,a) := v₂(R_n(u)) = 7m·n(3n+1)/2 + 7a(2n+1) < ∞ .          (TQ1)

In particular `R_n(u) ≠ 0`. Also `Q_n(u) ≡ 1 (mod 2)`, since all its
nonconstant terms are divisible by 2.

*(iii) Integer heights.* The term `[n;k]_q q^{kn} u^k` is a polynomial
in `α` of degree `m(2nk−k²)+ak ≤ mn²+an`. A term contributing to
`P_n(u)` has `k+j ≤ n` and degree
`m(2nk−k²+C(j,2))+a(k+j) ≤ mn²+an`: here
`2nk−k² = n²−(n−k)²` and `j ≤ n−k`.
Therefore, with `D_n(m,a) := mn²+an`,

    q_n = B^{D_n(m,a)} Q_n(u) ∈ Z ,
    p_n = B^{D_n(m,a)} P_n(u) ∈ Z .                                (TQ2)

The height bounds are uniform in these parameters. For the real number
`0 < q ≤ α < 1`, the Weierstrass product inequality gives

    (q;q)_∞ ≥ (α;α)_∞
             ≥ (1−α)(1−α²)(1−α³/(1−α)) > 1/5 .

Hence `0 < [n;k]_q < 5`. Since `n ≥ 1` and `0 < u ≤ 1`, summing the
absolute values of the terms gives

    |Q_n(u)| ≤ 5/(1−α) < 11 ,
    |P_n(u)| ≤ [5/(1−α)] Σ_{j≥0} α^{C(j,2)}
             ≤ [5/(1−α)] [2+α/(1−α)] < 33 .                        (TQ3)

*(iv) The pinch.* Suppose `T_q(u) = A/C` with integers `A,C`, `C ≠ 0`.
Then `M_n := A q_n − C p_n` is a nonzero integer by (TQ1), with
`v₂(M_n) = v₂(C)+V_n(m,a) ≥ V_n(m,a)`. Thus

    2^{V_n(m,a)} ≤ |M_n| < (11|A|+33|C|)·243^{D_n(m,a)} .

The certificate `243² = 3^{10} < 2^{21}` implies

    V_n(m,a) − (21/2) D_n(m,a) = (7/2)(m+a)n + 7a → ∞ ,

contradicting that inequality. This proves the full parameter range,
including `a = 0`. For PB4, `(m,a)=(1,2)`, so
`V_n = 7(3n²+9n+4)/2` and `D_n = n²+2n`. ∎

The controlling inequality is `3^{10} < 2^{21}`. In the notation of
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the ramp lead's classical Padé comparison]],
`ω₂ = log₂243/7 < 3/2`, so the plain Szász slice suffices. The argument
does not identify the real and 2-adic values of `T_q`: the real estimates
bound only the finite rational polynomials in (TQ2).

> **THEOREM QP (candidate proof, tier 0).** Let QP be the class of germs
> `d = 2 + μ(ξ)` such that, outside a finite set of indices, the zero set
> of `ξ` — or its one set — equals `{m·C(k,2) + a·k + b : k ≥ k₀}` for some
> integers `m ≥ 1`, `a`, `b`, `k₀`. Every germ in QP has an irrational
> 2-adic seed; hence no positive integer realizes it. In particular
> `d* ∈ QP` (`m = 1`, `a = 2`, `b = −1`, `k₀ = 1`): **PB4's germ `d*` has
> no positive integer realizer.**

*Proof.* Re-indexing `k` makes the linear coefficient non-negative. A
finite modification of `ξ`, and the choice of zero set versus one set,
change `T_ξ(α)` by a rational number and a sign; the progression
contributes `±2·α^{b'}·T_{α^m}(α^{a'})` with `a' ≥ 0` and `b'` the re-indexed
constant term. Lemma TQ and (U) give `ν(W_d) ∉ Q`, and I.5/(0.1) exclude a
realizer. ∎

QP is countable, pair-balanced and aperiodic: the designated sparse symbol
has infinitely many occurrences and unbounded gaps. This applies to either
the zero-set or one-set case and survives finite modifications.
The exclusion routes through none of L260, the block-power family
`A/E/Z/Z′/V`, or the collision face; on `d*` PB4 proves the face silent
(`E(d*) ≤ 104.29`), so this is the first exclusion on record of a germ
provably outside `{E = ∞}`.

**Placement of the whole class (candidate proof, tier 0).** In fact every
QP germ has `E(d)<∞`. This placement consumes the source-agreement criterion
PB3 on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|the collision lead]],
not its exclusion conclusion. After a finite initial segment, the designated
sparse symbol occurs at a quadratic progression whose successive gaps are
strictly increasing. An agreement interval between the source and a positive
translate can therefore contain at most one sparse symbol: two would repeat
a gap value in distinct places. If the interval begins at source position
`i`, its length is `O(sqrt(i+1))+O(1)`, uniformly in the translation. An
anti-agreement interval has length at most 4 once the sparse-symbol gaps are
at least 4, by counting that symbol in the two windows. Absorbing the finite
initial segment into the constant gives
`R_k^σ(i) ≤ C sqrt(i+1)+C` for every `k≥1` and both signs. For each `γ>0`
this is at most `γ(i+k)+C_γ`. Choose `γ≤2c/7` in PB3 to obtain `E(d)<∞`.
Thus the entire QP class lies beyond the equal-factor face, not only the
explicit PB4 instance. No new numerical bound on `E(d*)` is asserted.

**Prior art (no novelty claimed).** The Padé pair is the classical
Tschakaloff–Szász construction (Tschakaloff, Math. Ann. 84 (1921);
re-proved in [Zudilin, math.NT/0506086](https://arxiv.org/abs/math/0506086),
equations (7)–(10): set the auxiliary shift to zero, invert the base, and
normalize its coefficient of `T` to obtain `Q_n`; the TeX source was read
from arXiv and is not held, since no license on record permits its
redistribution). The
2-adic instance is also covered by the published theorem recorded as
primary-read on the ramp lead:
Väänänen–Wallisser, [*A linear independence measure for certain p-adic
numbers*](https://doi.org/10.1016/0022-314X(91)90045-D), J. Number Theory 39
(1991) 225–236, Theorem 1 at `D = 1` (carded at
[[../library/vaananen_wallisser_1991_jnt/theorem_1|the card's Theorem 1 page]],
which carries the ramp lead's transcription and the zbMATH review's
statement; numbering, page and constants are checked against page 226
of the print read on the card, the proof unread), as
transcribed on the ramp lead — `q = s/r = 128/243`, `(s,r) = 1`, `r > 0`,
`|s| > 1`, `2 | s`, `f(z) = Σ q^{n(n−1)/2} z^n = T(z)`, window
`γ = 1 + log|s|₂/log max{|s|, r} = 1 − 7/(5·log₂3) = 0.1167… <
Γ(1) = (3−√5)/2 = 0.3819…`, certified by `3^4 < 2^9` (so `log₂3 < 9/4` and
`γ < 17/45`) and `101² = 10201 > 5·45² = 10125` (so `17/45 < (3−√5)/2`);
it gives `1, f(γ₁)` linearly independent over `Q` for every `γ₁ ∈ Q^×`, in
particular at `γ₁ = α^a`, and the window is `m`-invariant (`s = 2^{7m}`,
`r = 3^{5m}`). The 1989 Manuscripta SATZ at `ℓ = 1` gives the same at
qualitative strength. The verdict therefore stands at two standings at
once: the candidate standing of Lemma TQ, and the standing the ramp lead
records for the import (published theorem, author-recorded hypothesis
check, proof not audited).

**What the instrument couples.** The nonzero integer forms in (TQ2)
couple the literal deposit series to integer size through
`2^{v₂(M)} ≤ |M|`, without the collision step `0 < z_t−z_s`. This is live
object (a) on a stratum for which the approximants and their exact
nonvanishing are available. Section 7c makes this coupling effective on
PB4 segments; the uniform version of object (b) remains open.

**A value-nonvanishing criterion for general pair-balanced germs.** The following is
a sufficient criterion, not a claimed obstruction to every Padé method.
Let `F(z)=T_ξ(z)=Σ ±z^j`. Suppose there are integer polynomials `P_d,Q_d`
of degree at most `d` for arbitrarily large `d`, with
`Q_d F−P_d = Σ_{j≥R_d} c_j z^j`, `c_{R_d} ≠ 0`, and
`0 ≤ v₂(c_{R_d}) ≤ 6`. Set
`S_d = ||P_d||₁+||Q_d||₁`. If

    7R_d − d log₂243 − log₂ S_d → ∞ ,                              (PH)

then `F(α)` is irrational. Indeed all later coefficients are integers,
so the leading evaluated term has strictly smaller valuation than every
later term; `v₂((Q_d F−P_d)(α)) = 7R_d+v₂(c_{R_d})`. If `F(α)=A/C`,
clearing by `243^d` gives a nonzero integer of valuation at least `7R_d`
and absolute value at most `max(|A|,|C|)243^d S_d`, contradicting (PH).
A different exact nonvanishing certificate may replace the bound `≤6`.

For a degree-`d` Padé system with coefficients `±1`, each `d` by `d`
minor is bounded by `d^{d/2}` by Hadamard. A kernel vector from maximal
minors, and the resulting numerator coefficients, therefore give only
`log₂ S_d ≤ (d/2)log₂d + O(log d)` as a generic upper bound. Even at
`R_d=2d+1`, inserting that bound does not prove (PH): its `d log d` term
outgrows the linear budget `(14−log₂243)d`. This is a limitation of the
stated estimate, not a lower bound on the best possible approximants.
There is also no general certificate here for the leading coefficient's
valuation or for nonvanishing after evaluation. No numerical cutoff or finite
seed bound follows from the diagonal estimate alone. The next lemma shows
that moving away from diagonal degree/order already supplies a small height
for every source word; the missing ingredient is a short form that does not
vanish at the evaluation point.

> **Lemma SP (universal short Padé forms; candidate proof, tier 0).** For
> every series `F(z)=Σ_{j≥0} a_j z^j` with `a_j∈{−1,1}` and every `r≥1`,
> there are integer polynomials `P,Q`, with `Q≠0`, such that
>
>     deg P, deg Q ≤ 2r ,   QF−P = O(z^{3r+1}) ,
>     ||P||₁+||Q||₁ ≤ S_r := (2r+1)(2r+2)(4r+3).                   (SP)
>
> The coefficients depend only on `a_0,…,a_(3r)`. No nonvanishing of
> `(QF−P)(α)` is asserted.

*Proof.* Put `d=2r`, `H=2d+3=4r+3`, and consider the `(H+1)^{d+1}` vectors
`(q_0,…,q_d)∈{0,…,H}^{d+1}`. Map each to the `r` convolution coefficients
`Σ_{k=0}^d q_k a_(j−k)` at `j=d+1,…,d+r`. There are at most
`[2(d+1)H+1]^r ≤ H^{2r}` outputs, fewer than the input vectors. The
difference of two equal-output vectors is a nonzero integer vector with
`|q_k|≤H`. Let `Q=Σ q_k z^k` and let `P` be the degree-`d` truncation of
`QF`. Each coefficient of `P` has absolute value at most `(d+1)H`, giving
`||P||₁+||Q||₁≤(d+1)(d+2)H`; the prescribed high coefficients vanish.
This proves (SP) by a finite construction. ∎

At `α=128/243`, these forms have an unbounded order/height margin:

    7(3r+1) − 2r log₂243 − log₂ S_r
      = (21−10 log₂3)r + 7 − log₂ S_r → ∞ ,                       (SP1)

again by `3^{10}<2^{21}`. Thus a height construction by itself is not the
remaining obstacle. If for each aperiodic source word one could choose such
forms with `(QF−P)(α)≠0` for unbounded `r`, the integer-form argument would
prove its value irrational. The assumption about the first coefficient in
(PH) is one possible certificate for that nonvanishing, not a necessary
condition.

**Exact obstruction to the order-and-height-only inference.** For each
(SP) pair, multiply both polynomials by `L(z)=243z−128`. The resulting
pair is nonzero, has degree at most `2r+1`, order at least `3r+1`, and
coefficient norm at most `371 S_r`; its order/height margin still tends to
infinity. Yet its remainder evaluates to **zero** at `α` for every source
word. Thus order and height alone do not force a nonzero integer form, even
on a nonperiodic germ. This counterexample concerns a criterion that does
not remove common factors at the evaluation point; it is not an obstruction
to a criterion with additional coprimality or value-nonvanishing input.

There is a stronger necessary condition under any proposed rational value.
If `F(α)=A/C`, then for all sufficiently large `r`, **every** pair satisfying
(SP) obeys `A Q(α)−C P(α)=0`. Otherwise multiplying by `243^{2r}` would give
a nonzero integer with valuation at least `7(3r+1)` and absolute value at
most `max(|A|,|C|)243^{2r}S_r`, contradicting (SP1). Removing common factors
`243z−128` preserves the formal order and
decreases coefficient norm, since `|| (243z−128) H ||₁ ≥ 115 ||H||₁`.
The necessary condition therefore remains after their removal: the
unresolved task is to produce
a short form outside that rational evaluation relation, not merely a formal
remainder that is nonzero as a series. No such construction is supplied for
an arbitrary source word. Section 7d shows that these exact factors can
always be removed within the SP bounds. It then gives a sufficient real
lower bound on the denominator for the positive-integer-seed problem,
and explains why that lower bound needs a selection argument.

This use of counts constructs bounded integer coefficients; it neither counts
parity cylinders toward a kill nor supplies a finite-prefix exclusion. The
seed arithmetic enters only through (U). Deleting its deposits removes the
inference from an integer seed to a rational value of `F`, so the short-form
lemma alone has no ghost or plus-lane exclusion. Periodic source words have
rational generating functions and do not satisfy the needed value-nonvanishing
condition at unbounded degrees. The pair-balanced kill, and a fortiori P5,
remain open.

**Wall tests.** *Twin:* use `z⁺ = x+1` on the plus lane and `z⁻ = x−1` on the
shortcut minus lane. Negation sends `z⁻ = −z⁺`, so the actual shortcut
seeds satisfy `ν⁻ = −ν⁺`; irrationality transports, and the conclusion is
"no `3x−1` integer realizes any QP germ" — a divergence-only statement,
consistent with the twin's inhabited periodic codes (`(110)^∞` is `ε ≡ 0`,
not pair-balanced). *Ghost:* the number proved irrational is the deposit
series itself (`θ` collects the zero-site deposits of the pair-balanced
ledger); deleting the `+1` gives `ν ≡ −1`, rational, and the instrument has
nothing to say — the strong ghost test is passed by construction, as for
Theorem W. *Creature:* QP is aperiodic; periodic codes remain L260's
(tier 0). *Steering counterfamily:* the instrument is silent on every
finite prefix (it speaks only of the infinite germ's seed), and no QP germ
contains three consecutive depth-2 blocks; rung (ii) is not met.
*Fences:* no cylinder counting, no class-wide virtual height, no extension
of U2's peel or of the IFS certificate.

**Honesty fence.** THEOREM QP kills one countable pair-balanced class. It
proves neither packet non-stabilization for every germ, P5, nor L528, and it
does not meet rung (ii). Its standing is tier 0 throughout.

**Evidence.** `pb4_tschakaloff_verdict.py` (stdlib, exact integers and
fractions; optional output path, otherwise a fresh temporary directory;
a few seconds) checks the PB4 ledger and Tschakaloff identity modulo
`2^{3000}`, the two rational controls and the deposit-free seed. It checks
the PB4 Padé degrees `1–24` and the parameter grid
`m∈{1,2,3}`, `a∈{0,1,2,5}`, `n∈{1,2,3,4,6}`. In addition to the
coefficient identities and integer clearing, it evaluates the remainder
modulo `2^{V_n+8}` with a certified omitted tail and checks its exact
valuation. The TP legs below check 24 literal prefix forms and departure
from the prescribed PB4 germ for those seeds and `z=1..256`. Five mutations
must fail: wrong denominator base, dropped Padé power, flipped deposit,
changed affine seed constant, and changed real-factor constant. Forty
additional kernel witnesses
(five fixed source families, `r=1..8`) check SP's finite equations, norm,
and evaluation-annihilator construction, with rational controls where the
remainder vanishes. No finite run proves irrationality or
a universal orbit exclusion; those conclusions use the displayed proofs.

    python3 pb4_tschakaloff_verdict.py /tmp/pb4_tschakaloff_verdict.json

## 7c. An effective PB4 prefix bound and a germ-window exclusion

**Standing: candidate proofs, tier 0.** This section consumes the exact PB4
seed identity and Lemma TQ at their section 7b standing, together with the
block ledger. It bounds actual positive integer seeds realizing a specified
finite prefix; no class-wide virtual height or count of cylinders enters.

Use the PB4 Padé parameters `(m,a)=(1,2)` and write

    J_n = 3n²+9n+4 ,   V_n = 7J_n/2 ,   D_n = n²+2n ,
    H_n = V_n − D_n log₂243 ,       n≥1 .

`J_n` is even, so the first `J_n` PB4 blocks comprise `J_n/2` balanced
pairs and have completed parity clock `N_(J_n)=V_n`.

> **Proposition TP (effective prefix bound).** If a positive integer `z`
> follows the first `J_n` block depths of PB4's germ, then
>
>     2^{V_n} < (40480z+70642)·243^{D_n}.                            (TP)
>
> Consequently, let `n(z)` be the least `n≥1` for which the reverse strict
> inequality holds. The germ must disagree with the integer's depth code
> before `J_{n(z)}` blocks have been completed. This bound is effective and
> `J_{n(z)}=O(log(z+1))`.

*Proof.* Let `ν*` be PB4's 2-adic shortcut seed and `F=T(α²)`. The identity
in section 7b is equivalently

    1035 F + 3680(ν*+1) + 3317 = 0 .

Literal realization of the prefix gives `ν* ≡ z−1 (mod 2^{V_n})`.
Since `v₂(3680)=5`, the rational number
`A_z/1035 := −(3680z+3317)/1035` satisfies
`v₂(F−A_z/1035) ≥ V_n+5`. Put

    M_n(z) = A_z q_n − 1035 p_n ∈ Z .

By (TQ1), `v₂(R_n(α²))=V_n`, whereas the error from replacing `F` by
`A_z/1035` has valuation at least `V_n+5` (`Q_n(α²)` is a unit and the
clearing denominator is odd). Hence `v₂(M_n(z))=V_n` exactly and
`M_n(z)≠0`. Bounds (TQ3) give

    2^{V_n} ≤ |M_n(z)|
             < [11(3680z+3317)+33·1035]·243^{D_n}
             = (40480z+70642)·243^{D_n},

as claimed. No infinite-orbit hypothesis was used.

The search for `n(z)` terminates by exact integer comparison. In particular,
`243<2^8` gives

    H_n > (5n²+31n+28)/2 .

If `h=ceil(log₂(40480z+70642))`, any `n≥1` with
`5n²+31n+28≥2h` satisfies the reverse strict inequality. Choosing such an
`n=O(sqrt(h))` proves the stated logarithmic block bound. All ceilings can
be computed from integer bit lengths. ∎

The conclusion is **departure from the prescribed PB4 depth germ**. At the
first disagreement the actual integer may still have depth 2 or 3. Thus TP
is a bound for a fixed named germ, not the uniform P5 escape time or live
object (b)'s bound over arbitrary germs.

> **Corollary TW (Padé-window exclusion).** For an arbitrary infinite depth
> germ `d∈{2,3}^N`, write `ρ_s=log₂(3^{D_s}/2^{N_s})` for its actual prefix
> drift. Suppose it has occurrences
> `d[s:s+J_n]=d*[0:J_n]` for which `H_n−ρ_s` is unbounded above. Then `d`
> has no positive integer realizer.

*Proof.* If `z_0` realized `d`, its actual anchor at the occurrence is
`z_s=2^{ρ_s}(z_0+S_s)` with `0≤S_s<4` and `2^{ρ_s}≥1`. Applying (TP) at
that anchor gives

    2^{H_n} < 40480z_s+70642
             ≤ 2^{ρ_s}(40480z_0+232562).

Therefore `H_n−ρ_s < log₂(40480z_0+232562)` at every occurrence, a
contradiction. The deposited terms are used in the PB4 integer form;
there is no comparison of the signs of `z_t−z_s`. ∎

**Size and limits of the class.** TW imposes no pair balance on the whole
germ. It includes every finite depth prefix followed by `d*`, because the
occurrence start can remain fixed while `n→∞`. It also contains uncountably
many germs with infinitely many arbitrary separators: start at `s_1=0`,
choose `n_k=s_k+k`, append the PB4 prefix of length `J_(n_k)` and one freely
chosen depth from `{2,3}`, and set `s_(k+1)=s_k+J_(n_k)+1`. The separator
positions are fixed independently of their labels, so different infinite
binary choices give different germs. Since every block multiplier is below
2, `ρ_s<s` for `s>0`, while `H_(n_k)>(5/2)n_k²`; the TW excess tends to
infinity for every such choice. Arbitrary finite prefixes can equally be
put before this construction.

Unbounded excess requires `n→∞`. An eventually periodic germ cannot contain
arbitrarily long initial segments of the aperiodic word `d*`: there are only
finitely many phases of its eventual period, and an unbounded subsequence in
one phase would make `d*` periodic (an occurrence starting in the finite head
would instead make `d*` eventually periodic). Thus TW is silent on the
periodic codes already owned by L260. The class may overlap the collision
face; `d*` is a member outside that face by PB4. No claim is made that every
TW member has finite collision excess.

QP and TW are two proved exclusions at author-recorded tier 0. The union
strictly extends the countable QP class, but neither finite-prefix
universality nor uncountability proves the required inclusion of the
steering counterfamily's infinite germs. **Rung (ii) and P5 remain open.**
For a general pair-balanced germ, SP supplies small-height forms while
value-nonvanishing remains open; outside that family the scalar collapse is
not available as stated. No general `J(z_0)` is supplied.

**Evidence.** The additional legs of `pb4_tschakaloff_verdict.py` check the
full-parameter formulas on an exact grid including `a=0`; the PB4 affine
constant and valuation of `M_n(z)` on literal finite-prefix realizers;
the prefix inequality and its effective stopping rule. A changed affine
constant is required to fail the valuation check. These checks corroborate
the formulas at their stated finite ranges; the universal TP and TW
arguments are the proofs above.

## 7d. Real separation for the positive-integer-seed problem

**Standing: candidate proofs and an explicit conditional criterion, tier 0.**
This section consumes U and SP at their section 7b standing. It separates
the real and 2-adic values of the same formal series; no equality between
them is assumed. The exclusion criterion is applied only to aperiodic
pair-balanced germs, leaving periodic codes to L260.

Write `F(z)=Σ a_j z^j`, `a_j∈{−1,1}`, and let `F₂=F(α)` in `Q₂` and
`F_∞=F(α)` in `R`, with `α=128/243`. In particular,

    |F_∞| ≤ 1/(1−α) = 243/115 .

**Exact denominator zeros can be removed (candidate proof).** Every SP
pair can be replaced, within the same degree, order and norm bounds, by
one with `Q(α)≠0`. To see this, first note

    S_r=(2r+1)(2r+2)(4r+3) < 2^{2r+5},
    243^{2r} S_r < 2^{18r+5} < 2^{7(3r+1)} .                      (SN)

The first inequality holds at `r=1`, and `S_(r+1)/S_r≤55/14<4` for
`r≥1`; the second uses `243<256`. If `Q(α)=0`, then
`v₂(P(α))≥7(3r+1)` by the formal order of `QF−P`. Clearing the odd
denominator `243^{2r}` and using (SN) forces `P(α)=0`. Both integer
polynomials are therefore divisible in `Z[z]` by the primitive polynomial
`L(z)=243z−128`. Dividing both by L preserves formal order because
`L(0)≠0`, and decreases coefficient norm since
`||LH||₁≥115||H||₁`. Repeating removes all such factors; Q remains
nonzero as a polynomial, so the procedure terminates with `Q(α)≠0`.
This is denominator nonvanishing, not remainder nonvanishing. ∎

If a positive integer `z` realizes the depth germ, U gives the rational
2-adic value

    F₂ = β_z := −(27/2)(z+154/115) .

For all sufficiently large r, every SP-bounded pair then obeys
`P(α)=β_z Q(α)`, by the integer-form argument after (SP1). On the real
side the coefficient bound on the remainder gives

    |Q(α)F_∞−P(α)|
      ≤ ||Q||₁ α^{3r+1}/(1−α).

Since `F_∞−β_z ≥ −β_z−243/115 > 0` and
`(1−α)(−β_z−243/115)=(115z+136)/18`, every sufficiently late SP pair
under this realization hypothesis must satisfy

    (115z+136)|Q(α)| ≤ 18||Q||₁ α^{3r+1}.                         (SR1)

> **Criterion SR (conditional exclusion).** Let `d=2+μ(ξ)` be aperiodic.
> If for infinitely many r there is an SP-bounded pair for `F=T_ξ` with
>
>     251|Q(α)| > 18||Q||₁ α^{3r+1},                             (SR2)
>
> then d has no positive integer realizer.

*Proof.* A proposed positive integer z has `115z+136≥251`; (SR1), which
holds at every sufficiently late such r, contradicts (SR2). ∎

Thus SR gives a sufficient real selection target for excluding positive
seeds: select SP forms whose denominator is not too small at the real
point α. It does not assert irrationality for every aperiodic F₂. The input is the
explicit inequality (SR2), not merely `Q(α)≠0`. It is not supplied for
arbitrary source words. Its proof uses the literal deposit identity U
and the actual proposed integer z, without comparing `z_t−z_s`.
Deleting the deposits removes `F₂=β_z`, so this criterion has no ghost
exclusion. No germ-independent escape time or rung-(ii) conclusion follows.

**Twin control.** On the shortcut minus lane use `z⁻=x−1` and
`ν⁺=−x`, as in section 7b's negation transport. U then gives
`F₂=(27/2)(z⁻−154/115)`, and the counterpart of (SR1) is
`(115z⁻−172)|Q(α)|≤18||Q||₁α^{3r+1}`. A positive integer depth-{2,3}
anchor has `z⁻≥4`, so its left coefficient is at least `288>251`.
The same conditional SR test therefore transports as a divergence-only
exclusion on the aperiodic pair-balanced class. It says nothing about
the twin's inhabited periodic `(110)^∞` code, which is not pair-balanced.

**Obstruction to automatic real separation from order and height.** There
are integer polynomials G_h for every `h≥0` with

    G_h(α)=243^{−h}≠0,
    G_h(0) odd,    ||G_h||₁≤135(h+1).                             (NF)

For `h=0`, take `G_0=1`. For `h≥1`, here is a finite construction. Express
1 in the form
`Σ_(k=0)^h g_k 128^k 243^{h−k}` by choosing `g_h,…,g_1` successively
in `[-121,121]` to clear the current residue modulo 243, dividing the
remainder by 243 at each step. This is possible because 128 is invertible
modulo 243. The final integer is g_0, and evaluation gives (NF)'s first
identity. Moreover

    |g_0| ≤ 243^{−h}+121α/(1−α) < 135,

and reduction of the displayed integer identity modulo 128 shows g_0
odd. Thus G_h has nonzero constant term and no factor L. For example
`G_1=59−112z` and `G_2=25+z−92z²`. These polynomials are small at the real
place and units at the 2-adic place.

Take normalized SP pairs and put `h=floor(r/2)`,
`P̃=G_h P`, `Q̃=G_h Q`. Then `Q̃(α)≠0`, their degree is at most `2r+h`,
their order is at least `3r+1`, and their total coefficient norm is at
most `135(h+1)S_r`. They still meet the general order/height budget:

    7(3r+1)−(2r+h)log₂243−log₂(135(h+1)S_r) → ∞,

because `243<256` leaves at least `r+7−O(log r)`. Nevertheless,

    |Q̃(α)| / (||Q̃||₁ α^{3r+1})
      ≤ S_r 243^{−h} α^{−(3r+1)}
      < 32 S_r 2^{−r} → 0.                                      (NF1)

For the first bound use `|Q(α)|≤||Q||₁≤S_r` and the fact that a nonzero
integer polynomial has norm at least 1. For the second use
`h≥(r−1)/2` and `log₂243<8`. Hence order, coefficient height, and
nonvanishing of Q at α do not force the real inequality needed by SR.
The transformed pairs meet the general budget; they need not meet SP's
exact degree and cubic norm limits at the same index.
The pairs in this construction have the common factor G_h; the
obstruction does not cover a criterion requiring coprime P and Q or a
different selection rule. It also does not assert vanishing of their
2-adic remainder: multiplying by G_h preserves that remainder's
nonvanishing. Its scope is the proposed automatic real lower bound.

**The surviving input.** SN removes exact denominator zeros; NF shows why
excluding those zeros alone is inadequate. What is still missing is a
choice of sufficiently many SP forms satisfying (SR2), or another direct
nonvanishing argument on a substantive class beyond QP/TW. This is a
finite-polynomial real-value selection problem. No such selection has
been proved for all pair-balanced sources, much less all P5 germs.

**A coprime obstruction within SP's exact feasible set.**
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/coprime_sp_separation_obstruction/_index|Theorem CS]]
constructs, on the fixed aperiodic Thue–Morse source, coprime integer pairs
at `r=5*2^m-1`, `m>=5`, meeting SP's exact degree, order and cubic norm
bounds. Both `Q(alpha)` and the evaluated 2-adic remainder are nonzero,
yet their SR2 ratios tend to zero. At `m>=9` they also meet the denominator
coefficient box of SP's construction. Thus coprimality alone does not
make SR2 automatic, even on that exact feasible set; a selection among
good coprime pairs remains open. The source lies outside QP and TW, but
its exclusion was already recorded on the carry lead. CS is a new proved
limitation, not a new subclass exclusion. Its proof is elementary and
does not consume U; its standing is author-recorded tier 0.

**An alternative modular selection.**
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|The sum-modulus lead]]
records that a realizer's forced value `beta_z` has denominator exactly
`115 = 243 - 128` and that `alpha = 1 (mod 115)`, so the forcing step after
(SP1) makes `115 | Q(1)` for every SP kernel polynomial inside the 2-adic
budget (Criterion SM there, tier-0 candidate, consuming U). A budgeted
kernel polynomial with `115 !| Q(1)` is therefore another sufficient
selection. Such polynomials exist without height control at infinitely
many levels for every aperiodic source word (Lemma J, via linear-complexity
jumps). What remains open is a short witness or a short set spanning the
full kernel at enough usable levels. The elementary minor bound CM gives
finite prefix bounds, but not the required asymptotic height. Proposition
EF28 supplies one full, untrapped level with no exact-SP modular witness,
so full rank and absence of a trap alone do not settle that finite-level
selection. CS's pairs themselves have `Q(1)` prime to 115: they meet SM
while failing SR2. SR, SN and NF retain their stated scopes.

**Finite evidence.** The existing exact driver checks (SR2) on its forty
selected SP witnesses, normalization margins for `r=1..64`, all 64
factors `G_h`, `h=1..64`, and the transformed order/height and real-ratio
bounds at `r=64,128,256`. A constant-coefficient perturbation must break
each factor's evaluated identity. These checks give no infinite sequence
of SR certificates, and the periodic rows are arithmetic controls only.
The two additional exact drivers check the modular criterion, jump levels,
minor bounds and EF28 certificate, and the CS construction at `m=1..9`.
They are pinned in `evidence/main.py`; their finite domains do not replace
the proofs or settle the remaining whole-class selection.

## 8. Carrier standing of the Φ-equivalence

The equivalence (P5.6)–(P5.7) holds unconditionally at the tier-0
candidate standing of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|confinement_digit_ledger]]
lead on this shell's ladder: its THEOREM D proves L647's storage
identity A1 and the B1 pinch unconditionally on every unit-gap word with
all depths `≥ 2` — this family included — via `Φ_j = R_{N_j} + S_{N_j}`
with `0 < S < 5`, `R_{N_j} ≤ 2^{N_j} − 5`, so no hypotheses-bank import
is needed. Its I.3 digit packets are exactly this page's cylinder lifts
(the weld, §6, makes that identification exact), and its I.5
finite-support criterion is the lift criterion (P5.9) in seed-digit
form. The discipline stays explicit: that lead is a sibling tier-0
candidate, so it informs, never supports — the equivalence is restated
at that standing, and no clause of this page asserts a tier through it.

## 9. Prior-art debt

The ingredients here are classical and must be cited as such: the
parity-vector/cylinder bijection (Everett; Terras; named by Lagarias), the
2-adic shift conjugacy (Bernstein–Lagarias 1996, Canad. J. Math. 48,
1154–1169), and the subgroup fact that `9` generates `1 + 8ℤ₂` (textbook). Section
7b's Padé pair is the classical Tschakaloff–Szász construction
(Tschakaloff, Math. Ann. 84 (1921); Zudilin, math.NT/0506086, at `β = 0`),
and its 2-adic instance is covered by Väänänen–Wallisser, J. Number Theory
39 (1991), Theorem 1, as recorded in §7b; no novelty is claimed for Lemma
TQ, whose self-contained proof exists so that the chain carries no import.
The composite — no uniform and no `o(log K)` prefix-length-dependent
waiting-time bound on the depth-{2,3} sub-automaton (exact, via the
steering family), with the `o(K)` question open beyond the `K ≤ 18`
census — is unpublished **on present evidence only**; the owed
reading (Bernstein–Lagarias, Wirsching, Applegate–Lagarias, Rozier) binds
before any novelty language. This page states facts and claims no novelty
until that reading is paid.

## 10. Open verification obligations

**Two-stage independent verification.** Everything on this page is
tier-0/candidate. Independent fresh-context verification would cover the
following obligations in dependency order.

**First stage — the return system and its laws.** (1) The P5
return system whole: (P5.1)–(P5.5) and the lift stream/criterion
(P5.8)–(P5.10), with the Φ-equivalence (P5.6)–(P5.7) read at its §8
carrier standing (the confinement lead informs, never supports);
(2) the uniform-waiting-time obstruction record (§2); (3) the
depth-two zero-run law (§3) with the steering counterfamily and the
finite-horizon universality record; (4) the constant-depth run
calculus (§4); (5) R10, the triadic-memory fence (its evidence leg
beside this page).

**Probes worth mounting on item (1)** (an attack decomposition): the
(P5.3)/(P5.4) transition table and its CRT joins
characterized by two structurally disjoint legs — exhaustive residue
enumeration mod 32/96 against forward simulation of the shortcut map
on `z = 2^d u` measuring `v₂(1 + 3^d u)` — any mismatch refuting the
row as stated; a no-spurious-path check of (P5.1)/(P5.2) realizing
finite P5 prefixes by an independent CRT lift and running the raw
shortcut map `x ↦ (3x+1)/2, x/2` against the block recurrence step for
step, hunting quantifier drift between every infinite path and every
finite prefix; the (P5.5) spent-output exponent re-derived by
independent modular inversion (the inverse power of 2 is exactly the
off-by-one bug class an author-side algebra could share); the (P5.9)
fine print — whether the least representative of a cylinder can fail
to realize the infinite word while sharing its first `N_J` parity
bits — plus (P5.10)'s carry-series summability at exact integer
arithmetic to `J` in the hundreds; the §8 carrier standing checked as
stated (any load-bearing use of tier-0 content inside §1 is itself a
dependency-check finding); and the §1 consequence sentences audited
one by one (the `≥ 9/8` drift bound exactly at its `d = 2` edge, the
1/8–1/16–3/16 density constants by residue count).

**Second stage — the walls, the weld, and the window (after the first
stage).** (1)–(3) the §5 instrument-fence inventory's
candidate-proof walls — the fixed-modulus 3-adic finite-memory fence
with its instrument-fence consequence, the fixed-prime affine/CRT
FIFTH wall, the finite-fiber adaptive SIXTH wall with its
coherent-tower clause — plus the SEVENTH short row (the equal-factor
collision family); (4) the two-shell weld `τ_J = H_J` (§6), the
identity both completions ride; (5) Theorem W with Lemmas S/T/T′
(§7), the endpoint-strictness clause T′ audited against the located
endpoint defect record on the evidence page; (6) Lemma TQ and THEOREM QP
(§7b) — the q-binomial order identity, the exact remainder valuation, the
clearing exponent and the rational size bounds, the zero-set arithmetic of
`ξ*`, and the THEOREM U weld — audited jointly with the carry lead's
THEOREM U resummation seam; the full parameter range including `a=0`
and the all-QP collision placement; Lemma SP's coefficient count and
the scope of its evaluation obstruction; (7) TP and TW (§7c), including the
`z=x+1` affine constant, exact valuation after a finite-prefix match,
actual-anchor size bound, and the distinction between leaving a specified
germ and leaving the P5 alphabet; (8) section 7d's exact-factor
normalization, the conditional SR inference with its still-open infinite
selection premise, and NF's bounded-coefficient real-place construction
with its explicitly limited obstruction. Every wall verdict
tests the twin and the constant-stride ghost exactly as the page's
own wall-test paragraphs do.

Dependency outward: the collision-face verification (the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]]
lead's own open verification obligations) reads the second stage's
SEVENTH-wall verdict; neither depends on the carry page's separate
verification.
