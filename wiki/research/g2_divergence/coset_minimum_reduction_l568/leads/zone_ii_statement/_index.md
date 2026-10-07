---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement
desc: |
  Open lead: the dlog-anchor lattice makes the Zone-I/Zone-II
  boundary exact on the pinned transport spine, and all three
  posed statement shapes are then refuted -- the bare floor by
  exact base-rung witnesses, the spacing form by an elementary
  gap theorem holding at every rung, and the factor-two counting
  form at every spine rung beyond the two enumerated.  Records
  the exact witnesses, the killing lemmas, and the surviving
  head-count question.  Tier-0 refutation record.
tags: []
sources: []
research_state: candidate
review_status: reviewed
created: 2026-07-30T21:18:17Z
updated: 2026-10-07T20:30:02Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/_index|evidence/]]: Five exact stdlib probes for the Zone-II refutation record:
exhaustive two-rung enumeration with mutation-gated checks, a
structurally separate critical recheck, the four-rung S2
refutation certificate, exact rung-5 deep-threshold cells
killing the repaired bound, and an independent BSGS
cross-check of those cells.  main.py runs all five.

***

**Status: open.**  This lead stabilizes the Zone-II statement question by
refuting it in every posed shape and recording exactly what survives.  The
dlog-anchor coordinate below is the durable product; on it, the bare-floor,
spacing, and counting forms of the conjectured generic-offset repulsion all
have exact counterexamples, and the counting shape is provably equivalent,
in the regime that killed it, to the bare Zone-II head count the coordinate
was introduced to control.  The surviving question is stated at the end.

**Verification standing.**  An independent fresh-context adversarial pass
covered the card, the five-probe evidence tree, and the sibling
dlog-boundary paragraph: the mathematics survived on every component, two
probe surfaces were refuted-as-stated on evidence gating (exits not bound
to the printed verdicts) and are repaired in the retained tree — the grading
record with per-component verdicts, the quoted exhibit, and both graders is
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/grading_record|evidence/verify/grading_record]]
(pending acceptance; no tier asserted).

**Coordinate and dlog-anchor lattice.**  Use the pinned transport spine,
indexed from 0:

    (3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94).

At rung k write s_k = (A_k, K_k), D_k = |2^{A_k} - 3^{K_k}|,
H_k = <2> <= (Z/D_k Z)^*, and P_k = ord_{D_k}(2).  The coset index runs
over the full quotient J_k = (Z/D_k Z)^*/H_k.  A hover coset uses as origin
the first residue sigma 3^beta D_{k-1}^{-1} in the ordering sigma=+ before
sigma=-, then increasing beta; a supplemental indexed coset uses its least
positive representative.  Thus x_{k,j}(t) = [a_{k,j} 2^t]_{D_k}.  Put

    Q_k = {1}
          union {D_i > 1 : 1 <= i < k}
          union {|2^(A_i-A_{i-1}) - 3^(K_i-K_{i-1})| > 1 : 1 <= i <= k}.

For each indexed coset, Lambda^0_{k,j} consists of the dlogs of every unit
eta q 3^gamma in that coset, q in Q_k, eta in {+-1}, 0 <= gamma < K_k.
Nonunits are excluded, not assigned a dlog.  If the current step vector is
itself an earlier spine rung, also include the mediant translates
Lambda^0_{k,j} - A_{k-1}; otherwise do not (absent at (19,12), whose step
(11,7) is not a rung; present at (27,17) and at every later spine rung).
Let

    rho_k = ceil(log2(D_k D_{k-1})).

Zone I is the cyclic rho_k-neighborhood of Lambda_{k,j}; Zone II is its
complement.  The radius is the exact dyadic product scale of the
integer-lift break and is the definition of this zone boundary, not a
transport theorem.  A v-bad chain head is an offset t with x_{k,j}(t) odd
and 2^v x_{k,j}(t) < D_k; a length-W cyclic window is Zone II when every
one of its offsets is.

