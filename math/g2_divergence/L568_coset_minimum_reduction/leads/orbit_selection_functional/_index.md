---
name: g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional
desc: |
  A canonical non-lift completion-reading relation for L568 anchored
  events, and its exact boundary.  A word seed's inverse-cylinder
  tape is compared with the periodic L568 digit completion at the
  carriage/dlog phase; the resulting nonnegative score vanishes
  exactly on local completion-reading, and the score uses the
  carriage lift only to recover event identity, never as a
  threshold.  At (19,12) one positive word selects exactly the four
  recorded Zone-II v=6 closers, and that zero set is disjoint from
  the anchor lattice, from cyclic Zone I, and from the forward
  budget collar at radius rho -- so a sublevel set of a non-lift
  selector need not be budget-reachable.  The same word reaches 1,
  and current-rung sheet scores fail cross-rung coherence, so local
  completion-reading is not residual-orbit reading: a global
  admissibility gate remains necessary.  Tier-0 author-recorded.
tags: []
sources: []
status: open
created: 2026-07-31T15:48:33Z
updated: 2026-07-31T16:59:34Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/orbit_selection_functional/evidence/_index|evidence/]]: Four exact stdlib drivers: the main certificate at the recorded
rungs (the completion-reading relation and its non-lift score, the
exact (19,12) zero sublevel and its disjointness rows, the (8,5)
collision, the 13/7153 sign-site, three rung-pair transport rows,
the 6646-step terminating trajectory of the witness); a separately
implemented recurrence/carriage replay; a small-modulus sweep of
the phase and completion identities over every odd conductor up to
63; and a mutation battery whose seven content controls each exit
nonzero, including the truncated-constant F7 control.  main.py
dispatches all four.

***

**Status: open.**  This lead defines the local semantics the fourth hatch of
[[g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/_index|anchor_transport_inventory]]
item 5 asks for -- a non-lift relation deciding which anchored events a word
reads -- proves its local characterisation, exhibits an exact sublevel set that
is not budget-reachable, and then records the exact boundary at which the
relation stops being the residual-orbit reading L568's conditional clause
needs.  Every result is elementary and author-recorded; the pricing of the
sublevel escape is on
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]].

**Definitions.**  At spine rung `k` put `M = 2^A`, `D = |2^A - 3^K| > 1`,
`H = <2> <= (Z/DZ)^*`, `P = ord_D(2)`, and `D_p = D_{k-1}`.  For a parity word
`w` with 2-adic seed `nu`, write `R = [nu]_M`, `X = [DR]_M`, `b = [-X]_D`, and
consider only the unit case `gcd(b,D) = 1`.  The tape bits `eta_j` are the
binary digits of `nu`; they are orbit-side data through the cylinder identity

    eta_j = omega_j XOR (T^j([nu]_{2^j}) mod 2),

`omega_j` the demanded parity at time `j`, because `T^j` is affine on the
cylinder with odd multiplier, so the two iterates of `nu` and of its `j`-prefix
differ by an odd multiple of `floor(nu/2^j)`.  The L568 digit states of `-b/D`
are `B_0 = b`, `delta_j = B_j mod 2`, `B_{j+1} = (B_j + delta_j D)/2`.  A
three-field carriage coordinate `(y, r, lambda)` reconstructs
`u = D_p y - D r - lambda D D_p` (item 1 of `anchor_transport_inventory`, used
at its recorded tier-0 standing), from which `t = v_2(u)`, `sigma = sign(u)`,
and the anchor origin `a = [u 2^{-t} D_p^{-1}]_D` are **recovered**, never
carried.  A **typed occurrence** is such an event with an absolute tape
endpoint `h` and a digit word `xi`; it is well formed when `xi` is the L568
digit block ending at state `y`, which for a `v`-zero-run closer means
`xi = 0^v 1` with `y` odd and `2^v y < D`.

Define the coset defect `C = 0` exactly when `bH = aH`; when `C = 0` let `tau`
be the unique exponent mod `P` with `b = a 2^tau` and set the phase defect
`Phi = 0` exactly when `h = tau - t (mod P)`, with `Phi = 1` forced when
`C = 1`.  With `L` the block length and `Ham` the Hamming distance between the
seed tape block `(eta_{h-L+1}, ..., eta_h)` and `xi`, put

    S_w(e) = (L+1) C + Phi + Ham.

