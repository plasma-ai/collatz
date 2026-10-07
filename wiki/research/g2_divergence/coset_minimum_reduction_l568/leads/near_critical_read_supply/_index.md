---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/near_critical_read_supply
desc: |
  At near-critical rungs — (2^{v+1} - 1)|2^A - 3^K| < 2^A — the local
  supply law fails: a universal boundary ray reads nowhere, so a supply
  law needs an orbit-global gate, sieved here: R1-R3 are jointly
  satisfiable yet carry zero R4 mass; every natural globalization
  collapses onto divergence; the surviving obligation R4-U is
  capped — lowest-endpoint read density below 2^-13, so
  near-criticality yields no mass.  Beside these, the exact (h, B, j)
  lowest-endpoint read classification.  Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T01:52:47Z
updated: 2026-10-07T20:52:21Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/near_critical_read_supply

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/near_critical_read_supply/evidence/_index|evidence/]]: The driver battery behind the near-critical supply dichotomy,
dispatched by main.py with bound exits and required verdict
lines: the CV1-clean cofinality enumerator, the lowest-endpoint
class-theorem battery, the two-quantifier thread census with
boundary-ray rows and quantifier-splitting pins, independent
no-import replays, and planted mutation controls, each measured
to move content and die.  Stdlib only; exact integers decide
every verdict; outputs are regenerate-on-demand under output/.

***

**Status: open.**  This lead settles, negatively, the question
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
poses in its closing clause: whether the reads its clause 1 cannot exclude at
near-critical rungs are the ones a supply law needs.  At the precise
finite-local scope — near-criticality of the rung plus principal-sheet local
admissibility — they are not: the supply lower bound is zero there too, under
both visit quantifiers, and the refutation is a theorem, not a census.  What
survives is sharper: any positive supply statement must add a genuinely
orbit-global gate (clause 5).  The lead also records the exact
lowest-endpoint read classification (clause 1), which names the carry
coordinate any surviving nonlocal law must act on.  On 2026-10-07 clause
8(e)'s sentence that no census at any computable rung can exhibit a
lowest-endpoint read along an actual orbit was corrected to what it is, an
expectation under the uniform-landing model: clause 6(b)'s plus/read pin is a
first-upcross landing that reads at its lowest endpoint.

**Coordinate.**  That of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/_index|endpoint_height_reach]],
used verbatim: at a rung `(A,K)` put `D = |2^A - 3^K|` (odd) and
`H = <2> <= (Z/DZ)^*`; for a height-`A` state `m = 2^A + R` (`0 < R < 2^A`)
put `X = [D R]_{2^A}` and `b = [-X]_D`, with `B_0 = b` and
`B_{s+1} = (B_s + (B_s mod 2) D)/2`, so `B_s = [b 2^{-s}]_D`.  With `v = 6`,
endpoint `s` is a **dip** when `s >= v`, `B_s` is odd and `2^v B_s < D`, and
a **read** when it is a dip whose tape block on `[s-v, s]` equals `0^v 1`.
Only L568's unconditional dictionary is used; refuted L419 is not used
anywhere.  A rung is **near-critical** when `(2^{v+1} - 1) D < 2^A` — at
`v = 6`, `127 D < 2^A` — the exact regime where
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
clause 1's hypothesis fails.

**1. The exact lowest-endpoint class theorem.**  Let `A >= 1`, `D >= 3` odd,
`m = 2^A + R`, `h = v_2(R)`, and put

```
L = 2^(A-h),   rho = R/2^h,   x = [D rho]_L,   B = [-x]_D,   j = (x+B)/D.
```

Then `x` is odd in `[1, L-1]`, `j` is a positive integer, and

```
m reads at its lowest endpoint h   iff   h >= v, j even, 0 < B < D/2^v
                                   iff   h >= v, B odd,  2^v B < D.
```

The **criterion direction is
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
clause 1's**, in the same coordinate (`x' = x`, `B_{h_0} = jD - x'`, the same
parity equivalence and automatic-tape step, the same `(84,53)` sharpness
witness below); it is restated here only so the new content composes.  New
here:

- **the biconditional packaging** (clause 1 states the necessary direction;
  its proof steps are each equivalences, and the converse is made explicit);
