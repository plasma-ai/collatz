---
name: g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach
desc: |
  The non-lift selection hatch is priced, not opened: within the
  completion-reading semantics, reading a v-zero-run closer at
  inverse endpoint h forces the reading word's 2-adic seed to carry
  a one bit at position h, so a word of height l reads only inside
  ONE one-sided interval anchored at the word's own dlog phase -- a
  forward collar with |Lambda| = 1 and radius the orbit's archimedean
  height.  The height and lift budgets are provably incomparable
  (exact witnesses both ways); the reading splits into a
  residue-FORCED band inside the rung block and a surgically FREE
  band above it; and the readable catalog equals the v-bad states of
  the initial completion window, with nonemptiness decided by the
  ODD-restricted window minimum (boundary counterexamples pinned).
  Window continuity of the T-map makes dyadic-scale visits MANDATORY
  for every divergent orbit at every rung at or above its minimum
  height, and at those visits the whole read set is determined by
  the rung residue alone -- no functional, no selection freedom --
  with an exhaustive residue census at the base rung.  Tier-0
  author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T15:48:33Z
updated: 2026-07-31T16:59:34Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/_index|evidence/]]: Three exact stdlib batteries: the rung battery (endpoint forcing, the
height collar, reach, incomparability, the forced/free dichotomy, the
zone census, and the read-set/windowed-minimum identity in its correct
boundary form with both counterexample cells and a tight-threshold
cell pinned); the rung-scale census (window continuity of the T-map,
mandatory dyadic visits on whole trajectories, and the residue read
law -- exhaustive over all 2^19 residues at (19,12), documented
stride at (27,17), witness end-to-end); and five named mutation
controls, each of which must die.  main.py dispatches all three.

***

**Status: open.**  This lead prices the fourth hatch of
[[g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/_index|anchor_transport_inventory]]
item 5 -- "a non-lift selection functional deciding which anchors are
licensed".  Such a functional exists, and its licensing is confined by a
budget after all: not the integer lift, but the **archimedean height of the
reading word**.  The confinement has exactly the shape item 5's budget-reach
lemma records, with a single anchor and radius equal to the height, and its
price at the enumerated rungs is worse than the lift budget's at the rung's
own dyadic scale.  Two further facts close the loop onto orbits: dyadic-scale
visits are **mandatory** for every divergent orbit (clause 9), and at those
visits the read set carries **no freedom at all** -- it is a function of the
rung residue (clause 10).

**Coordinate.**  The coordinate is that of
[[g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/_index|zone_ii_statement]]:
at spine rung `k` write `D = D_k`, `D_p = D_{k-1}`, `P = ord_D(2)`,
`x(t) = [a 2^t]_D` for the hover-coset origin `a = D_p^{-1}`, and
`rho_k = ceil(log2(D_k D_{k-1}))`.  A word is a parity word with 2-adic seed
`nu`; `eta_j` is the binary digit of `nu` at position `j`, which is orbit-side
data through the cylinder identity `eta_j = omega_j XOR (T^j([nu]_{2^j}) mod
2)` for the demanded parity `omega_j`.  A word's **height** is
`bit_length(nu) - 1` when `nu` is a positive integer.  For the rung residue
`R = [nu]_{2^A}` put `X = [DR]_{2^A}` and the normalized base `b = [-X]_D`,
with `tau` the dlog of `b` in the coset.  A `v`-zero-run **closer** is an
offset `t` with `x(t)` odd and `2^v x(t) < D`; its **inverse endpoint** is the
canonical `h(t) = tau - t (mod P)`, and the L568 digit block ending there is
`0^v 1`.  A word **reads** the closer when its tape block at
`[h-v, h]` equals that digit word -- the completion-reading relation of
[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/_index|orbit_selection_functional]],
whose local iff and phase lemma are used here at their recorded tier-0
standing.  A typed occurrence is well formed only for `h >= v` (the digit
window must fit above position 0); this **readability clip** is load-bearing
at boundaries and is carried explicitly below.

**1. Endpoint forcing.**  If a word reads a `v`-zero-run closer at inverse
endpoint `h`, then `eta_h = 1`; hence a positive-integer seed satisfies
`height(nu) >= h`.  *Proof.*  The digit word of a closer is `0^v 1`, whose
last entry is the tape bit at position `h`; a zero Hamming defect forces
`eta_h = 1`, and a positive integer with bit `h` set has bit length at least
`h + 1`.  []  The condition is necessary, never sufficient: the `v` preceding
tape bits must also vanish.

