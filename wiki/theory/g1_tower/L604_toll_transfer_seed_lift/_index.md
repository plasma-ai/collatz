---
name: theory/g1_tower/L604_toll_transfer_seed_lift
desc: |
  L604 (the toll-transfer seed-lift law): a parity prefix containing
  1^d 0^g 1^d' at time t pins H = (T^t(M)+1)/2^d to the least toll
  residue r = [3^-d(1-2^g)] mod 2^(g+d'), with exact transfer
  3^(O_t)M = 2^(t+d)(r + k 2^A) - C_t - 2^t, k >= 0, hence the seed
  floor M >= (2^(t+d)r - C_t - 2^t)/3^(O_t). Exact dichotomy: H < 2^g
  iff r < 2^g and k = 0. Inactive gaps contain no adjacent pair
  (d' >= 3). General boundary words replace 2^g-1 by the odd zero
  carry K0(v). Candidate proof. Map: T.
tags: []
sources: []
id: L604
statement: |
  THE TOLL-TRANSFER SEED-LIFT LAW (candidate proof). Map: shortcut
  `T(x) = (3x+1)/2` at odd `x`, `x/2` at even; `w_N = T^N(M) mod 2`
  the parity word. Let `M >= 1` and suppose its parity prefix
  contains `1^d 0^g 1^{d'}` beginning at time `t`, with
  `d, g, d' >= 1`. Write `T^t(M) + 1 = 2^d H` (`H` odd — the zero
  after the `d` ones pins the depth exactly), let `(O_t, C_t)` be the
  finite cylinder data defined by `2^t T^t(M) = 3^{O_t} M + C_t`
  (`O_t` the number of ones before time `t`; `C_0 = 0`,
  `C_{N+1} = 3^{w_N} C_N + w_N 2^N`), put `A = g + d'`, and let `r`
  be the least positive residue of `3^{-d}(1 − 2^g)` modulo `2^A`
  (odd, so `r >= 1`). Then there is an integer `k >= 0` such that

      H = r + k·2^A          and, exactly,
      3^{O_t} M = 2^{t+d} (r + k·2^A) − C_t − 2^t,

  and hence

      M >= (2^{t+d} r − C_t − 2^t) / 3^{O_t}.

  THE ORBIT-STATE / WORD-TOLL LIFT IS EXACT:

      H < 2^g   iff   r < 2^g and k = 0;

  if `k > 0` then `H > 2^{g+d'}`. Thus the only failure of the
  `g`-bit toll floor is the inactive least-lift face.

  ADJACENT-GAP DENSITY. For fixed `d >= 1` and `d' >= 3`, the gaps
  `g` with `r < 2^g` contain no adjacent pair, so the toll-active
  gaps (`r >= 2^g`) have lower density at least one half across
  alternative gap lengths: at least `floor(m/2)` of every `m`
  consecutive candidate gaps are toll-active.

  GENERALIZED BOUNDARY-WORD FORM. With the block `1^d v 1^{d'}` at
  time `t` — `v` a boundary word of length `h` beginning with `0` and
  containing `b` ones — the law holds verbatim with `2^g − 1`
  replaced by the odd zero carry `K_0(v) = C(v) + 2^h − 3^b` (`C(v)`
  the word's own finite carry), `A` by `h + d'`, and `r` by the least
  positive residue of `−3^{−(d+b)} K_0(v)` modulo `2^A`. [map: T]
status: proved
tier: 0
lean: Collatz.L604.claim
depends_on: []
created: 2026-07-31T23:20:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L604_toll_transfer_seed_lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L604_toll_transfer_seed_lift/evidence/_index|evidence/]]: Two exact-integer legs: four explicit schedule words (ATS0/ATS2, a
rent-style w_R, a rebuilt tower prefix w*) with the hit recurrence,
least-toll-residue identity, whole-prefix seed lift, and floor
checked on every complete run pair; and a raw-orbit audit of every
odd seed <= 2001 (28-step prefixes, brute residues) — the cylinder
identity at every step, the lift dichotomy on all four faces, and
the generalized K0(v) form on two-hop windows. Three mutation
controls must exit nonzero.

[[theory/g1_tower/L604_toll_transfer_seed_lift/verification_record|verification_record]]: Adopted verdict of record for the first independent adversarial cycle
on this card, graded accepted: refuted-as-stated on the EVIDENCE
surface alone (three ungated computed results), while the seed-lift
law, the exact four-face lift dichotomy, the adjacent-gap lemma, and
the generalized odd-K_0(v) form survived independent mathematical
attack in full and mint fidelity was clean. No tier move: tier 0 in,
tier 0 out.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the kill
program whose boundary toll this row transfers to the seed]].

## Significance

The toll congruence `H ≡ 3^{-d}(1 − 2^g) (mod 2^{g+d'})` is a
cylinder-local fact; this row's content is the exact transfer of its
order consequence back to the real seed: among a full residue class a
positive `H` is at least its least positive representative, and the
finite cylinder identity carries that Archimedean statement to
`M` — the explicit Archimedean-versus-2-adic escape from the
cylinder-coordinate pre-kill. The dichotomy then names the ONE face
on which the `g`-bit toll floor can fail (the inactive least lift:
small residue AND the orbit choosing exactly it), and the
adjacent-gap lemma kills that face across alternative gap
completions. This is the finite-scale engine
[[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605]]
consumes to build its toll-selected families.

The one-hop case `v = 0^g` (where `K_0(0^g) = 2^g − 1`) coincides
with THEOREM U on
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1,
read live) — an identification, cited and never consumed:
the proof below is self-contained, and the toll congruence and the
positive-term hit recurrence are the SAME identity, not two independent
constraints.
No dependency edge is declared: the finite cylinder identity is
re-proved below rather than imported, and L601's series carries no
weight anywhere on this card.

## Candidate proof

Rung: Candidate proof (tier 0, author-recorded; survived two
independent detached verification passes within the authoring
chain — no external tier asserted).

**(1) Finite cylinder identity.** By induction on `N`:
`2^N T^N(M) = 3^{O_N} M + C_N` with `C_0 = 0`,
`C_{N+1} = 3^{w_N} C_N + w_N 2^N`. Base `N = 0` is trivial. If
`w_N = 1`: `2^{N+1} T^{N+1}(M) = 3 · 2^N T^N(M) + 2^N =
3^{O_N + 1} M + 3 C_N + 2^N = 3^{O_{N+1}} M + C_{N+1}`. If `w_N = 0`:
`2^{N+1} T^{N+1}(M) = 2^N T^N(M) = 3^{O_N} M + C_N`. ∎

**(2) The run law (the sign-site).** For odd `x`,
`T(x) + 1 = (3x + 3)/2 = 3(x + 1)/2`, so `v_2(T(x) + 1) =
v_2(x + 1) − 1`: depth decrements by exactly one through an odd run.
With `T^t(M) + 1 = 2^d H`, iterating gives
`T^{t+j}(M) + 1 = 3^j 2^{d−j} H` for `0 <= j <= d`; at `j = d` the
run exits at `T^{t+d}(M) = 3^d H − 1`, even. The zero at position
`t + d` of the block `1^d 0^g 1^{d'}` is what makes the depth exact
and `H` odd.

**(3) The hit recurrence, positive-term.** After the `g` even steps,
`T^{t+d+g}(M) = (3^d H − 1)/2^g`; the `d'` ones that follow give
`v_2(T^{t+d+g}(M) + 1) >= d'`, so writing
`T^{t+d+g}(M) + 1 = 2^{d'} H'` (with `H'` an integer, odd exactly
when the run has length `d'`),

    2^{g+d'} H' = 3^d H + 2^g − 1,

every term positive. For a general boundary word `v` (length `h`,
`b` ones, first letter `0`), applying the carry recursion of step (1)
locally across `v` gives `2^h T^{t+d+h}(M) = 3^b T^{t+d}(M) + C(v)`,
whence

    2^{h+d'} H' = 3^{d+b} H + K_0(v),      K_0(v) = C(v) + 2^h − 3^b.

`K_0(0^g) = 2^g − 1`, and `K_0(v)` is odd: `v` begins with `0`, so
every term of `C(v)` carries a factor `2^n` with `n >= 1`, `2^h` is
even, and `3^b` is odd.

**(4) Reduction mod `2^A`.** The recurrence gives
`2^A | 3^{d+b} H + K_0(v)` with `A = h + d'`, so
`H ≡ −3^{−(d+b)} K_0(v) (mod 2^A)` — in the maximal-run case,
`H ≡ 3^{-d}(1 − 2^g) (mod 2^{g+d'})`. Hence `H = r + k·2^A` for an
integer `k`; `H >= 1` and `0 < r < 2^A` force `k >= 0`.

**(5) The transfer.** Add `2^t` to the cylinder identity at `N = t`:
`2^t (T^t(M) + 1) = 3^{O_t} M + C_t + 2^t`; the left side is
`2^{t+d} H`; substituting `H = r + k·2^A` gives the exact identity,
and `k >= 0` gives the seed floor. Positivity is used only to infer
`k >= 0`.

**(6) The dichotomy.** If `k = 0` then `H = r`, so `H < 2^g` iff
`r < 2^g`. If `k >= 1` then `H = r + k·2^A >= r + 2^A > 2^A =
2^{g+d'} > 2^g`. So `H < 2^g` iff (`r < 2^g` and `k = 0`), and
`k >= 1` strengthens the floor by replacing `r` with `r + 2^A`. The
truth of `k = 0` is not determined by the local block — it is the
orbit-state input; the dichotomy identifies, rather than hides, the
remaining interference.

**(7) Binary-block form.** Put `U = 3^{-d}` in `Z_2`, so
`r = [U(1 − 2^g)]_{2^{g+d'}}`. Write `U ≡ a + 2^g b (mod 2^{g+d'})`
with `0 <= a < 2^g`, `0 <= b < 2^{d'}`, and `c = [U]_{2^{d'}}`. Since
`2^g U ≡ 2^g c (mod 2^{g+d'})`, `r = a + 2^g [b − c]_{2^{d'}}`. Hence
`r < 2^g` iff the binary digits of `U` in positions `[g, g+d')`
repeat its digits in `[0, d')` — the exact meaning of a toll-INACTIVE
window.

**(8) Adjacent-gap lemma.** If `d' >= 3` and both windows `g` and
`g + 1` were inactive, the repeat equations at the two offsets give
`u_{g+j} = u_j = u_{g+1+j}` for `0 <= j < d'`: the digits in
positions `g, …, g + d'` are constant, and the offset-`g` equality
makes the initial `d'` digits constant too. `U` is odd, so all of
them are one; therefore `3^{-d} ≡ −1 (mod 2^{d'})`, i.e.
`3^d ≡ −1 (mod 2^{d'})` — impossible, since modulo 8 a power of 3 is
1 or 3, never 7. So no two consecutive gaps are inactive, and at
least `floor(m/2)` members of every interval of `m` consecutive
candidate gaps are toll-active. ∎

The specialization is load-bearing: the corresponding statement for
an ARBITRARY odd `U` is false when its initial digits are all one
(`U = −1` is inactive at every window — the evidence's scope guard on
[[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605]]).

**The sign-site.** The map's `+1` is what produces the odd toll: it
turns the even-step carry into `K_0(0^g) = 2^g − 1`. Deleting it is a
firing mutation — the positive residue `r`, and with it the entire
lower bound, disappears; the machine control `drop_sign_site` fails
at the first checked window.

## How to verify

The proof is on this card, self-contained. `evidence/main.py` runs
two exact-integer legs (exit 0 = green; about a minute): the schedule
leg checks the hit recurrence, the residue identity, the binary-block
repeat equivalence, the exact whole-prefix seed lift, and the floor
on every complete run pair of four explicit words; the raw-orbit leg
re-derives everything on real shortcut-T orbits of every odd seed
`<= 2001` with brute small-modulus residues — the cylinder identity
at every step, the dichotomy with all four of its faces populated,
and the generalized `K_0(v)` form on two-hop boundary windows. The
mutation contract: `--mutation drop_sign_site`,
`--mutation inverse_direction`, and `--mutation modulus_plus_one`
each corrupt one load-bearing piece of the residue law and must make
the run exit nonzero. The finite runs are evidence for the law's
identities, never the law.

**Consumed rows.** None — the proof is self-contained (the cylinder
identity, run law, and hit recurrence are proved in steps (1)–(3)).
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U is
cited only as the classical form the one-hop case coincides with.

## What this does NOT establish

This is a finite-scale lower-bound law: it proves NO divergence
statement and does not touch
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] itself — it leaves
the tower kill exactly as open as it found it. The adjacent-gap
density is a statement across ALTERNATIVE gap completions, never
along the windows of one orbit; upgrading it to the orbit-selected
gaps is exactly the universal obstruction left open. And the
dichotomy does not decide `k`: whether the orbit sits on the inactive
least-lift face is orbit-state information the local block cannot
see.

## Current standing

Proved, tier 0 — Candidate proof (tier 0, author-recorded; survived
two independent detached verification passes within the authoring
chain — no external tier asserted). The declaration named in the
`lean:` field, `Collatz.L604.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. The first independent
fresh-context cycle, on the card as it stood on 2026-08-01, returned
refuted-as-stated on the evidence surface alone; the mathematics
survived (see the verification record). A fresh-context adversarial
verification that the statement survives is still owed. Since the cycle
of 2026-08-01, the statement's adjacent-gap density clause was corrected
from "lower density at least one half in every finite interval" to
"lower density at least one half across alternative gap lengths", per
step (8) of the proof above: an odd interval such as inactive, active,
inactive has active fraction 1/3, so in every interval only the
`floor(m/2)` count holds.

## Known consumers

- [[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605]] —
  consumes the least-residue floor, the exact seed lift, and the
  adjacent-gap lemma to build its toll-selected sub-critical
  families.

## Roadmap

- [x] Statement, self-contained proof on the card, and runnable
  two-leg evidence with three firing mutation controls.
- [ ] Independent fresh-context adversarial verification. The first
  independent cycle discharged refuted-as-stated
  on the EVIDENCE surface alone: three computed results are ungated
  (`orbit_pairs`, `two_hop_pairs`, and the schedule activity
  predicate each accept deliberate corruption while printing PASS);
  the seed-lift law, lift dichotomy, adjacent-gap lemma, and
  general-`K₀(v)` form all survived the independent mathematical
  attack (see the verification record).
- [ ] OPEN ITEM (repair debt, exact shape): gate the three computed
  results with exact-vector assertions + named firing doubling/flip
  controls (the `pd_horizon_check.py` `expected_counts` pattern);
  re-run baseline green and demonstrate each control red.

**Next:**

1. Fresh-context adversarial verification of the transfer law and
   the adjacent-gap lemma.