- **the converse parametrization**: for `h`, `1 <= B < D`, and `j >= 1` with
  `0 < jD - B < L` and `j` even iff `B` odd, the residue
  `rho = [D^{-1}(jD - B)]_L`, `R = 2^h rho` is the unique height-`A` residue
  with valuation `h` and endpoint head `B`;
- **the exact multiplicity**: with `J_h(B) = floor((L+B-1)/D)`, the number of
  represented residues at head `B` is `c_h(B) = floor(J_h(B)/2)` (`B` odd) or
  `ceil(J_h(B)/2)` (`B` even);
- **the sheet transfer**: `b = [2^h B]_D`, so in the unit case
  `b in +-H iff B in +-H` — the endpoint head sees the principal sheet;
- **the weighted keyhole mass identity**: the principal-sheet
  lowest-endpoint supply at scale `h` is exactly
  `sum_{B in (H u -H), B odd, 2^v B < D} c_h(B)` against the corresponding
  full sum — a coordinate identity, not an equidistribution assertion.

*Proof sketch (each step an equivalence).*  `X = 2^h x`; `B_h = [-x]_D`; the
tape clause at `h` is automatic for `h >= v`; `B = jD - x` with `D, x` odd
gives `B odd iff j even`; `b = [-2^h x]_D = [2^h B]_D` and multiplication by
`2^h` fixes `H`-cosets; odd `D` permutes odd residues mod `L`, which gives
the converse and the count.  []

**2. Exact evaluation at three different near-critical margins.**  The
near-critical rungs with `K <= 1000` (coprime pairs; clause 4) begin
`(84,53), (233,147), (317,200)`, with margins `2^A/D` = `478.397...`,
`137.738...`, `192.863...` — all in the band `2^{v+1} < 2^A/D < 2^{v+3}`.
With `D_84 = 3^53 - 2^84 = 40432553845953101497907` and
`D_233 = 2^233 - 3^147` (a 226-bit integer), the class theorem's counting
formula gives, before any sheet restriction:

| rung | endpoint | reading height-`A` residues | per-head multiplicity |
|---|---:|---:|---:|
| `(84,53)` | `h=6` | `947637980764525816356` | `3` |
| `(84,53)` | `h=7` | `315879326921508605452` | `1` |
| `(84,53)` | `h>=8` | `0` | — |
| `(233,147)` | `h=6` | `782933359827393401844917277564447409110759290358188704743027425756` | `1` |
| `(233,147)` | `h>=7` | `0` | — |
| `(317,200)` | `h=6` | `10815551673742116879659306526674902313317286259274220850040931552226365791233482488168451743` | `1` |
| `(317,200)` | `h>=7` | `0` | — |

The class structure changes with the margin (two readable scales at
`(84,53)`, one at the others; multiplicity 3 vs 1), so the additional rungs
are not cosmetic repeats.  The construction `x = 2D - 1` (head `B = 1`,
quotient `j = 2`) pins existence at every near-critical rung: read sets
`{6, 35, 57}` at `(84,53)`, `{6, 173}` at `(233,147)`, `{6, 123, 181}` at
`(317,200)`, each entering with carry exactly one.  Existence does not imply
supply.

For sheet-restricted sampling the factor-free census is the standing datum:
over the explicitly indexed coordinate window `0 <= t < 200000`, heads
`B = [2^t]_D` (plus) and `B = [-2^t]_D` (twin), counted with the
represented-state multiplicity `c_6(B)`, the read fractions are exactly
`4755/747461` and `4659/747448` at `(84,53)`, `1569/215289` and
`1590/215087` at `(233,147)`.  These are restricted exponent-window values,
never asymptotic densities.  A separate small-head census (`1 <= B <= 65535`)
exists in the evidence; it is **not comparable** to the exponent-window
census and must not be read beside it: at `(84,53)` the small-head window
lies entirely below the dip threshold `D/2^v`, so every odd head there reads
(plus-sheet fraction `3051/7971`, more than a third), whereas `+-2^t` heads
are spread over `[1,D)` and read at `4755/747461` (well under one percent).
The small-head census is non-load-bearing and
conditional on its embedded factor/order table (the table's products are
checked exactly in the driver; its primality entries are data); nothing
below depends on it.

