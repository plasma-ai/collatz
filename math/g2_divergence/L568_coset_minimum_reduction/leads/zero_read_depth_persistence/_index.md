---
name: g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence
desc: |
  Designated rung-scale reads do not accumulate with depth, and the
  reason is a size inequality, not a coincidence: at conductors with
  (2^{v+1} - 1) D >= 2^A no height-A state can read at its own lowest
  set bit -- a dip there needs an even quotient j >= 2 in the carry
  B = j D - x' and a carry below D/2^v, forcing x' above
  (2^{v+1} - 1) D / 2^v, while the readability clip caps x' below
  2^{A-v}.  On the posed 12-bit-head family this makes read-freeness
  generic -- 1968 of 2048 parameters are read-free at EVERY such rung,
  characterised exactly by "no set-bit gap of 7 or more above the
  lowest set bit" -- so the depth census's 100 -> 37 -> 4 -> 2 collapse
  is the principal-sheet filter (-98 of 100) and not read extinction
  (+5 reading threads of 2048).  The hypothesis is sharp: an exact
  height-84 witness at the near-critical rung (84,53) reads at its own
  lowest set bit with carry 1.  The family converse is a theorem
  (clauses 2a/2b): sub-top gap->=7 parameters read at every rung with
  D > 2^11, the 31 top-bit parameters read iff floor(Dg/2^w) is odd,
  and the four-conductor pooling is an artifact of the audit rungs.
  Tier-0 author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T22:34:59Z
updated: 2026-08-01T02:07:15Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/_index|evidence/]]: Two independent implementations of every advertised number, plus
mutation controls.  The primary battery (four legs: the exhaustive
depth census with the ambient column, the boundary-ray rows, the
mandatory-visit family tie with the all-visits recount, the
exhaustive (19,12) scope scan tied to the corpus clause-10 census,
and the gap classification with the set equality, measured converse,
minimal rung covers, and a hostile rectangle); three independent
probes (own factorisation, own Pohlig-Hellman, own CRT merge; the
eligibility identity over all 12,288 cells; the lowest-endpoint lemma
with the (84,53) counter-witness); the clause-2a/2b converse drivers
(the forced-endpoint identity with the exhaustive family accounting;
the top-endpoint parity criterion with the capstone); and seven named
mutation controls, each of which must die.  main.py dispatches all
seven drivers.

***

**Status: open.**  This lead sharpens the frontier that
[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/_index|mandatory_visit_supply_obstruction]]
opens: that lead shows the finite-local mandatory-read lower bound is zero;
this one shows *why*, and that the zero is not a boundary artifact but the
generic case.

**Coordinate.**  That of
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]],
used verbatim: at a rung `(A,K)` put `D = |2^A - 3^K|` (odd) and
`H = <2> <= (Z/DZ)^*`; for a height-`A` state `m = 2^A + R` put
`X = [D R]_{2^A}` and `b = [-X]_D`, with `B_0 = b` and
`B_{h+1} = (B_h + (B_h mod 2) D)/2`, so `B_h = [b 2^{-h}]_D`; the principal
sheets are `plus` (`b in H`), `twin` (`b in -H`) and `merged` (both).  With
`v = 6`, an endpoint `h` is a **dip** when `h >= v`, `B_h` is odd and
`2^v B_h < D` (the readability clip `h >= v` and the strict inequality are both
load-bearing), and a **read** when it is a dip whose actual tape block on
`[h-v, h]` equals `0^v 1`.  This is clause 10 of that lead read against
clause 7's `v`-bad states; only L568's **unconditional** dictionary is used,
and refuted L419 is not used anywhere.

**1. The lowest-endpoint no-dip lemma.**  Let `A >= 1`, `D` odd,
`m = 2^A + R` with `0 < R < 2^A`, and `h_0 = v_2(R)`.  Then `h_0` satisfies the
tape clause automatically, and `h_0` is a read **only if**
`(2^{v+1} - 1) D < 2^A`.  Equivalently: whenever `(2^{v+1} - 1) D >= 2^A` — at
`v = 6`, whenever `127 D >= 2^A` — **no height-`A` state reads at its own
lowest set bit.**