**The counting candidate, and its refutation.**  For 1 <= W <= rho_k let
M_{k,j}(v,W) count the starts of length-W cyclic windows lying wholly in
Zone II and containing at least one v-bad chain head.  The candidate was

    M_{k,j}(v,W) <= min(P_k, ceil(P_k W / 2^v))                    (S2)

for every spine index 3 <= k <= 8, every j in J_k,
1 <= v <= floor(log2 D_k), and 1 <= W <= rho_k -- the factor-two version of
the chain-head Poisson benchmark min(P_k, ceil(P_k W / 2^{v+1})).  **(S2)
is false.**  It holds in all 3,984 cells at (19,12) (D=7153, P=1705,
rho=17, keys 1,5,11,29, hover keys 1,11) and (27,17) (D=5077565, P=1001140,
rho=36, keys 1,7,13,73, hover keys 13,73) -- exhaustively checked by exact
integer arithmetic, twice independently -- and fails at every remaining
rung it quantifies over:

    k   D_k                        P_k = ord(2)               index  rho  x   v    cell     M >=  bound
    5   1738366812781              36215055468                48     63   7   37   (37,2)   2     1
    6   420491770248316829         3433941554912820           112    100  7   55   (55,2)   2     1
    7   40432553845953101497907    1146192361748037144810     32     134  7   72   (72,2)   2     1
    8   6658797337875234031939788887132653648015943
                                   2972579209075347833611109660239857759816
                                                              1920   218  11  138  (138,2)  2     1

At each rung the witness x is odd, a unit, and a v-bad chain head at the
deepest admissible v; the three residues x 2^{-1}, x, 2x are none of them
of the form eta q 3^gamma 2^delta with q in Q_k, eta = +-1,
0 <= gamma < K_k, |delta| <= rho_k (exhaustive finite membership check
against the anchor cover, mediant translate included), so three consecutive
offsets are Zone II; hence both length-2 windows at l(x) are wholly Zone II
and carry a v-bad head, giving M_{k,j}(v,2) >= 2, while 2^v > 2 P_k makes
the bound 1.  (x = 11 at k = 8 because 7^3 | D_8.)  The certificate needs
no discrete log, no coset enumeration, and no floating point -- only D_k
with a primality-certified factorization, the certified order P_k, and the
finite membership tests -- which is what makes a 143-bit conductor decidable
in seconds where full enumeration costs 3.6e10 states per coset already at
(46,29).

**Why two rungs could not see it.**  The bound collapses to 1 once
2^v > P_k W, while M jumps to about W as soon as one deep chain head lies
off the anchor lattice.  At (19,12) and (27,17) the unit quotient has index
4, so P_k is about D_k/4 and the only chain heads at the critical threshold
are 1, 3, 5 -- each an anchor by construction.  From (46,29) on the index
is 48, 112, 32, 1920; dozens of small odd heads sit at that threshold, and
7 and 11 are off-lattice at every rung.  Both enumerated rungs share the
invariant that decides the statement.

**The shape family is empty in the deep regime, by a lemma plus exact
data.**  Only Zone-II heads can matter to M at all: a window containing a
Zone-I head contains its Zone-I offset and is never counted.  Writing
N^II_{k,j}(v) for the number of Zone-II v-bad chain heads,

    M_{k,j}(v,W) <= W * N^II_{k,j}(v)     (unconditionally: union bound),