**2. The height collar.**  For a fixed base the endpoint map
`t |-> h(t) = tau - t (mod P)` is a bijection of `Z/PZ`, so

    { t : h(t) <= l }  =  { tau - j : 0 <= j <= l },

a **single one-sided interval of exactly `l+1` offsets anchored at the word's
own phase `tau`** -- one-sided in `t` because `h >= 0`, exactly as item 5's
collar is one-sided in `m` because `m >= 0`.  With the readability clip the
closers a height-`l` word can read lie in the sub-interval
`{ tau - j : v <= j <= l }` of `l+1-v` offsets.  This is a forward collar
with `|Lambda| = 1` and radius `l`, and it is a **necessary** condition
on reading, so it upper-bounds the licensed family without licensing
anything.

**Lemma (endpoint-height reach).**  A word of height `l` reads at most
`l+1-v` of the `P_k` offsets of a coset; covering a fraction `f` of the coset
requires `l >= f P_k - 1`.  Since `P_k` is `D_k` divided by the unit-quotient
index, covering a constant fraction demands a seed of `~D_k` **bits**, an
integer of size `2^{Theta(D_k)}`.  []

**3. Exact reach at the enumerated rungs.**  At `(19,12)` (`D = 7153`,
`P = 1705`, 14 closers at `v = 6`, every cataloged endpoint `>= 15 >= v` --
the clip is vacuous at this base, checked), the closers reachable at height
`l` are

    l    19   38  100  500 1000 1444 1616
    #     1    2    3    5   11   13   14

so at the rung's own dyadic scale exactly one closer is reachable, and the
full catalogue needs height `1616`.  For comparison item 5 measures the lift
budget reaching `176, 211, 386, 962` offsets at `B = 0, 1, 255, 2^32-1`; the
height budget at `l = A = 19` reaches `20` offsets, **below the `B = 0` lift
reach**.  At `(27,17)` (`D = 5077565`, `P = 1001140`, `rho = 36`, 7826 closers
at `v = 6`, every cataloged endpoint above the rung scale) the reach is

    l     27   54  1000  10^5   P-1
    #      0    0     6   782  7826

-- nothing at all at the rung's own scale, and the deepest closer
(`y = 72269` at offset `345`) has inverse endpoint `1000795`, so no word of
height below that reads it.  The pricing therefore bites at the same rung
where item 5's lift bound starts to bite, and for the same structural reason.

**4. The two budgets are incomparable.**  The height budget is not the collar
parameterisation rewritten, which is what item 5 warns a target-indexed lift
budget `B(m)` would be.  At `(19,12)`, over all 36 licensed labels:

| closer | min lift | min height |
|---|---:|---:|
| `25@261`  | 21 bits | 1444 |
| `47@1690` | 29 bits |   15 |

The orders disagree, so neither budget dominates: the cheapest closer in lift
is the dearest in height and vice versa.  Reading is thus priced on the
**archimedean** side of the completion pair, while the lift is priced on the
2-adic/lattice side -- the two prices are independent data about the same
event.

**5. Forced and free bands.**  A base does not determine the rung residue: the
residues carrying a given base are the `~2^A/D` consecutive integers
`R_c = c - b D^{-1} (mod 2^A)` indexed by the carry `c = (X+b)/D`.  Hence

- a closer whose tape window lies **inside** the residue block (`h < A`) is
  read or not according to the residue, with no design freedom: at `(19,12)`
  exactly one closer has `h < A` (`47@1690`, `h = 15`) and **all 73 carry
  classes read it**;
- a closer whose window lies **above** the block (`h >= A + v`) is free: its
  tape bits may be prescribed without changing the residue, the numerator, or
  the base.  At `(19,12)` the remaining 13 closers all satisfy `h >= A + v`,
  and every subset of them is realised exactly by a positive-integer seed of
  the same base -- the realisable read families are the full Boolean lattice
  on 13 atoms, beside the one forced closer.

So the completion-reading relation carries orbit-side information only inside
the height collar, where it is **determined** rather than selected, and is
**arbitrary** exactly where no word of the rung's own height can reach.  Any
selection functional factoring through the tape windows of the events
inherits both halves: it defines no rung-level licensed family (the family
moves with the word), and it confines every individual word to the height
collar.