*Proof.*  Write `R = 2^{h_0} rho` with `rho` odd.  Then
`[D R]_{2^A} = 2^{h_0} [D rho]_{2^{A-h_0}}`, so `x' := X / 2^{h_0}` equals
`[D rho]_{2^{A-h_0}}` and is **odd** with `0 < x' < 2^{A-h_0}`.  Since
`B_{h_0} = [-X 2^{-h_0}]_D = [-x']_D`, write `B_{h_0} = j D - x'` for the unique
`j >= 1` with `0 <= j D - x' < D` (when `D` divides `x'` the carry is `0`,
even, and nothing dips).  Both `D` and `x'` are odd, so `B_{h_0}` is
odd exactly when `j` is even.  A dip needs `B_{h_0}` odd and `2^v B_{h_0} < D`,
hence `j >= 2` and `x' > 2 D - D/2^v = D (2^{v+1} - 1)/2^v`.  A read at `h_0`
needs in addition `h_0 >= v`, hence `x' < 2^{A-h_0} <= 2^{A-v}`.  Together:
`2^{A-v} > D (2^{v+1} - 1)/2^v`, i.e. `2^A > (2^{v+1} - 1) D`.  []

The tape clause holds at `h_0` because `R` has no set bit below `h_0` and
`bit_{h_0}(m) = 1`; this is the same readability clip that clause 7's `head
clip` counterexample pins.

**The hypothesis is sharp, with an exact witness.**  Across the certified
spine `(3,2), (5,3), (8,5), (19,12), (27,17), (46,29), (65,41), (84,53),
(149,94)`, the ratio `127 D / 2^A` is (to three places, rounded down)
`15.875, 19.843, 6.449, 1.732, 4.804, 3.137, 1.447, 0.265, 1.185`: the
hypothesis holds at every rung **except `(84,53)`**, and holds again at
`(149,94)`.  The failure mode is therefore **near-criticality of the rung, not
depth** — the lemma dies exactly where `|2^A - 3^K| < 2^A/(2^{v+1}-1)`.  At
`(84,53)` (`D` a 76-bit integer) the construction `x' = 2D - 1`,
`rho = [x' D^{-1}]_{2^{A-6}}`, `R = 2^6 rho` yields a height-84 state whose
lowest set bit `h_0 = 6` is a read, with carry exactly `1` (reads at
`h = 6, 35, 57`).  At every rung where the hypothesis holds the same
construction is blocked for exactly the reason the proof names: `2D-1` needs
more bits than `2^{A-v}` allows.

**2. Read-freeness is generic on the posed family.**  Take the finite family
`Q = {q : 2^11 <= q < 2^12}` with designated height-`A` states
`m_A(q) = q 2^{A-11}` (joined across rungs by actual halving).  Let
`j_0 < j_1 < ... < j_r = 11` be the set-bit positions of `q`.  Then:

- **(endpoint eligibility, exact)** `m_A(q)` can read only at
  `h = A - 11 + j` where `bit_j(q) = 1` and no set bit of `q` lies in
  `[j-6, j-1]` — for `i >= 1` that is `j_i - j_{i-1} >= 7`; for `j_0` it is
  automatic.  The predicate is a function of `q` alone, independent of `A`
  (endpoints below the readability clip `h >= v` are additionally excluded;
  on the six enumerated rungs this clips nothing above `h_0`).
- **(the criterion)** If `q > 2^11` and `j_i - j_{i-1} <= 6` for every
  `i >= 1`, then the only tape-eligible endpoint is `h_0 = A - 11 + j_0`,
  and by clause 1 it is **not a read** (for `h_0 >= v` the dip fails; for
  `h_0 < v` the clip already forbids a read).  So **`m_A(q)` is read-free at
  every rung with `127 D >= 2^A`.**  The corner `q = 2^11` — the family's
  single non-unit state, with `R = 0`, `X = 0`, `b = 0` — is read-free for
  the separate trivial reason that every carry `B_h = 0` is even, so no
  endpoint dips; clause 1 is invoked only for `q > 2^11`, where `R > 0`.