and for W <= v+1 the gap lemma below makes the union disjoint, so M
decomposes exactly as the sum over Zone-II heads of the number of wholly
Zone-II starts among each head's W windows.  In every deep-threshold cell
computed exactly at (46,29) the bound is attained: M = W * N^II identically
(all W = 1..63; e.g. v=36 class {7,21}: M(63) = 126; v=34 class
{11,19,33,57,99}: M(63) = 315; the mixed v=36 class {13,23}, one head Zone
I, has M(W) = W exactly -- the Zone-I head contributes zero).  So in the
deep regime the window apparatus is decoration and any cap on M in terms of
P_k, v, W alone is a cap on the Zone-II head count itself, which is the
quantity the coordinate exists to control: the counting shape is circular
there, not merely unproved.  The natural repair
min(P_k, W ceil(P_k/2^v)) is also false -- the class {7,21} at k=5, v=36
gives M(63) = 126 > 63 -- and any fixed-constant version
M <= c P_k W / 2^v needs c >= 2^138 / P_8, about 117, already at the
certified k=8 cell (v,W) = (138,2), voiding the Poisson motivation that
chose the constant.

**All three posed shapes are dead.**

- **Bare floor (S1): false.**  At D=7153 in the plus-hover coset (key 1),
  the complete census of odd chain heads below D/64 has 14 members --
  1@370, 3@1082, 9@89, 13@740, 25@261, 27@801, 35@963, 39@1452, 47@1690,
  49@1665, 73@779, 75@973, 81@1513, 105@1675 -- of which exactly four are
  Zone II: 25@261 (distance 22), 47@1690 (distance 27), 73@779 (distance
  22), 75@973 (distance 22), each beyond rho = 17.  A bare Zone-II floor at
  the D/64 threshold is false four times over at the base rung.
- **Spacing (S3): false at every rung, by a theorem.**  Two distinct v-bad
  chain heads of one coset always lie at cyclic offset distance >= v+1 (gap
  lemma below), and the floor is attained: at D=5077565, v=6, every indexed
  coset has a Zone-II pair at gap exactly 7 (key 1: 39959@1302 and
  37187@1309, with 2^1302 = 39959 and 2^1309 = 37187 mod D as direct
  certificates).  So the observed gap is the trivial floor being attained,
  and no spacing demand beyond v+1 can hold anywhere.
- **Counting (S2): false**, as tabulated above.
- **The older zone prediction is reversed:** 1@370 is exactly on the pole
  because 2^370 == 13 (mod 7153), and 35@963 is Zone I at distance 12.  The
  corrected dlog coordinate, not an offset-zero neighborhood, defines the
  zones.

**Elementary lemmas established** (all proved, elementary; tier-0,
author-recorded).  Write A_{k,j}(v) = #{y in C_{k,j} : 2^v y < D_k} and
N_{k,j}(v) for the number of v-bad chain heads in C_{k,j}.