**6. Which zone a consumer reads, exactly.**
[[g2_divergence/L568_coset_minimum_reduction/leads/window_zone_localization/_index|window_zone_localization]]
records as its load-bearing unknown which zone the consumers actually read.
In this coordinate the question is finite: the read interval of a
height-`l` word is `{tau - l, ..., tau}`, so its zone status is decided by where `tau`
sits against the dlog-anchor lattice.  Censused over all `1705` phases at
`(19,12)` with `rho = 17` (cyclic Zone I of `957`):

| height `l` | interval wholly Zone I | wholly Zone II | mixed |
|---:|---:|---:|---:|
| 19  | 501 | 356 | 848 |
| 27  | 309 | 246 | 1150 |
| 40  |  57 | 100 | 1548 |
| 100 |   0 |   0 | 1705 |

At the rung's own scale `356` of `1705` phases read **only** generic offsets.
The generic zone is therefore reached by consumers in this semantics, and a
statement serving Zone I alone -- the third hatch of item 5 -- cannot serve
them.  Each individual closer has endpoint `<= l` for exactly `l+1` of the
`P` phases at height `l`, and is **readable** (`v <= h <= l`) for exactly
`l+1-v` of them, uniformly across all 14 closers at `(19,12)`.

**7. The readable catalog is a windowed-minimum statistic on this claim's
own object.**  Because `B_h` is the state of the completion recurrence at
position `h`, and reading at endpoint `h` compares the tape with the digit
block ending there, the height collar has a second description with no dlog
in it:

    { readable catalog of a base at height l }
      =  { v-bad states among B_v, ..., B_l of the completion
           of that base }

(endpoints `h in [v, l]` -- the readability clip).  The catalog is the reach
set of clause 2: the closers whose readable endpoints fit within height `l`
-- an upper bound on the read set of every individual word of the base,
never a per-word realization statement.  Inside the forced band a v-bad
catalog state is read exactly by the residues whose block matches
(clause 10), and bases exist whose rung-scale words realise no catalog
state at all (exhaustively censused at the audit rungs (13,8) and (12,7):
89 of 1392 and 112 of 1804 unit bases carry a nonempty rung-scale catalog
with no realizing residue).  The identity is exact and is checked as a set
equality at `(19,12)` for `l = 14, 15, 19, 100, 1444, 1616` (hover base),
for the bases `105` and `4672` at low heights, and at `(27,17)` for
`l = 27, 1000, 10^5`.  The catalog is nonempty exactly when the
**odd-restricted** initial-window minimum satisfies

    min{ B_h : v <= h <= l, B_h odd }  <  D / 2^v

-- the windowed coset minimum this claim's statement is about, restricted to
its odd states, with **window = the orbit's height and anchor = the orbit's
own base**, not the anchor lattice.  The unrestricted window minimum
`m(W) < D/2^v` is **necessary only**, and the boundary gap is real, with two
exact counterexamples pinned in the evidence:

- *even dip:* at `(19,12)`, hover base, `l = 14` the unrestricted minimum is
  `94 < 111 = D/2^v` -- the window dips through the even state 94 -- yet
  nothing is readable: the odd continuation `47` sits at `h = 15`, outside
  the window;
- *head clip:* base `105` carries the v-bad state `105` at endpoint
  `h = 0 < v`, where no well-formed digit window exists; its first readable
  endpoint is `h = 10`.

Measured minima (unrestricted, odd-restricted over `[v,l]`) against the
threshold `D/2^v`: at `(19,12)` (`111`) the hover base gives
`(94, 2605)` at `l = 14` and `(47, 47)` from `l = 15` on; at `(27,17)`
(`79336`) the hover base gives `(154877, 154877)` at `l = 27` and
`(6403, 6403)` at `l = 1000`.  So at `(27,17)` the rung-scale window does not
dip below the threshold at all, while at `(19,12)` it does exactly at the
forced closer.  The counts agree with the equidistribution benchmark
`l |catalogue| / P` within a factor of two wherever the count is at least 4
(13 against 11.9 and 14 against 13.3 at `(19,12)`; 6 against 7.8 and 782
against 781.7 at `(27,17)`), a consistency check on the census and not a
claim about any rung beyond the two enumerated.