Exactly **1968 of the 2048** parameters satisfy the gap condition.  Among them
are all eleven pure-run rays `q = 2^12 - 2^{12-t}` (`t = 2..12`):
`3072, 3584, 3840, 3968, 4032, 4064, 4080, 4088, 4092, 4094, 4095`.  For
`q = 3072` the state is `3 · 2^{A-1}`, `X = 2^{A-1}`, `b = [-2^{A-1}]_D in -H`
(twin, or merged when `-1 in H`), and the two candidate endpoints fail
separately — at `h = A-1` the block is `0^6 1` but the carry is the even
integer `D-1`, and at `h = A` the block is `96`, not `64`.

**Measured converse — closed by clauses 2a and 2b.**  Over the six rungs
`(65,41), (46,29), (27,17), (19,12), (13,8), (12,7)`, all `80` parameters with a
gap `>= 7` do read somewhere, and the ambient zero-read set is **exactly** the
1968-element gap-`<=6` set.  What stands here as measurement is a theorem:
clause 2a proves that the `49` parameters whose long gap ends below the top
bit read at **every** rung with `D > 2^11`, with no rung dependence, and
clause 2b reduces the remaining `31` (long gap ending only at the top bit) to
a single parity bit — genuinely conductor-dependent, and exactly described.
The measured cover facts stand as the audit record: no single rung witnesses
all `80` (each catches only `64`–`66`), no three rungs do, and exactly two
**minimal 4-rung covers** exist — `{(65,41), (46,29), (27,17), (13,8)}` and
`{(46,29), (27,17), (19,12), (13,8)}` — with `(12,7)` in neither; clause 2a
shows the pooling lives entirely in the `31`, and clause 2b's capstone shows
it is an artifact of the six audit rungs, not of the converse.

**2a. The converse, proved off the top bit.**  Keep the family of clause 2:
`Q = {q : 2^w <= q < 2^(w+1)}` with designated states `m_A(q) = q 2^(A-w)`,
at `w = 11`.  Put

    X_0 = [D (q - 2^w)]_{2^w}   in  [0, 2^w),

and for a set bit `b` of `q` write `u = q mod 2^b`.  Then for every odd
`D > 2^w` and every `b <= w-1` that is set, tape-eligible (no set bit of `q`
in `[b-v, b-1]`), above `q`'s lowest set bit (`u >= 1`), and above the
readability clip (`s := A-w+b >= v`):

    B_s = (D u - X_0) / 2^b,

an **odd** integer in `(0, D/2^v)`.  Hence `s` **is a read** — at every such
rung, with no rung dependence whatever.

*Proof.*  Write `q = 2^w + g + u`, `g` collecting the set bits of `q` in
`[b, w-1]`, so `v_2(g) = b`.  From `X_0 = D(q - 2^w) - 2^w t`,

    D u - X_0  =  -D g + 2^w t,

and `D` odd with `v_2(g) = b <= w-1 < w` gives `v_2(D u - X_0) = b`: the
quotient is an odd integer.  It is positive (`u >= 1`, `D > 2^w > X_0`) and
`< D` (`D u - X_0 < D 2^b`).  It is the right residue: `R = (q-2^w)2^(A-w)`
gives `X = [DR]_{2^A} = 2^(A-w) X_0`, so the normalised base is
`b_0 = [-2^(A-w) X_0]_D` and `B_s = [b_0 2^(-s)]_D = [-X_0 2^(-b)]_D`;
multiplying the quotient by `2^b` returns `D u - X_0 == -X_0 (mod D)`, and it
already lies in `(0,D)`.  For the dip: tape eligibility and `u >= 1` force
`b > v` and put every set bit of `q` below `b` strictly below `b - v`, so
`u < 2^(b-v)` and

    2^v B_s = 2^v (D u - X_0) / 2^b  <  2^v D 2^(b-v) / 2^b  =  D.

The tape block at `[s-v, s]` is `0^v 1` by hypothesis.  []

**Tape eligibility does not merely permit the dip; it forces it.**  The
read-free direction of clause 1 is the `u = 0` case of the same identity: at
`q`'s lowest set bit, `v_2(X_0) = b` and `B_s = D - X_0/2^b > D - 2^(w-b)`,
so a read there needs `D(2^v - 1) < 2^(v+w-b)` — at `w = 11`, `b >= 1`,
`v = 6` that is `D < 1041`.  The two directions of the criterion are the
`u = 0` and `u >= 1` cases of one formula.

