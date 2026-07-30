---
name: spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form
desc: |
  The tape-infinitude form: L527 with the block machinery removed.
  Divergence is exactly positional (x_N = P_N(n + S_N) exactly, so
  x_N tending to infinity is the word condition DIV*), H1 is
  positional, and L527 is equivalent to TIF*: every parity word with
  DIV* and H1 has a 2-adic seed with infinitely many nonzero binary
  digits. The single non-positional input is integrality of nu(w).
  An equivalent formulation, never a reduction.
tags: []
sources: []
status: open
created: 2026-07-30T02:40:00Z
updated: 2026-07-30T02:57:02Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/evidence/_index|evidence/]]: Exact checks for the tape-infinitude form: the affine cylinder
lifts realize their words under T with residue bit-tallies as
tabled, and the identity x_N = P_N(n + S_N) holds exactly at 120
prefixes for nine seeds with DIV* separating divergent-shaped
templates from real convergent orbits.

***

**Status: open (equivalent formulation; tier 0, author-recorded — one
non-author within-chain pass, not tier 1). Reported as a genuine iff,
never as a reduction.**

## Vocabulary

`T` the shortcut map. For a parity word `w = (ω_0, ω_1, …)` put
`O_N = Σ_{k<N} ω_k`, and let `C_N` be the cylinder carry `C_0 = 0`,
`C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`, so that any seed realizing the word
satisfies `2^N x_N = 3^{O_N} n + C_N`. The **2-adic seed** of `w` is

    ν(w) := lim_N (−C_N 3^{−O_N})  ∈ Z_2,

the limit of the cylinder residues `R_N ≡ −C_N 3^{−O_N} (mod 2^N)`; it
exists because the residues are prefix-compatible. Write

    S_N := Σ_{k<N} ω_k 2^k 3^{−O_{k+1}}   (≥ 0, positional),

so that for an integer seed `n ≥ 1`, `x_N = 3^{O_N}(n + S_N)/2^N`.

Call a property **positional** when it is a function of the parity word
alone. Write `P_N := 3^{O_N}/2^N`. Since
`C_N = Σ_{k<N} 3^{O_N − O_{k+1}} ω_k 2^k = 3^{O_N} S_N`, the cylinder
identity reads, **exactly**,

    x_N = P_N · (n + S_N),

so with `1 ≤ n < ∞` fixed and `P_N(1+S_N) ≤ x_N ≤ n·P_N(1+S_N)`:

    DIV*(w)  :≡  P_N (1 + S_N) → ∞   —  positional, and *equivalent* to
                                        divergence for every seed n ≥ 1.

`ν(w) ∈ Z_{≥0}` **iff** its binary expansion terminates — a 2-adic
integer is a non-negative rational integer exactly when it has finitely
many nonzero binary digits.

## What is positional

1. **The depth profile, pd and clearance.** The run law
   `v_2(T(x)+1) = v_2(x+1) − 1` for odd `x` makes `v_2(x_k+1)` the count
   of remaining odd steps (and `0` at even times), so `k ↦ v_2(x_k+1)`,
   hence `D3(x) = max_{k≥0}(3v_2(T^k x+1) − 2k)`, the pd predicate
   `D3(x) = 3v_2(x+1)`, and the clearance `Q = D3(x_e)`, are all
   positional. **Therefore H1 is positional.**