The **completion-reading relation** is `Read(w,e)` iff `C = Phi = Ham = 0`, so
`S_w(e) = 0` iff `Read(w,e)` -- a definition together with nonnegativity of the
three defects.  `S` is non-lift: `lambda` enters only through the identity of
`u`, and neither `|lambda|` nor any bound on it occurs in the score.

**The phase lemma (the load-bearing content).**  `2B_{j+1} = B_j + delta_j D`
gives `B_j = b 2^{-j} (mod D)`, and for a unit base every `B_j` is the
canonical representative in `(0,D)`, so a congruence upgrades to an integer
equality.  Hence

    B_h = y   <=>   bH = aH  and  h = tau - t (mod P),

and when `2^v y < D` the canonical predecessors `2y, 4y, ..., 2^v y` are all
even and below `D`, so the digit block of the recurrence ending at `h` is
exactly `0^v 1`.  Thus a zero score certifies that the L568 completion of the
word's own normalized base stands at the anchored state `y` at position `h`,
with the closer's digit word beneath it.  The relation is a rewriting of
L568's zero-run dictionary in the `(dlog offset, inverse endpoint)` coordinate,
not an independent principle.

**The normalization carry is indispensable.**  With `X = [DR]_M` and
`b = [-X]_D`,

    X/D = c - b/D,   c = (X+b)/D in Z,   X/D = R (mod 2^A),

so it is `X/D`, not generally `-b/D`, that shares the seed's low `A` digits.
A prefix identity asserted for `-b/D` is false; the relation deliberately tests
where the tape nevertheless agrees with the normalized completion.  At the
witness below `c = 1` and the normalization changes only positions `0..3`,
below every scored window.

**Exact base-rung sublevel, and what it escapes.**  At `(19,12)`: `D = 7153`,
`D_p = 13`, `P = 1705`, `a = 13^{-1} = 2201`.  The seed

    N = 32984 + 2^732 + 2^926 + 2^1444

has `R = 32984`, `X = 4952`, `b = 2201 = a` (so `tau = 0`), carry `c = 1`, and
bit length `1445`.  Exactly fourteen `v = 6` closers lie in the plus hover
coset, at offsets `89, 261, 370, 740, 779, 801, 963, 973, 1082, 1452, 1513,
1665, 1675, 1690`.  The zero sublevel of `S` for this word is **exactly**

    Z = { 261, 779, 973, 1690 },  values  25, 73, 75, 47,

the four Zone-II witnesses `zone_ii_statement` records, with inverse endpoints
`1444, 926, 732, 15`; the other ten closers score exactly `1`.  With the
`36` licensed labels of the coset, `rho = 17` (integer bracket
`2^16 < 7153 * 13 <= 2^17`), cyclic Zone I of `957` and forward collar of
`549`:

    Z is disjoint from the anchor lattice, from cyclic Zone I, and from the
    forward budget collar at radius rho; the smallest forward-collar radius
    whose collar contains Z is 28.

The minimal `|lambda|` over every licensed label is `1282391` (21 bits) at
`261`, `369328609` (29) at `1690`, `4761013214133169` (53) at `779`, and
`3847173` (22) at `973`.  So a sublevel set of a non-lift selector need not be
budget-reachable at the rung's own dyadic scale: the collar-confinement item 5
proves for lift-budgeted anchor inventories does not transfer to this
functional.  What the escape costs instead is recorded on
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]]:
the witness pays `1444` of the `1704` available tape positions in height.

**The exact boundary: local reading is not residual admissibility.**  The
integer `N` above reaches `1` in exactly `6646` steps of the map
`n -> n/2` (even), `n -> (3n+1)/2` (odd), with peak bit length `1445`.  Hence

    S_N(e) = 0  does NOT imply  DIV*(w_N), H1, or residual-enemy status,

even with all four mandatory Zone-II events licensed.  More precisely, no
selector factoring only through the carriage identity, the current-rung
coset/phase defects, and the displayed finite tape block can infer divergence
or H1 from a perfect local match: this word realises the match data and
terminates.  An L568 residual-geometry inventory must therefore add a global
admissibility gate or an all-rung orbit-state alignment; finite local
completion matching is insufficient.  This is the exact failed direction of the
ambitious reading claim, and it is the first unsupported implication in the
chain -- every later inventory, `2/3`-prime, and window-minimum statement sits
behind it.