**What remains rung-dependent, exactly.**  Split the 80 gap-`>=7` parameters
by where the long gap ends:

| sub-family | count | status |
|---|---:|---|
| gap `>= 7` ending at a bit `b <= w-1` | 49 | **reads at every rung with `D > 2^w`** (above) |
| gap `>= 7` ending only at the top bit `w` | 31 | conductor-dependent; settled exactly in clause 2b |

For the 31, the endpoint is `s = A`, where `L = 1` and
`B_A = floor(D(q - 2^w)/2^w)`.  Clause 2b shows its *size* condition is
forced by the tape there too, and that the read reduces to the **parity** of
that single integer — which is genuinely conductor-dependent.  **The two
rungs that fall short are exactly the two below the hypothesis:** sub-top
parameters reading, per audit rung
`(65,41), (46,29), (27,17), (19,12), (13,8), (12,7)`, are
`49, 49, 49, 49, 46, 48`; the two short of 49 are precisely the two rungs
with `D <= 2^11` (`D = 1631` and `D = 1909`) — exactly where the hypothesis
`D > 2^w` fails.  The hypothesis is load-bearing, not cosmetic: below it,
97,256 of 401,016 forced endpoints fail the conclusion.

**Machine caps for 2a (fenced, loud).**  Verification is exhaustive over
`w in [5,11]`, `A in [w, w+6]`, and conductors comprising 60 odd values just
above `2^w`, 20 near `3 * 2^w`, 10 near `10^6`, and the exact conductors of
`(19,12)`, `(27,17)`, `(84,53)`: 46,872 forced endpoints, formula, oddness,
dip and read status all confirmed against direct recurrence simulation, zero
mismatches.  The `u = 0` branch is confirmed over 11,920,864 cells.  The
necessity sweep covers all odd `D <= 2^11` at `A in [12,19]`, `w = 11`.

**2b. The top endpoint, and the converse closed.**  Write `q = 2^w + g`,
`0 <= g < 2^w`.  Then:

1. the top endpoint `s = A` is tape-eligible **iff `g < 2^(w-v)`** (bit
   `A-j` of `m` is bit `w-j` of `q`, so the block on `[A-v, A]` is `0^v 1`
   iff bit `w` of `q` is set — true by construction — and bits
   `w-v .. w-1` of `q` vanish);
2. there `B_A = floor(D g / 2^w)`, and the dip's **size** condition is
   automatic, `2^v B_A <= 2^v D g/2^w < 2^v D 2^(w-v)/2^w = D`;
3. hence, with the clip `A >= v`,

       m_A(q) reads at A   <=>   g < 2^(w-v)  and  floor(D g / 2^w) is ODD.

**The only unforced condition at the top endpoint is a single parity bit.**
At `w = 11`, `v = 6` the top-only parameters are therefore exactly
`q = 2^11 + g` for `1 <= g <= 31` — precisely the 31 of clause 2a's split
(`g = 0` is the corner `q = 2^11`, where `B_A = 0` is even).  So clause 2's
converse is completely described, with no measurement left in it:

| sub-family | count | criterion |
|---|---:|---|
| long gap ending below the top bit | 49 | reads at every rung with `D > 2^w` (clause 2a) |
| long gap ending only at the top bit | 31 | reads iff `floor(D g / 2^w)` is odd |

The parity criterion predicts the top-endpoint reads exactly at all six
audit rungs — predicted/actual `16/16, 15/15, 17/17, 15/15, 18/18, 16/16`
at `(65,41), (46,29), (27,17), (19,12), (13,8), (12,7)` — so clause 2's
"no 3-rung cover, exactly two minimal 4-rung covers, `(12,7)` in neither"
is a statement about the parity table of `floor(D g / 2^11)` over
`g = 1..31`.