**3. The universal zero-read boundary ray: the local supply law is false.**
For every `A >= 7` and every odd `D >= 3`, let `m_A = 3 * 2^(A-1)`,
`N_A = 3 * 2^A`.  Then:

1. `m_A` is a height-`A` window state whose normalized base is a unit on the
   twin (or merged) principal sheet — exponent certificate
   `b = [-2^(A-1)]_D`, no factorization needed;
2. `m_A` has no `v = 6` read: its only tape-eligible endpoint is `A-1`
   (endpoint `A` is blocked by the set bit at `A-1`; all lower positions
   have closing bit zero), and there `B_(A-1) = [-1]_D = D - 1`, **even** —
   no dip, no read;
3. the actual `T`-orbit of `N_A` visits the height-`A` window exactly once,
   at `m_A`, and reaches `1` after exactly `A + 5` shortcut steps.

So the read count is zero under **both** quantifiers — at the designated
state, and at every actual orbit visit to the required height — for every
odd conductor, in particular at every near-critical S-unit rung.  The
statement "near-criticality plus principal-sheet admissibility forces a read
at some mandatory height-`A` visit" is **false**, and not by a sporadic
counterexample: the obstruction is a universal ray.

**Provenance, stated plainly.**  The ray, its endpoint failures, and its
orbit length are already recorded on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
as the `q = 3072` pure-run ray; no novelty is claimed for the ray.  What this
clause adds: that page's read-free **criterion** is gated on
`127 D >= 2^A`, while the ray's argument never uses that hypothesis — the
ray extends into exactly the near-critical regime the criterion excludes
(verified for every odd `D`, not only near-critical ones); the
single-visit-at-`A` fact the every-actual-visit quantifier needs; and the
explicit pins at three near-critical rungs.  Because the deciding argument
is uniform in `D`, the near-critical regime was never a candidate supply
source at this local scope — the refutation does not need near-criticality,
which is the sharpest way to state it.

**Finite thread-family replay (both quantifiers, executable).**  The family
`1 <= B <= 1023`, `h = 6`, principal sheets, all parity-compatible
quotients, seeded at twice the designated state:

| rung | threads (plus/twin/merged) | designated-zero | every-visit-zero | actual visits |
|---|---:|---:|---:|---:|
| `(84,53)` | `408` (`360/48/0`) | `120` | `117` | `453` |
| `(233,147)` | `40` (`40/0/0`) | `11` | `11` | `40` |

All `448` trajectories reach `1` by direct iteration.  The two quantifiers
cannot be collapsed: exactly three `(84,53)` rows are designated-zero yet
read on a later actual visit — `(B,j) = (648,1)` and `(864,1)` (second visit
reads at endpoint `75`) and `(972,3)` (eight visits; reads at `65, 75, 40,
20`).

**4. Near-critical rungs are cofinally nonvacuous (CV1-clean).**
`log_2 3` is irrational (a rational identity would give `2^p = 3^q`,
contrary to unique factorization), so its continued-fraction convergents
`A/K` are infinite and satisfy `|K log_2 3 - A| < 1/K`.  For
`delta = K log_2 3 - A` with `|delta| <= 1`, the mean-value theorem gives
`|2^A - 3^K|/2^A = |1 - 2^delta| < 2|delta| < 2/K`, so every convergent with
`K > 254` is near-critical; `D` is odd always, and `D >= 3` for `K > 254`
since `|2^A - 3^K| = 1` has only its small classical solutions.  Convergent
denominators are unbounded and convergents are in lowest terms, so the
family is cofinal and coprime.  Only the elementary convergent theorem is
consumed; no anchored effective-irrationality input (CV1 respected).  The
CF ladder carried by L261 (tier 0; as of 2026-09-17 it read tier 2) supplies
standing context: its certified convergents include `84/53`, `485/306`,
`1054/665`.  **`(233,147)` is a semiconvergent, not a convergent**
(`233/147 = (2*84+65)/(2*53+41)`); it is
genuinely near-critical (`127 D_233 < 2^233`, exact integers), but the
cofinality proof does not produce it, and neither it nor `(317,200)` is on
L261's certified list.  Exhaustively, the **coprime** pairs with
`K <= 1000` satisfying `127 D < 2^A`, `D >= 3` are exactly fifteen:
`(84,53), (233,147), (317,200), (401,253), (485,306), (569,359), (653,412),
(737,465), (821,518), (886,559), (1054,665), (1222,771), (1287,812),
(1371,865), (1539,971)`.  Without the coprimality restriction there are
twenty-two: the seven extras — `(168,106), (252,159), (802,506), (970,612),
(1138,718), (1306,824), (1455,918)` — are all integer multiples `d(A,K)` of
coprime near-critical cells; near-criticality persists under
`(A,K) -> d(A,K)` while the margin contracts by roughly the factor `d`
(exact statement: `|1 - (3^K/2^A)^d| ~ d |1 - 3^K/2^A|` for small
deviations; the enumeration is the exact record).