**Collision, sign-site, and cross-rung rows.**  At the source `(8,5)`,
`(D_p, D) = (5,13)`: the labels `(q,beta) = (1,0)` and `(1,3)` give `u = 1, 27`
on the plus sheet -- both with `(y,t,lambda,sigma) = (8,0,0,+1)` and
`r = 3, 1` -- and `u = -1, -27` on the minus sheet, both `(5,0,0,-1)` with
`r = 2, 4`.  So the four-field record aliases the two labels on each sign and
the relation gives them the same license; the three-field remainder preserves
identity.  Their continuations at `D = 7153` are `2201, 2203` (plus) and
`4952, 4950` (minus), at relative dlog offset `431`
(`2201 * 2^431 = 2203 mod 7153`), while the sheet component stays equal within
each sign.  The sign-site is exact: `2^6 = -1 (mod 13)` merges the sheets,
whereas `ord_7153(2) = 1705` is odd so `-1 not in <2>` and they split; the
plus/twin scores of the word with seed `32984` change from `(0,0)` at the
merged source to `(0,1)` at the split target.  Across three recorded rung
pairs the sheet scores are

| source -> target | word seed | source base -> target base | scores |
|---|---:|---:|---|
| `(5,3) -> (8,5)`    | 217      | `1 -> 8`          | `(0,0) -> (0,0)` |
| `(8,5) -> (19,12)`  | 32984    | `12 -> 2201`      | `(0,0) -> (0,1)` |
| `(19,12) -> (27,17)`| 40104061 | `2539 -> 4758132` | `(1,1) -> (0,1)` |

The third row is an exact counterexample to automatic preservation of the
current-rung sheet selector under transport: the carriage bijection transports
event identity, but not the word's selected coset.  An all-rung inventory
needs a separate reading-chain coherence law.

**Precision.**  The only corner sign used is decided by integers,
`3^12 = 531441 > 524288 = 2^19`.  The deliberately truncated surrogate
`79/50` reverses it (`12*79 < 19*50`) and the `80/50` replacement destroys the
flip; no floating-point constant or logarithm participates in any verdict.

**What would sharpen it.**  (i) A global admissibility gate on parity words --
preferably an iff-component in `DIV*`/H1 terms -- that is not the desired
residual statement renamed; (ii) an all-rung position/coherence law for
transported occurrences, which the third rung-pair row shows is not free;
(iii) bidirectional exhaustiveness over the hover, locked-block, corner, and
kin geometries, or the first class that cannot be represented; (iv) whether the
carry index `c = (X+b)/D` should be an explicit field of the occurrence record
before any kernel statement is attempted.

**Lens.**  Completion pair: 2-adic tape against the archimedean window scale,
`Z_3` entering only through the two-prime cap of the conductor.  Transfer
identity: L568's zero-run and twin dictionaries, cited at the live row.
Sign-site: the twin dictionary -- the merge at `13` and the split at `7153` are
where the relation's `+1` is spent, and negating both sheet and event is
covariant, so no sign-blind conclusion is drawn.  Kill tests: no cycle kill,
no divergence conclusion and no all-orbits-home claim is posed, so the
twin/covariance and constant-stride falsifiers have nothing to bite; the
deciding data are coset memberships, valuations, dlog offsets and finite tape
words, with no cycle-side quantity of S-degree `<= 1`; cover-pricing is not
engaged, since one word-dependent four-point sublevel is exhibited and no
cover-and-exclude certificate is claimed; every odd conductor remains admitted
by the definition, so no kill is claimed that a creature satisfies vacuously.

**What is not claimed.**  No inventory theorem; no exhaustiveness or
bidirectionality of any orbit-relevant family; no `2/3`-prime identification;
no windowed-minimum bound; no shell kill and no Collatz implication; no claim
that this relation is L568's residual-orbit reading -- the terminating witness
refutes that identification for the local relation; no all-rung coherence; and
no statement about rungs beyond `(27,17)`.  L419's row is refuted as stated and
is not used; only the surviving zone leads are consulted.  The transport
package informed the three-field convention and is not treated as promoted
warrant.
