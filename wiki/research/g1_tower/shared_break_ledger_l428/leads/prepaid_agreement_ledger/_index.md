---
name: research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger
desc: |
  Hop-window center law, exact through eight-hop windows: a word acts
  as m ↦ (3^D m + C)/2^A with center m* = C/(2^A − 3^D); every
  supercritical window has C > 0, hence m* < 0; contraction
  v2(f(m) − m*) = v2(m − m*) − A. The (2,1) flagship is an exact
  sign-mortality exhibit (center −1 uninhabitable; twin center +1
  inhabited). No word-uniform O(1) prepayment: the constant grows
  40 → 58 from four- to eight-hop windows.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T22:15:27Z
updated: 2026-10-07T20:48:21Z
---

# research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger

[[research/g1_tower/shared_break_ledger_l428/leads/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/_index|evidence/]]: Exhaustive odd starts below 2^16: 630,655 anchor hops, 2,326,026
windows through four hops and 4,130,036 through eight, zero failures
of the affine, center-sign, spend, and prepayment laws; both mutation
controls fire; the flagship's 4,096 residues pass ride law and spend.

***

**Status: open.**

**The ledger.** Over any consecutive anchor-hop window with word data
`(A, D, C)` (total halvings, total depth, compounded carry), the mantissa
moves by the affine law `m ↦ (3^D m + C)/2^A` with center
`m* = C/(2^A − 3^D)`, and the hop identity of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] compounds so that:

- every supercritical window (`3^D > 2^A`) has `C > 0` — the carry's
  one-sided positivity — hence `m* < 0`: supercritical windows have no
  nonnegative fixed point to settle toward;
- the map contracts 2-adically toward its center by exactly the window's
  halvings: `v2(f(m) − m*) = v2(m − m*) − A`;
- one digit is spent per clock step, and for a fixed supercritical word
  the prepayment `v2(m − m*)` exceeds `floor(log2 m)` by at most
  `ceil(log2((3^D − 2^A) + C))`.

**The flagship, an exact sign exhibit.** The `(2,1)` window (depth 2, gap
1) at residues `m ≡ 15 (mod 16)`: ride law `m' + 1 = (9/8)(m + 1)`,
three-digit spend, ride length `floor((v2(m+1) − 1)/3)`, center exactly
`−1` — uninhabitable by positive mantissas — while the sign-flipped twin's
center is `+1`, an inhabited fixed point. The H2-at-`V=1` enemy window is
sign-mortal: the datum of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] enters as
`C > 0`, and the twin flips exactly the center's side.

**The fence (what does not follow).** No word-uniform `O(1)` prepayment
bound: the exhibited constant is word-dependent and grew from 40
(four-hop windows) to 58 (eight-hop; witness `A=45, D=36,
C=3029366256395251`). Any consumer needing prepayment uniform over
unbounded window words is asking for a theorem this substrate refutes in
direction, not supports.

**What would sharpen it.** A consolidation statement (this ledger as one
affine law the break-ledger's consumers cite), or a prepayment bound in
terms the schedule carries (e.g. paid digits) rather than a uniform
constant. The center-negativity clause is the piece the supercritical
financing lane can already cite.

## Standing

**An instrument, not a route: an exact sign-mortality exhibit and a
fence record, author-recorded.** The `(2,1)` flagship's
center-`−1` uninhabitability and the no-word-uniform-`O(1)`-prepayment
fence stand as stated. Any prepayment law is an
envelope-class instrument unless it prices filler choice, so this
exhibit's fence composes with the rank-1 door's entropy-side bar
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]).