**The pooling is an artifact of the audit rungs.**  *Proposition.*  For
every odd `c` with `0 < c < 2^w/(2^(w-v) - 1)`, the conductor
`D = 2^(w+1) - c` makes **every** top-only parameter read.  *Proof.*
`floor(Dg/2^w) = 2g + floor(-cg/2^w) = 2g - ceil(cg/2^w) = 2g - 1` for
`1 <= g <= 2^(w-v) - 1`, since `0 < cg < 2^w` there.  Always odd.  []
At `w = 11, v = 6` that is the 33 conductors `D in {4031, 4033, ..., 4095}`,
each alone covering all 31; a brute-force search finds 1,584 such odd `D`
below `2 * 10^5`, smallest `4031`.  The only `|2^A - 3^K|` in
`[4031, 4095]` for `A < 200`, `K < 130` are `4093 = 2^12 - 3`,
`4087 = 2^12 - 9`, `4069 = 2^12 - 27` — coarse `K <= 3` rungs, not spine
rungs.  Scanning all S-unit conductors `D = |2^A - 3^K|` with `K <= 1000`,
`A <= 1600`, `D > 2^6`, the only conductors inside the one-conductor window
`c (2^(w-v) - 1) < 2^w` (`c = 2^(w+1) - D`, `w = bitlen(D) - 1`) are the
coarse family `D = 2^A - 3^K`, `K <= 3` (constant `c = 3^K <= 27`, every
large `A`), and eleven sporadic cells all at `w <= 8` where the window is
wide — `(1..6,5), (8,4), (9,4), (8,6), (9,6), (11,7)`.  **No
certified-spine or near-critical rung lands in the window** (checked
directly for all twenty-three, `w` from 12 to 1529), and none is close: at
every one, `c` has the same bit length as `w`.  A hit at large `w` would be
a three-term S-unit proximity event `|2^(w+1) - 2^A ± 3^K| <= 65`-class —
recorded as an observation on the scanned rectangle, no effective bound
consumed.

**Machine caps for 2b (fenced, loud).**  Clause (1) over 22,514,688
`(w,A,D,g)` cells (`w in [7,12]`, `A in [max(w,v), w+7]`, odd `D < 700`,
every `g in [0,2^w)`); clauses (2)-(3) over the 351,792 tape-eligible cells
of that sweep; the Proposition over `w in [7,13]`, every admissible odd
`c`, every top-only `g` (8,055 cells).  Zero mismatches throughout.

**Scope caution for 2a/2b (tape rigidity — filed with them, not below
them).**  Clauses 2a and 2b work because the family is **tape-rigid**: with
`R = (q - 2^w) 2^(A-w)` we get `X = 2^(A-w) X_0`, so the whole carry orbit
is determined by `X_0 = [D(q - 2^w)]_{2^w}` — a function of the tape.  The
archimedean side determines the 2-adic side, which is exactly why tape
eligibility forces the dip.  **This is a property of the family, not of the
read relation.**  For general height-`A` states the implication fails in
bulk: exhaustively over `A in [8,16]`, every residue, of 67,506
tape-eligible endpoints **40,676 do not dip** — per conductor, non-dipping
counts `9,264 (D=127)`, `8,532 (255)`, `7,693 (511)`, `6,811 (1023)`,
`5,075 (4095)`, `3,301 (40961)` — against `49/49` on the family's sub-top
non-lowest eligible endpoints.  So 2a/2b close clause 2's open converse and
**nothing wider**: they do not collapse the two-completion pinch, and they
license no supply law for general states or for actual orbits.

**3. Depth filters sheets, not reads.**  Exhaustively over `Q` at four
descending rung families:

| depth | rungs added | keyhole-admissible | zero-read (admissible) | reading threads of 2048 |
|---:|---|---:|---:|---:|
| 3 | `(19,12),(13,8),(12,7)` | 100 | 92 | 75 |
| 4 | `+(27,17)` | 37 | 33 | 79 |
| 5 | `+(46,29)` | 4 | 4 | 80 |
| 6 | `+(65,41)` | 2 | 2 | 80 |

The two surviving admissible parameters at depth six are `3072` and `3584`.
Three added rungs create **5** new reading threads out of 2048 while the
principal-sheet condition removes **98 of the 100** admissible threads: sheet
attrition outruns read attrition by a factor of about twenty.  The conditional
density `92/100, 33/37, 4/4, 2/2` is **not monotone** — it dips at depth four —
and is not ambient density; the ambient zero-read counts are
`1973, 1969, 1968, 1968`.