**5. The L582 boundary and the surviving statement shape.**  L582
(`proved | 0`) realizes every finite nonzero parity word by a positive
integer orbit that reaches `1`, so no fixed finite parity/residue proxy can
imply divergent residual membership.  The class theorem evades L582's
finite-word scope — near-criticality is a property of the external rung
`(A,K)`, not of any finite parity word — but clause 3 shows rung
nonlocality alone is still insufficient.  Any positive supply statement that
remains possible must therefore add an orbit-global gate which

1. follows from the residual `DIV*/H1` enemy class or an all-rung coherence
   theorem;
2. is independently nonvacuous;
3. excludes the terminating boundary ray without inserting nontermination
   or the read conclusion by definition; and
4. forces the weighted small-odd-head mass of clause 1 along actual
   mandatory visits.

No such gate is constructed here, and no claim is made that one exists.
The aggregate head-density route is a lossless reformulation, not a bound:
extrapolating the exponent-window fractions would merely rename the missing
windowed-coset repulsion.

**6. The natural-gate sieve: R1–R3 are jointly satisfiable and jointly empty.**
Clause 5's obligation asks for an orbit-global predicate `G` meeting R1
(derivability from the enemy class), R2 (independent nonvacuity), R3 (structural
exclusion of the terminating boundary ray) and R4 (forcing the weighted
small-odd-head mass along actual mandatory visits). The four named natural
families each fail, and they fail in a pattern.

**(a) The dyadic first-upcross component satisfies R1–R3.** At height `A` call a
state `m` an *upcross landing* when `T(q) = m >= 2^A` for some `q < 2^A`. Then

```
    upcross landing at height A   <=>   2^A <= m < 3*2^(A-1)  and  m = 2 (mod 3),
```

the landing count is `ceil(2^(A-1)/3)`, and the odd predecessor is
`n = (2m-1)/3`. *Proof.* An even `q` gives `T(q) < 2^(A-1)`, so `q` is odd and
`2m = 3q+1`, whence `m = 2 (mod 3)` and `m <= 3*2^(A-1) - 1` (the upper endpoint
is strict). Conversely `m = 2 (mod 3)` makes `(2m-1)/3` an odd positive integer
below `2^A` mapping to `m`. The count follows from `2^A = 2 (mod 3)` for odd `A`
and `1 (mod 3)` for even `A`; both cases give `ceil(2^(A-1)/3)`. [] The
dictionary direction (`m` has an odd `T`-predecessor iff `m = 2 (mod 3)`, namely
`(2m-1)/3`) is classical predecessor-tree material; what is new is the windowed
packaging as an R1–R3 gate component with the exact inhabitation below.

R1: every orbit with `x_t -> infinity` supplies such a landing at every `A` with
`2^A > x_0`, and lands strictly above `2^A` (landing *on* `2^A` halves to 1).
R2: the component is independently inhabited by **terminating** positive-offset
witnesses `m_A^0 = 11*2^(A-3)` (`A` odd), `10*2^(A-3)` (`A` even), whose
predecessors reach 1 through `11 -> 17 -> 26 -> 13 -> 20 -> 10 -> 5 -> 8 -> 4 ->
2 -> 1`. R3: the boundary `3*2^(A-1)` is `0 (mod 3)`, so it has no odd
predecessor at all — a structural exclusion, with no nontermination inserted.