**8. Consequence for the missing inventory clause.**  L568's conditional
reduction demands an inventory carrying the lift and window anchor across
every rung.  In the endpoint coordinate the carried datum is not a lift bound
but a **height/phase pair** `(l, tau)`: the events an orbit can read at rung
`k` are the readable offsets below its own phase.  That is a genuine
reduction of the licensing question to a joint statement about the base's
dlog phase and the orbit's archimedean height -- a two-completion pinch in
exactly the posed sense, with the archimedean side supplying the radius and
the 2-adic side the anchor.  Clauses 9-10 sharpen it to the rung's own
scale: heights there are not hypothetical -- they are mandatory.

**9. Dyadic-scale visits are mandatory (window continuity of T).**  For the
map `T(n) = n/2` (n even), `(3n+1)/2` (n odd) on positive integers:
`T(n) <= 2n` for every `n >= 1` with equality only at `n = 1`, and even
steps are exact halvings.  Hence a trajectory can never pass over a dyadic
window `[2^l, 2^{l+1})` without landing in it, in either direction.
*Proof.*  Up: if `m < 2^l` and the next value exceeds it, that value is
`T(m) <= 2m <= 2(2^l - 1) < 2^{l+1}`, so the first value `>= 2^l` on any
ascent lies in the window.  Down: a value below `2^{l+1}` is first reached
from `m >= 2^{l+1}` by an even step (odd steps increase), i.e. equals
`m/2 >= 2^l`.  For `3n+1 <= 4n` note `n >= 1`.  []  Consequently:

- **every** trajectory visits every dyadic window between its minimum and
  its peak;
- every **divergent** trajectory (unbounded; equivalently `m_j -> infinity`,
  since a repeated value forces eventual periodicity) visits every window
  `[2^l, 2^{l+1})` with `l` at or above its minimum height **at least once
  and at most finitely often** (values cannot repeat, so a finite window is
  visited at most `2^l` times).

A point of the window `[2^A, 2^{A+1})` has height exactly `A`.  So at every
spine rung `(A,K)` with `A` at or above the orbit's minimum height, a
divergent orbit **mandatorily presents rung-scale points** -- the height
collar of clause 2 is a constraint the orbit cannot refuse at its own scale.
This answers the question clause 8 left open, in the affirmative and
unconditionally: admissible residual orbits realise heights at the rung's
own scale at every rung above their minimum, because every positive orbit
does.  Checked exhaustively on whole trajectories, including the recorded
1445-bit terminating witness of
[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/_index|orbit_selection_functional]],
which visits all 1444 of its dyadic windows.

**10. The rung-scale read law: at scale, reading is a residue statement.**
For a height-`A` point `m = 2^A + R` (`0 <= R < 2^A`) the tape is `R`'s bits
below position `A`, the bit `1` at `A`, and nothing above.  Hence the whole
rung-`(A,K)` read set is **determined by the residue `R` alone**:

- reads live at endpoints `h in [v, A]` only (above `A` the tape is empty
  and the closing `1` cannot match);
- at `h < A` the read condition is: `R`'s digit block on `[h-v, h]` equals
  `0^v 1` AND the completion state `B_h` of the point's own base is v-bad;
  on every window untouched by the finite carry-disturbance set
  `G(R) = { j <= A : bit_j(m) != delta_j }` (the digits of `X/D = c - b/D`
  against those of `-b/D`) the two conditions coincide, so the read set IS
  the initial-window odd-dip set of clause 7 there;
- at the boundary `h = A` the read condition is `R < 2^{A-v}` (top `v` bits
  of `R` vanish; the top tape bit is the mandatory `1`) AND `B_A` v-bad;
- the free band of clause 5 is **empty**: at the rung's own scale there is
  nothing to select, for any word and any functional.

Exhaustive census over **all** `2^19` residues at `(19,12)`, `v = 6`: coset
split plus/twin/other/non-unit = `124962 / 124982 / 249936 / 24408`, with
the plus and twin counts equal to the independently computed carry-class
sums exactly; clean-window read/dip mismatches: `0`; reading points (at
least one read): `7955` plus-sheet and `6636` twin-sheet -- `14591` of the
`249944` keyhole-coset rung-scale points; multiplicity `{1: 14588, 2: 3}`
(never three); band split: `12627` forced-band only, `1962` boundary-only,
`2` both.  On the documented stride `R = 1023 s + 7` (`131072` samples) at
`(27,17)`: split `25661 / 25973 / 51740 / 27698`, reading `3310 + 3410`,
mismatches `0`, and the plus/twin sheets are split at this conductor too
(computed, not assumed).  End-to-end on the recorded witness: its
trajectory visits scale 19 exactly once -- residue `164066`, twin sheet,
and that mandatory visit **reads the twin's forced closer at `h = 15`** --
and scale 27 nine times (one visit reads); the raw tape reader and the
residue formula agree on every visit at both rungs.