**4. Consequence for a supply law.**  An eventual designated-read extinction
statement on this family is false, and not by a boundary case: any gate
recovering it would have to exclude `96.1%` of the family, characterised by a
condition on the 12-bit head that is independent of the conductor, the sheet
and the depth.  What clause 1 supplies in its place is a **rung-level**
criterion — the read law's window parameter `v` meets near-criticality of the
rung at the explicit inequality `(2^{v+1} - 1)|2^A - 3^K| >= 2^A`, whose only
spine failure is `(84,53)`.  Whether the reads that clause 1 cannot exclude at
near-critical rungs are the ones a supply law needs is settled negatively at
the finite-local scope by
[[g2_divergence/L568_coset_minimum_reduction/leads/near_critical_read_supply/_index|near_critical_read_supply]]:
the `q = 3072` boundary ray recorded in clause 2 never uses clause 1's
hypothesis, so it extends into exactly the near-critical regime, and the
local supply lower bound is zero there too, under both visit quantifiers;
the surviving question is that lead's orbit-global gate obligation.

**Lens.**  Completion pair: the archimedean side is the tape (bit positions and
the 7-bit block), the 2-adic side the carry `B_h`; clause 1's inequality is
where the two prices meet, since `x' < 2^{A-v}` is archimedean and
`B = jD - x'` is 2-adic.  Sign-site: the `+1` enters through the carry, and the
sheet is computed separately on `H` and `-H` throughout — `(46,29)` is retained
as `merged` and never silently called `twin`.  Kill tests: nothing here
concludes a cycle kill, a divergence statement, or an all-orbits-home claim; an
L34 constant-stride ghost has no integer window state and no tape block, so it
cannot instantiate any certificate here; covariance has nothing to scale, since
the deciding data are an exact carry and an exact digit block.

**What is not claimed.**  No divergence, cycle, residual-class-membership,
shell-kill or Collatz implication; no asymptotic density; no statement about
orbits.  Clause 2 is about the posed 12-bit-head family with `2^{A-11}`
trailing zeros — clause 1 is general, clause 2 is not, and the family is
explicitly *not* representative of rung-scale states: at `(19,12)`, `29,650`
of the `524,287` nonzero residues read somewhere (`14,591` of them on the
keyhole cosets — the `7,955 + 6,636` reading points of
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]]
clause 10's census — the rest on other-coset or non-unit bases), and none of
the `524,287` at its lowest set bit.  The converse in clause 2 is
computational evidence on six rungs.  No claim that the completion-reading
relation is L568's residual-orbit reading — that identification fails for the
local relation, as
[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/_index|orbit_selection_functional]]
records; the standing selector witness `32984 + 2^732 + 2^926 + 2^1444`
terminates in 6646 shortcut steps with peak bit length 1445, freshly
recomputed.  Every parameter's finite-depth thread is realised by an actual
terminating orbit: the seed `q · 2^{A_top - 10}` halves through every
designated state and its odd part (below `2^12`) reaches 1 by direct
computation — for `q = 3072` this seed is `3 · 2^{A_top}`, reaching 1 in
`A_top + 5` shortcut steps.  Clause 1's mechanism (odd-times-odd parity plus a
size bound) is elementary; no novelty is claimed for the technique — what is
recorded is the exact threshold it produces and the spine table that threshold
induces.

## Adversarial standing and dependency classification

**Standing.**  Clauses 1–4 of this card have survived one independent blind
refutation cycle: an isolated fresh-context steward, charged to refute,
recomputed the lowest-endpoint pinch and its sharpness (including the
\((233,147)\) re-witness), the 1968-head tape family, and the depth rows on
its own exact-arithmetic engine, and the refutation failed on every
component.  The steward's harness is preserved runnable at the sibling
card's
[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/verify/_index|evidence/verify/]]
leg (one coupled four-leg harness covers both cards).  Clauses 2a/2b, the
measured-converse paragraph, and the clause-4 closing cross-link were
outside that docket and carry no such standing.  These are component
verdicts under the charter, not tier assertions: the card stays **tier 0**.

**Dependency classification (the steward's part-(e) finding, ruled at the
commissioning pen).**  The components consume the L568 coset dictionary and
reading-coordinate semantics at their live tier-0 standing; the
conditionality rides in-statement on the leads (no sentence asserts above
the dictionary's filed standing), so the verdicts stand as component
verdicts with the dependency noted here, and no card surgery is owed.