**(b) R4 fails on the component, pointwise, uniformly in the conductor.** For
every `A >= 9` and every odd `D >= 3`, the witness `m_A^0` has **no** `v = 6`
read. For even `A` the offset `R = 2^(A-2)` has one set bit, `L = 4`,
`x = [D]_4 in {1,3}`, and the head `[-x]_D` is even or zero. For odd `A`,
`R = 3*2^(A-3)` has set bits `A-2` and `A-3`; the bit at `A-2` has the set bit
`A-3` inside its six-position window, so only `h = A-3` is tape-eligible, where
`L = 8` and `x = [3D]_8 in {1,3,5,7}` is odd, making `B = D - x` even except at
`D = 5`, where `B = 3` is odd but fails `64B < D`. The boundary endpoint `h = A`
is not tape-eligible either, since `R >= 2^(A-3) > 2^(A-6)`. Hence no read. []

The failure is not an artifact of leaving the keyhole. At the near-critical rung
`(84,53)`, `D = 3^53 - 2^84 = 40432553845953101497907` with `127 D < 2^84`, four
exact terminating pins with lowest endpoint `h = 6` occupy all four
principal-sheet cells:

| sheet/outcome | landing `m` | `(B, j)` at `h=6` | sheet certificate | reads | steps to 1 |
|---|---:|---|---|---|---:|
| plus / zero | 19342813113834066795300032 | 38407155963971166382390, 5 | `b = 2^85 mod D` | none | 388 |
| twin / zero | 19416613870764430478268608 | 40432553845953101497875, 4 | `-b = 2^11 mod D` | none | 288 |
| plus / read | 25385135938253138803737152 | 1, 4 | `b = 2^6 mod D` | 6, 35, 57 | 317 |
| twin / read | 22374903516170496857582912 | 401083000670626941219, 6 | `-b = 2^299 mod D` | 6 | 358 |

The two zero pins fail for **different** reasons — head parity (`j` odd) for the
plus pin, head size for the twin pin — so no single clause of the read criterion
can be dropped without changing the conclusion. Both sides of the two-completion
pinch occur at one rung and one endpoint scale.

**(c) Every natural globalization collapses onto the enemy.** For positive
shortcut orbits, with `F` = convergence of the full actual-orbit reciprocal sum,
`U_inf` = cofinal existence of upcrosses, `P_inf` = cofinal last-exit upcrosses:

```
    F(n)      <=>  x_t -> infinity        (<= is L683, proved | 0; => elementary)
    U_inf(n)  <=>  sup_t x_t = infinity   (elementary)
    P_inf(n)  <=>  x_t -> infinity        (elementary)
```

Hence FLOOR and last-exit persistence fail R2 outright — inhabiting them *is*
exhibiting a divergent positive orbit — and cofinal-upcross fails it one notch
weaker, at a positive **unbounded** orbit (itself a counterexample to
all-orbits-home, since reaching 1 enters the bounded cycle `1, 2`). Their ray
exclusion is therefore formal, not admissible under R3's no-insertion rule.
Moreover, for **any** selection of one height-`A` state `m_A >= 2^A`,
`sum_{A >= A_0} 1/m_A <= 2^(1-A_0)`: one mandatory visit per height is
geometrically summable before any carry or tape condition is read, and the
read-free family of (b) realizes that ledger with zero reads at every odd
conductor. Scalar reciprocal data is provably not the missing arithmetic.

**(d) Bare all-rung coherence admits the wrong inverse-limit point.** The
compatible residues `n_A = 2^A - 1` are the 2-adic point `-1`, a fixed point of
the plus shortcut. Their landings `T(n_A) = 3*2^(A-1) - 1` have offset
`R = 2^(A-1) - 1`, whose bits `0 .. A-2` are all set: every endpoint has a set
bit immediately below it, the lowest endpoint is `h = 0 < v`, and the boundary
endpoint fails `R < 2^(A-v)`. So the family has **no read for any odd
conductor**, and inverse-limit consistency plus upcross geometry does not force
R4. Under sign conjugation `-1` becomes the *inhabited* positive fixed point
`+1` of the `3n-1` shortcut: any sign-blind coherence-to-read argument
transports to a real twin countermodel.