2. **The bank direction.** THEOREM U
   ([[g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1,
   fenced to the hop identity) gives exactly
   `m' ≤ m ⟺ (2^{d'+g} − 3^d)m ≥ 2^g − 1`, so for `m ≥ 2^g − 1` the
   direction is `sign(2^{d'+g} − 3^d)` (and the rising direction
   `2^{d'+g} < 3^d ⟹ m' > m` is unconditional in `m`) — positional,
   since `d`, `g`, `d'` are run lengths of the word. (Measured: agreement at all
   1,781,129 anchor hops over seeds `1 ≤ n < 100000`, 0 exceptions —
   the [[spine_potential/L527_g1_tower_kill/leads/post_tape_universality/_index|post_tape_universality]]
   lead carries the lemma and its evidence.) **Therefore the door's
   regime, the regime/exit classification, the exit type and the
   stretch length are positional.**
3. **Divergence.** `x_N = P_N(n + S_N)` exactly, and `P_N`, `S_N` are
   positional, so `x_N → ∞ ⟺ P_N(1+S_N) → ∞ =: DIV*(w)` — the two sides
   differ by the fixed factor `n`. **Therefore divergence is
   positional**, in the kernel's own sense (`Collatz.L529.DivergentOrbit`
   is `Tendsto … atTop atTop`, i.e. `x_N → ∞`, and `Collatz.L527.statement`
   consumes it).

## The proposition

**PROPOSITION.** Let `w` satisfy DIV*(w) and H1(w). If `ν(w)` has
finitely many nonzero binary digits then `ν(w)` is a positive integer
whose `T`-orbit is divergent and satisfies H1 — i.e. an L527
counterexample. Conversely, every L527 counterexample yields such a `w`.

*Proof.* If `ν(w)` has finitely many nonzero digits it is some
`n ∈ Z_{≥0}`; `n = 0` forces the all-even word, whose
`P_N(1+S_N) = 2^{−N} → 0`, contradicting DIV*, so `n ≥ 1`. The integer
orbit of `n` realizes `w` (the residues `R_N` are exactly `n mod 2^N`),
so it is divergent by DIV* and satisfies H1 by positionality. Conversely
a divergent H1 integer orbit `n` has DIV*(w) by the positionality of
divergence, H1(w) by positionality, and `ν(w) = n`, whose expansion
terminates. ∎

**COROLLARY (the tape-infinitude form).** **L527 is exactly:**

> **(TIF\*)** for every parity word `w` with DIV\*(w) and H1(w), the
> 2-adic seed `ν(w)` has **infinitely many** nonzero binary digits.

No class restriction: the hypothesis of L527's horn — divergence *and*
H1 — is positional in full, and the single non-positional input in the
problem is integrality of `ν(w)`.

## Why this is the right minimal form

The record-increment design (the rank-1 door's obstruction record)
sought an additive per-exit ledger whose "access" term
`I_J = Σ_{k∈J} η_k` counts newly exposed inverse-cylinder bits —
equivalently, the 1-bits of the seed inside a block. Post-tape
universality (the companion lead) shows no positional conditioning can
force `I_J ≥ 1`. TIF\* explains why in one line:

**the access payment really is there — it is paid in Z_2, not in Z.**

Exhibited exactly, by lifting the two structural templates that matter
to their cylinder residues `R_N` and reading the expansions:

| template | N | O_N | `3^O` vs `2^N` (bit margin) | bitlen `R_N` | ones(`R_N`) | ones/N |
|---|---:|---:|---:|---:|---:|---:|
| `g=1` escape, `d_i = i+2` | 60 | 52 | +22 | 58 | 33 | 0.550 |
| " | 624 | 592 | +314 | 623 | 321 | 0.514 |
| " | 2272 | 2208 | +1227 | 2271 | 1120 | 0.493 |
| record-margin forward (H1-holding) | 278 | 230 | +86 | 277 | 156 | 0.561 |
| " | 1977 | 1785 | +852 | 1976 | 1011 | 0.511 |

Both templates are DIV\* — the `3^{O_N}` over `2^N` margin already grows
without bound, and the evidence's DIV\* computation itself diverges on
both — and the cylinder residue's bitlength tracks `N` while its 1-bit
count tracks `N/2`. So the hypothetical divergent-H1 orbit's 2-adic seed
pays access at density ≈ 1/2, in full, forever; only integrality is
missing. Each lift was verified to realize its word by iterating `T`
from it.

## Lens consequence for the rank-1 door (re-aim)

Under the two-completion pinch, [[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
has been posing the bank/archimedean staircase as the R side against the
Z_2 valuation word. Item 2 of "What is positional" says that pinch is
mis-posed: **the bank is not archimedean data — it is the sign of a
word-determined integer.** The genuine R side of this door is
**integrality itself**: the finiteness of the binary expansion of
`ν(w)`. The sign-site is unchanged and explicit: the `+1` entering
`C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`, which compounds through an odd run
into the Mersenne carry `2^g − 1`.

Any instrument for this door must therefore put tape-finiteness on the
R side. Instruments that put the bank there are pricing a Z_2 quantity
twice.

## A remark on the naive form of the divergence condition

The condition `3^{O_N}/2^N → ∞` alone is *sufficient* for divergence but
not necessary: an orbit with `P_N` bounded has `S_N ≥ O_N/(3 sup P)`
growing linearly, so `x_N = P_N(n+S_N)` can still tend to infinity (at
most linearly, which forces `O_N/N → 1/log_2 3`). The exact positional
condition is DIV\*, and using it is what removes any class restriction.
Any instrument stated against the naive form silently excludes the
linear-growth corner.

## Evidence

[[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/evidence/_index|evidence]]:
`evidence/main.py` runs both checks and exits 0 — the exact affine
cylinder lifts (each lift verified to realize its word by iterating
`T`), and the identity `x_N = P_N(n + S_N)` with `P_N`, `S_N` exact
rationals from the word, checked at 120 prefixes for each of nine seeds
(0 mismatches), with DIV\* separating the divergent-shaped templates
(log_2 magnitude 51→110→234→487 and 285→622→1346→2829) from real
convergent orbits (bounded, final value below 1).

## Consumed rows

[[g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1, fenced —
the hop identity only) for the bank direction; L527's own `D3`/pd
definitions ([[spine_potential/L527_g1_tower_kill/_index|L527]]);
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s anchor
setting. The cylinder identity and the parity-vector bijection are
classical (Terras/Everett; Lagarias's 2-adic conjugacy) and are cited at
statement level, untranscribed. No novelty is claimed for any component
(standing embargo pending the scout's prior-art verdict).

## What this does NOT establish

Nothing about any divergent orbit, and nothing about L527's truth. It is
a reformulation plus a positionality analysis: it moves the fight to a
single non-positional input and says so. It is an equivalence, so it
must never be priced as a reduction; its value is that the
block/window/ledger machinery is gone and the target names its one
non-positional input.