- **Gap.**  Distinct v-bad chain heads of one coset are at cyclic offset
  distance >= v+1: a gap g <= v would give x(t') = 2^g x(t) with no modular
  reduction, hence even.  Consequently N_{k,j}(v) <= floor(P_k/(v+1)).
- **Dyadic shell.**  N_{k,j}(v) = A_{k,j}(v) - A_{k,j}(v+1), and
  sum_{v>=0} N_{k,j}(v) = P_k exactly (halving bijects the even elements
  below D_k/2^v onto the elements below D_k/2^{v+1}).  This is the
  conservation law behind the heuristic density 2^{-(v+1)}, and it
  identifies the factor 2 in (S2) as the odd/even cushion.
- **Window.**  M_{k,j}(v,W) <= min(P_k, W N_{k,j}(v)) unconditionally; and
  the sharper M_{k,j}(v,W) <= W N^II_{k,j}(v) with the exact
  disjoint-decomposition form for W <= v+1, as above.  Attained in the deep
  regime.
- **Built-in anchor-locality.**  Every unit residue eta q 3^gamma
  (q in Q_k) is at anchor distance 0, hence Zone I; in particular 1 always
  is, and 1 is a v-bad chain head for every admissible v.  So the deepest
  cells of the two-rung table have M = 0 by construction: their apparent
  slack-1 tightness is forced and carries no evidential weight.
- **Recorded dead reduction.**  The W-free hypothesis
  N_{k,j}(v) <= P_k/2^v is false as stated: it fails in 9 of the 136
  (k,j,v) rows at the enumerated rungs (deepest cells force N >= 1 while
  P_k/2^v < 1).  The surviving W-free bound is the gap lemma's.

**The surviving question.**  By the shell identity, the factor-two
head-count cap N_{k,j}(v) <= P_k/2^v on a cell follows from dyadic
initial-interval equidistribution of the coset,
|A_{k,j}(w) - P_k/2^w| <= P_k/(3 * 2^w) at w = v, v+1; no such relative
control is possible in the deep regime 2^v >~ P_k, where A is a small
integer and where the posed shapes died.  What remains of the Zone-II
statement question is therefore exactly: bound the number of Zone-II v-bad
chain heads -- equivalently, sub-period dyadic short-interval counts for
<2>-cosets mod D_k against the finite anchor inventory -- in the regime
where the interval holds only finitely many coset elements.  The fragile
regime of any windowed-minimum statement on this spine is 2^v >~ P_k, and
it is testable at every rung through (149,94) with no coset enumeration and
no discrete log, by the membership certificate above; it should be tested
before any statement of this kind is selected.

**Dictionary and transfer riders.**  The evidence rechecks on the full
two-rung family that the inverse-doubling zero run has length v_2(b_t),
that

    b_s < D/2^v  iff  v_2(b_{s-v}) >= v,

and that 33363*7153 + 2^4 = 47*5077565 with 47@1690 at the base profile.
These are consistency riders; the lead consumes no unaudited transport
package.

**Falsifier battery verdicts.**  Negation pairs every profile and its
lattice exactly, and -1 is outside <2> at both enumerated conductors
(pairs 1<->11, 5<->29 at 7153 and 1<->7, 13<->73 at 5077565): the counting
statistic is negation-covariant, a twin-safe decider that consumes no sign.
The exact 3n+5077565 creature cycle (17 odd steps; 27 states under the
shortcut map T(n) = (3n+c)/2, 44 under the raw map -- both conventions
checked) lies entirely in indexed key 1 and entirely in Zone I, so no
statement of this family excludes it.  L34's ghost has no S-unit conductor
inventory, so no divergence conclusion can ride this coordinate without an
inventory theorem.  The base conductor 7153 is L261's certified
supercritical rung, and none of the wall's F1/F2/F3 witness families is
touched.  The raw factor-one Poisson benchmark fails in 594 of the 3,984
two-rung cells, confined to the two supplemental cosets of (27,17) (286 at
key 1, 308 at key 7, v = 7..19), with maximum pre-ceiling ratio
393216/250285 (between 25/16 and 11/7) -- the two-rung data already rejected the raw
constant while admitting the factor-two version it then killed at rung 5.

**Instrument record.**  Had (S2) held, it would have given a uniform
index-carrying exceptional-set density cap M/P_k <= W/2^v + 1/P_k on
generic-zone windows -- never a pointwise floor.  Conditional on L568's
hypothesized exhaustive, bidirectional, lift-and-anchor-carrying inventory
(stated by that claim as missing, not asserted), such a cap would transfer
to the inventoried part of L528's center-gate fragment in L315's
decomposition; the inventory does not exist in the corpus, the cap permits
exceptions, and no kill follows.  The instrument's own first standing kill
test -- one exact cell with M above the factor-two bound -- is precisely
what the four-rung certificate delivers, so the instrument is dead as
posed; what survives it is the coordinate, the lemmas, and the head-count
question above.

**Per-prime and sign fences.**  This is the <2>-ledger only; powers of 3
label anchors but no <3> or joint <2,3> minimum is bounded.  The +1 enters
the pinch at the +D odd-state rebound and would have to be consumed by a
future positivity/order-coupled inventory consumer, never by an all-coset
count of this family.

**What is not claimed.**  No pointwise window minimum, inventory theorem,
divergence statement, absence of cycles, Collatz implication, asymptotic
extension, or novelty claim; and no surviving statement of the posed shape
family -- the lead records the refutation, the lemmas, and the surviving
question, not a candidate.