**The pattern.** R1–R3 are satisfiable — (a) does it — and satisfying them
carries **no R4 mass at all**: R3 excludes the ray while the ray's kin
(`3*2^(A-1) - 1`, and the whole `m_A^0` family) sit inside the gate and never
read. The entire weight of clause 5's obligation therefore rests on R4, which is
the open statement of clause 7.

**7. R4-U, the surviving obligation (open).** *For every positive orbit with
`x_t -> infinity`, infinitely many near-critical rungs `(A,K)` have the orbit's
actual first-upcross landing `m_A = 2^A + R_A` in a lowest-endpoint class
`h_A = v_2(R_A) >= v` whose head satisfies `B_A in H u (-H)`, `B_A` odd, and
`2^v B_A < D` — equivalently, the lowest endpoint reads, with `j_A` even.* A
single divergent orbit with only finitely many such selected cells falsifies it.
Clause 6 shows it is not a rung-local consequence and that scalar and
coherence data cannot supply it; neither decides it.

**8. The lowest-endpoint read supply: closed form, and a cap that near-criticality
cannot beat.**

*Setting.* Rung `(A,K)`, `D = |2^A - 3^K|` odd, margin `M = 2^A/D`, `v >= 1`.
Write `N_v(A,D)` for the number of height-`A` residues `R in (0, 2^A)` that read
at their own lowest endpoint `h = v_2(R)` — the cells clause 7's R4-U is about.

**(a) Two-block collapse (closed form).** With `L = 2^(A-h)`,
`Bmax = floor(D/2^v)`, and `L - 1 = q_h D + r_h` (`0 <= r_h < D`), the
multiplicity index `J_h(B) = floor((L+B-1)/D)` of clause 1 equals `q_h` for
`B <= D-1-r_h` and `q_h + 1` above, and takes no other value on `[1, Bmax]`.
Hence

```
  N_v(A,D) = sum_{h=v}^{A-1} [ n_lo(h)*floor(q_h/2) + n_hi(h)*floor((q_h+1)/2) ],
```

`n_lo(h)`, `n_hi(h)` counting the odd `B` in `[1, min(D-1-r_h, Bmax)]` and
`(D-1-r_h, Bmax]`. *Proof.* `L+B-1 = q_h D + r_h + B` and `B` sweeps an interval
of width `Bmax < D`, so `r_h + B` crosses `D` at most once, at `B = D - r_h`. []

This makes the count evaluable at any rung: the naive form needs `~D/2^(v+1)`
terms — impossible at `D ~ 2^76` — while the closed form needs `<= A` terms.

*Validation.* At all three rungs of clause 2's table the closed
form returns exactly the recorded values: at `(84,53)`,
`947637980764525816356` reading residues at `h = 6` with per-head
multiplicity `3`, `315879326921508605452` at `h = 7` with multiplicity `1`,
and `0` for `h >= 8`; at `(233,147)` and `(317,200)`, the recorded `h = 6`
counts with multiplicity `1` and `0` for `h >= 7`.  It also agrees with
residue-by-residue brute force for every odd `D < 400` with `127 D < 2^A`,
`A in [8, 20]`, and (independent implementation) on 1,939 cells
`A in [8, 18]` including every non-near-critical cell, where it returns `0`
in the no-dip regime exactly as
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
clause 1 requires.

**(b) Supply cap.** For every rung, with `bitlen(M) = floor(log2 M) + 1`,

```
  N_v(A,D) / 2^A  <  2^-(2v+1)  +  2^-(v+1)/D  +  bitlen(M) / (2^(2v+2) M).
```

*Proof.* `floor(J_h(B)/2) <= (2^(A-h) + B - 1)/(2D)`, and `floor(J_h/2) = 0`
unless `J_h >= 2`, i.e. unless `2^(A-h) > 2D - B >= D`; so only the
`<= bitlen(M)` scales `h < log2 M` contribute. Summing `2^(A-h)/(2D)` over
`h >= v` gives `2^(A-v)/D`, and the number of odd `B <= Bmax` is at most
`D/2^(v+1) + 1/2`; the product is `2^(A-2v-1)` plus the two stated corrections,
the second collecting the `(B-1)` terms over the contributing `h`. []