**11. What this does to hatch 4 and to the demand side.**  Combining 9 and
10 with clause 7: every divergent orbit, at every rung at or above its
minimum height, mandatorily evaluates the windowed coset minimum of its own
base over the rung-scale window -- reads happen exactly at the odd dips (up
to the computable carry set `G`), whether or not anyone selects anything.
The rung-scale demand side of L568's missing inventory clause is therefore
an **exact residue statement with no functional in it**: which anchored
events an orbit reads at scale is decided by which residues its mandatory
scale-`A` visits realise.  This closes the fourth hatch at rung scale from
the opposite side of the tape-local no-go of clause 5: there, the licensed
family moves with the word; here, the word has no freedom at all.  What the
hatch leaves open is now a single question: the joint distribution of
(sheet, dip pattern) over the mandatory visits of the admissible class --
at `(19,12)` a read at scale is a `~5.8%`-of-coset-points event
(`14591/249944` measured, both sheets), so a divergent orbit reads at the
base rung's scale only if its mandatory visits land in that census slice;
everything else must be supplied by its taller points through the free
band, at the height prices of clauses 3-4.

**What would sharpen it.**  (i) The joint distribution of (sheet, residue
dip pattern) over the mandatory scale visits of an admissible residual
class -- the clause-10 census weighted by the class instead of counting all
residues; (ii) a supply law for the free band: how many closers the taller
points of a divergent orbit must read, given that its rung-scale reads are
census-rare -- this is where the reach prices of clause 3 become a demand
obligation; (iii) the same census at `(27,17)` exhaustively and beyond,
where the mediant translates enter the anchor cover; (iv) whether the
forced band's determined reading, being residue-driven, is the germ of a
transfer identity in the sign-site coordinate -- the twin lane's forced
closer is a different one, since negating the base moves `tau`; the witness
row of clause 10 (a twin-sheet forced read at the orbit's one mandatory
scale-19 visit) is the first exact instance.

**Lens.**  Completion pair: the height is the archimedean coordinate and the
endpoint the 2-adic one, and the collar couples them at every event; clause
9 is purely archimedean (window continuity), clause 10 purely 2-adic (a
residue statement), and the weld in clause 11 is exactly the two-completion
pinch.  Transfer identity: L568's zero-run dictionary, used through the
closer digit word `0^v 1`.  Sign-site: the twin dictionary -- at merge
conductors the plus and twin bases share a phase and hence a forced band; at
split conductors they do not, so the forced closer differs between the
sheets; both enumerated conductors are split (computed in the census), and
the census counts the sheets separately.  Kill tests: nothing here concludes
a cycle kill, a divergence statement, or an all-orbits-home claim, so the
twin/covariance and constant-stride falsifiers have nothing to bite; the
deciding data are digit blocks, dlog offsets and bit lengths, no cycle-side
quantity of S-degree `<= 1`; cover-pricing is not engaged, since no
cover-and-exclude certificate is claimed -- the reach lemma is an upper
bound on licensing and the census is a measurement, never an occupancy
floor.

**What is not claimed.**  No inventory theorem and no exhaustiveness or
bidirectionality statement; no `2/3`-prime identification; no
windowed-minimum bound; no divergence, cycle, or Collatz implication; no
claim that any orbit's mandatory visit reads anything -- rung-scale reading
is exactly the dip condition, which the census shows fails for about 94% of
keyhole-coset rung-scale residues at `(19,12)`; no statement about rungs
beyond `(27,17)`, where the reach and census numbers are measured (the
`(27,17)` census is a documented stride, not exhaustive), nor about
non-coprime conductor steps; no claim that the completion-reading relation
is L568's residual-orbit reading -- that identification fails for the local
relation, as
[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/_index|orbit_selection_functional]]
records with an exact terminating witness.  The height law bounds which
events a word **can** read; clause 9 makes scale visits mandatory but says
nothing about which residues they realise; sufficiency is false as stated:
`height >= h` does not produce a read.  The window-continuity mechanism of
clause 9 is textbook-elementary; no novelty is claimed for it -- what is
recorded is its weld to the reading semantics, which upgrades the height
collar from a constraint on words to one that bites every divergent orbit
at every rung.