At `v = 6` the leading term is `2^-13`. Exactly, over **all 67** near-critical
rungs (`127 D < 2^A`, `D >= 3`) with `K <= 3000`, coprime or not (unlike
clause 4's coprime list; `A` runs to `4701`): every density is `<= 2^-13`, the
largest being `1.200514e-04 = 0.9834... * 2^-13` at `(1054, 665)` and the
smallest `3.120040...e-05 = 0.2555... * 2^-13` at `(4048, 2554)`.

**(c) Consequence — near-criticality is a dead route for R4.** A larger margin
does **not** yield read supply. `(1054,665)` has margin `22,906.8...` —
`47.8...` times `(84,53)`'s `478.397...` — yet its read density is under
double `(84,53)`'s and still sits beneath `2^-13`. The two effects cancel by
construction: a larger margin admits more endpoint scales `h` (gaining `~M`),
while the small-head clip `2^v B < D` is a fixed fraction `2^-v` of a conductor
that shrinks like `1/M`. **Any program that hopes to reach R4 by selecting
ever more near-critical rungs is refuted by (b).**

**(d) Scope caution: which censuses measure this.** By
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
clause 1, whenever `(2^(v+1) - 1) D >= 2^A` no
height-`A` state reads at its own lowest set bit; so at any rung that is **not**
near-critical, `N_v(A,D) = 0` identically and an all-endpoint read census at
that rung measures a different population. Concretely at `(19,12)`
(`D = 7153`, `127 D = 908,431 >= 524,288 = 2^19`): `N_6 = 0` by the lemma, by
the closed form, and by brute force over all `2^19` residues; the `2,242`
reading principal-sheet states there are `1,587` interior-endpoint and `655`
boundary-endpoint (`h = A`) reads and **zero** lowest-endpoint reads. Any
`(19,12)` read fraction is therefore an all-endpoint diagnostic and is **not** a
calibration of the clause-1 weighted mass.

**(e) Calibration (HEURISTIC — recorded as such, and load-bearing for nothing).**
Near-critical heights have heuristic density
`2/((2^(v+1)-1) ln2 * log2 3) = 0.0143...` in `A`; measured over this range,
`67/4701 = 0.01425...` — within `0.6%`.  The mean lowest-endpoint density
over the 67 rungs is `6.38...e-05 = 0.5228... * 2^-13`, so
`sum_{A <= X} N_6(A,D_A)/2^A` grows linearly: the measured slope is
`9.0961...e-07` per unit `A`, and the heuristic product (density x mean)
predicts `9.14...e-07`, again within `0.6%`. The series **diverges**. If —
and only if — an orbit's selected landing behaved like a uniform residue, the
divergent half of Borel–Cantelli would give infinitely many reads, i.e. R4-U.
That independence is exactly what R4-U asserts, so this is calibration and
never support. Under the same uniform-landing model, the expected read count
along one orbit's selected landings first reaches `1` near
`A ~ 1.099...e+06`, a height whose landing has `~330,000` decimal digits, so a
census that follows an orbit's landings through computable rungs is expected
to see none, and every zero-mass census in this corpus is exactly what a
`2^-13`-density event looks like from close range, evidence neither for R4-U
nor against it. This is an expectation, not an exclusion: a chosen landing
can read, as clause 6(b)'s plus/read pin at `(84,53)` does at its lowest
endpoint `h = 6`.

**(f) What a proof of R4-U must beat.** Infinitely many hits of an
adaptively selected sequence into a target of density below `2^-13` that does
not grow with near-criticality, where under (e)'s model the first expected hit
lies beyond height `10^6`. This closes, with a
stated reason, every route that works by counting at one rung, by increasing the
margin, or by finite evidence; it leaves the equidistribution-flavored imports
(the non-anchored bodies) as the only families with a target of the right shape,
and gives them a quantified target for the first time.

**Lens.**  Completion pair: the tape (bit positions, the `0^v 1` block) is
the archimedean side, the carry `B_s` the 2-adic side; the ray fails on the
2-adic side (`D-1` even) at the unique tape-eligible endpoint, while the
witness `x = 2D-1` succeeds on both.  Sign-site: the `+1` enters through the
carry recurrence `B_(s+1) = (B_s + (B_s mod 2) D)/2`; the readable witness
takes the odd carry at head `B = 1`, the ray's sole endpoint declines it at
`B = D-1` — the refutation spends the sign-site and is not a tape-only
heuristic.  Kill tests: the L34 constant-stride ghost has no positive
integer window state and cannot instantiate the ray; affine covariance has
no scaling variable in the exact residue/carry equations.  Plus and twin
sheets are computed separately throughout.  Clause 6 spends the sign-site
twice more: the `+1` of `2m = 3q + 1` puts upcross landings at `2 (mod 3)`
where the twin's sit at `1 (mod 3)`, and the read pinch reads it again in
the parity of `j`; the coherence ghost's sign conjugation (clause 6(d))
lands on the twin's inhabited fixed point, so no clause-6 verdict is
sign-blind.

**What is not claimed.**  No divergence, cycle,
residual-class-membership, shell-kill or Collatz implication; no asymptotic
density and no equidistribution; no statement about divergent orbits beyond
clause 6(c)'s elementary equivalences (each an exact restatement of
divergence or unboundedness, carrying no new orbit information) — the
ray terminates, and it refutes only the stated local law while proving a
nonlocal gate indispensable.  Clause 7's R4-U is posed, not decided, in
either direction; clause 8(e)'s calibration is heuristic and load-bearing
for nothing.  The exact counts are exact finite censuses; clause 8's exact
densities are computed for the 67 near-critical rungs with `K <= 3000`
(the cap inequality itself is proved for every rung).
Clause 4's enumeration is of coprime pairs (the stated scope); the
non-coprime extension is recorded beside it.  The general-endpoint
extension of clause 1's coordinate (every endpoint, not only the lowest) is
[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/_index|endpoint_height_reach]]'s;
the tape-rigid designated-state family and the gap-criterion converse
are
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]'s.
Cross-link
[[research/g2_divergence/coset_minimum_reduction_l568/leads/mandatory_visit_supply_obstruction/_index|mandatory_visit_supply_obstruction]]:
its finite-local zero persists at near-critical rungs, by the universal ray
rather than the three-rung family.  Cross-link
[[research/g2_divergence/coset_minimum_reduction_l568/leads/window_zone_localization/_index|window_zone_localization]]
only as the posed Zone-II question; refuted L419 is never cited as support.
Cross-link
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|confinement_digit_ledger]]
(a tier-0 lead on L528's ladder; L528 itself is open): its exact
criterion (C.4) and the orbit-global
gate crux of clauses 5–7 share one crux shape — global non-stabilization
of a plus-sign-generated deterministic carry — rendered in two different
coordinate systems, parity-time `(a_t, kappa_t)` there against
conductor-offset `(B_h, j)` with subgroup membership plus smallness here.
No bridging identity is known (search-bounded across the L568 and L528
ladders).  Open: the C.4-to-keyhole coordinate bridge, a named research
target.

**Evidence** (`evidence/`): stdlib-only dispatcher `main.py` binding twelve
drivers — near-critical rung enumerator, lowest-endpoint census,
mandatory-visit thread census, independent no-import boundary verifier, and
mutation controls (five planted mutations, each measured to move content and
exit nonzero) for clauses 1–5, plus the shared module `keyhole_common.py`;
and for clauses 6–8: the gate-sieve battery (`upcrossing_gate.py` — the
Theorem U dictionary and count, the witness grid, the `(84,53)` pins, the
exhaustive `(19,12)` census), its shared-nothing replay
(`independent_gate_verify.py`), the collapse-equivalence ray and
counterledger certificates (`gate_family_obstructions.py`), seven further
planted mutations (`gate_mutation_controls.py`), the clause-8 closed form
with the `(19,12)` read-kind split (`read_supply_density.py`), the supply
cap at all 67 near-critical rungs (`cap_bound.py`), and an independent
third-pass replay of the closed form and cap (`supply_cap_replay.py`).
The boundary and gate verifiers recompute the deciding facts from the
statements alone, importing nothing from the census drivers; every
advertised number above is reproduced by at least two independent
implementations inside this package.  Run `python3 evidence/main.py`
(bare python3; outputs land under `evidence/output/`,
regenerate-on-demand).
