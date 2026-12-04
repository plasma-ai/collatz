---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin
title: "GE_bin: the ordinary binary macro exclusion remains open"
desc: "The ordinary binary macro exclusion is a restricted 243/128 ceiling stopping problem; exact shadows and paid-window tests leave it open, a route through termination certificates is excluded, and an arithmetic form is stated."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-12-04T06:52:07Z
---

# GE_bin: the ordinary binary macro exclusion remains open

***

The extra target
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|GE_bin]]
is to exclude a positive ordinary integer whose entire shortcut
parity tape is an infinite string of

$$
M_0=1101110,\qquad M_1=1110110.
$$

The current paid transport construction does not exclude such an
integer. This remains an additional explicit test of its supplier,
not a consequence of the held conditional consumers.

## Exact block problem

The two literal block maps and their guards are

$$
G_0(z)=\frac{243z+287}{128},\quad z\equiv91\pmod{128};
\qquad
G_1(z)=\frac{243z+251}{128},\quad z\equiv39\pmod{128}.
$$

The constants follow from $C_{we}=3^eC_w+e2^{|w|}$.
Each specified word gives one residue modulo 128; both the affine
numerator and its literal branches hold on the stated residue.
An infinite path from one positive integer has
$z_i\ge(243/128)^i z_0$, and the seven within-block positive
affine maps also force the full orbit to infinity.

Every odd run has length at most three, including block junctions.
Thus $d\le3$ and the full envelope is at most nine. Each block has
a run of length three; its starting clock has $D=3d=9$ and is pd.
Consequently any positive ordinary infinite block path would refute
L528. Excluding formal or rational completions, excluding one periodic
code, or proving a measure-zero statement does not exclude that path.

## What the transport route would have to pay

At a hypothetical least divergent H2 original,
[[theory/g2_divergence/L9396_paid_entry_and_adjacent_reset/_index|the proper entry is available]],
but neither the cofinal amplitude nor the eventual endpoint-insertion
guard is known, even when the source happens to have this block tape.
If a GE_bin source exists without being that global minimum, producing
one smaller divergent H2 output would not itself exclude the source:
one must also supply a descent rule for all ensuing divergent H2
originals, or a block-family-preserving descent to a smaller GE_bin
source.

The direct extra obligation is therefore an ordinary arithmetic
termination or impossibility theorem for the guarded $G_0,G_1$
recurrence on one positive initial integer. The existing source
floor and bounded source depth alone do not provide it.

The mathematical cost of trying the paid-output mechanism on this
subproblem is explicit: derive the induced seven-clock carry maps
for the same $m=n-1$, with its actual output word and ternary
denominator; then prove enough compatible returns for every possible
block continuation, and an eventual insertion allowance on that
same ordinary output. The output words cannot be chosen freely
at each block. Finite prefix lifts with new initial sources pay
different problems.

[[theory/g2_divergence/L9405_binary_macro_ceiling_dictionary/_index|The exact ceiling dictionary]]
reduces existence, after one initial macro, to one positive integer
$Y_0\equiv106\pmod{115}$ whose iterates under
$Y\mapsto\lceil243Y/128\rceil$ always have residue $0$ or $127$
modulo $128$. The [shadow analysis](ge_bin_shadows.md) identifies
ordinary exclusion with $h(L)\to\infty$, for the least positive
survivor of $L$ steps. This is an unpaid stopping theorem.
The local low-complexity and fixed-linear-filter repairs do not prove it.

[The paid common-window construction](common_windows.md) has also
been tested on literal positive macro prefixes. A fixed 86-bit source
attains level thirty with amplitude near one and a much smaller output,
but no depth certificate before source descent. Unit-carry windows
cannot supply this consumer cofinally on an infinite GE_bin source.
No ordinary exclusion, actual-source recurrence rule or bound on the
cost of proving one is supplied.

## The route through termination certificates, and where it stopped

GE_bin, and the like exclusion
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
for the blocks `110` and `101`, can each be written as the termination
of a rewriting system on numerals: nine rules that move ternary digits
to the left, and two rules for the two blocks. A certificate of the
usual kind interprets the letters by matrices over the naturals or the
arctic semiring so that every rule is weak and one block rule is
strict, deletes that rule, and repeats.

**Proved obstruction.**
[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508 (tier 0) proves that no first stage exists, for either pair, in either semiring, in any dimension and with any entries]].
Both pairs expand, and for every interpretation the proof finds actual
positive segments along which the value cannot drop by one at each use
of a block rule. The claim is author-recorded and its proof is
condensed; its card says which parts were checked by program and which
were read without being derived again. Searching larger dimensions
under the same hypotheses cannot repair the route.

**A second class, closed by a short argument.** Interpret each of the
seven symbols by a strictly increasing map g of the naturals for which
there are an integer `P >= 1` and a number s with
`g(x + P) = g(x) + s P` for every x. Interpret a string by composing
the maps of its symbols, in either order. Call a rule weak when
`[l](x) >= [r](x)` for every x, and strict when the inequality is
strict for every x.

> **Lemma.** If the rules `t0 -> 1t`, `f2 -> 1f`, `f1 -> 0t`,
> `t1 -> 2f`, `L1 -> Lff` and one block rule of either pair are weak,
> then the maps of `f, t, 0, 1, 2` are the identity. So no block rule
> is strict.

*Proof.* The number s is the slope `lim g(x)/x`. A strictly increasing
map of the naturals has slope at least 1, slopes multiply under
composition, and a weak rule needs the slope of its left side to be at
least that of its right side. Write `s_a` for the slope of the symbol
a. The rule `t0 -> 1t` gives `s_0 >= s_1` and `f2 -> 1f` gives
`s_2 >= s_1`. The product of `f1 -> 0t` and `t1 -> 2f` gives
`s_1^2 >= s_0 s_2`. So the three digits have one slope `tau`, and then
those two rules give `s_f = s_t`, say `beta`. The rule `L1 -> Lff`
gives `tau >= beta^2`. The block rule gives `beta^3 >= tau^2` for the
first pair and `beta^7 >= tau^5` for the second. So `beta^3 >= beta^4`
or `beta^7 >= beta^10`, and since `beta >= 1` both slopes are 1.

A strictly increasing map with `g(x + P) = g(x) + P` is a translation
`x -> x + c` with `c >= 0`: its P increments over one period are each
at least 1 and sum to P. So the five letters are translations, by
`c_f, c_t, c_0, c_1, c_2`. The same rules give `c_0 >= c_1`,
`c_2 >= c_1` and `2 c_1 >= c_0 + c_2`, so the digits have one weight
`tau'`, and then `c_f = c_t`, say `beta'`. The rule `L1 -> Lff` gives
`tau' >= 2 beta'`, because the map of `L` is strictly increasing. The
block rule gives `3 beta' >= 2 tau'` or `7 beta' >= 5 tau'`, because
the map of `R` is. So `3 beta' >= 4 beta'` or `7 beta' >= 10 beta'`,
and all five weights are 0. Both sides of a block rule are then the
map of `R`. ∎

The reason is the one behind L13508: three binary letters are worth
less than two ternary digits, so a block raises the value and no
measure of this kind can fall. Two remarks on scope. The lemma uses
one block rule, where the affine interpretations of L13508 need both.
And it treats both markers as maps. If the left marker is a constant,
so that only well-formed numerals are compared, the rule `L1 -> Lff`
no longer gives `tau >= beta^2`, and the case is not closed here.
*Report:* this is the class of the quasi-periodic interpretations of
Zantema and Waldmann (2007); the corpus has not read that paper, and
the lemma is about the class as defined above.

*Report:* the dichotomy preprint held in the library
([[../library/nashida_2026_termination_certificate_dichotomy/_index|its card]])
was reported to class both pairs as entangled and to exclude
certificates for such maps under positivity hypotheses that L13508
does not need. The corpus has not read that preprint, and L13508 does
not use it.

**What is left is arithmetic.** Take one pair, with blocks
`z -> (a z + b_j)/Q` on one residue class each, `Q = 2^q`. A word u of
j blocks is followed by one residue `r_u` modulo `Q^j`, and the start
`r_u + Q^j t` ends at `c_u + a^j t`. That end follows a second word v
of j blocks exactly when `t` is `a^(-j) (r_v - c_u)` modulo `Q^j`. So
the least positive start of the 2j blocks `uv` is below `Q^j` exactly
when `c_u = r_v` modulo `Q^j`. Call j a **disjoint cut** when no two
words of j blocks have `c_u = r_v` modulo `Q^j`. At a disjoint cut no
positive integer below `Q^j` starts 2j blocks.

> **Disjoint cuts (open).** For each of the two pairs, infinitely many
> j are disjoint cuts.

For a pair, infinitely many disjoint cuts give its case of
[[theory/spine_potential/L10884_aligned_language_small_representative/_index|L10884]],
with the constant 2 and `H = q j - 1`, and so exclude its infinite
positive paths. For the pair of L9960 the cuts are taken in the native
coordinate, with the maps `(9x + 5)/8` and `(9x + 7)/8`.

*Computed*
([[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence/_index|check 9 of L13508's evidence]]):
every `j <= 14` is a disjoint cut for both pairs. The least start of 2j
blocks, divided by `Q^j`, is not monotone in j: for the pair of L9960
it is 113, 42 and 5 at `j = 5, 6, 7`, the same start 11090041 serving
12 and 14 blocks. So an induction on j that carries a growing margin
is not available.

A fixed periodic word gives no small starts at large j. For a period
with map `(A x + B)/M`, the identity for `J_j` in the next section
shows that h repetitions force `M^h` to divide `(A - M) x + B`.

*Reports,* none verified by the corpus:

- the cuts were found disjoint at every j up to 53 for the pair of
  L9960 and up to 59 for the pair of GE_bin;
- a sufficient condition was stated in terms of a count of near
  collisions between the two residue sets, with a signed exponential
  sum that would give it. The same sum with absolute values was
  reported to grow exponentially, so an estimate would have to use
  cancellation; and the counts were reported to fit a model of random
  translates with a thin margin.

- the count of that condition, with its constants. A second reader
  judged the implication correct as written and computed the table.
  For the pair of L9960 and the pair of GE_bin, in that order, take
  `(p, Q, gamma) = (9, 8, 1)` or `(243, 128, 9)`,
  `n = 2 ceil(4j/5)` or `2 ceil(3j/5)`, `h = min(n, 2 ceil(9j/16))`,
  `m = (n - h)/2`, `M = Q^n` and
  `w_i = -gamma (p - Q) Q^i p^(-i-1)` modulo M. For a binary array
  `S_0, ..., S_n` and a non-zero array T in `{-1, 0, 1}^m` put
  `t_(h+2k) = T_k`, `t_(h+2k+1) = -T_k` and `t_i = 0` for `i < h`.
  `I_j` is the number of pairs made of
  `D = sum (S_(i+1) - S_i) w_i` and `N = sum t_i w_i` for which the
  digits `S_(i+1) - S_i + t_i` take both signs and `D + N` is within
  H of 0 modulo M, where H is `2^floor(j/32)` times
  `ceil((8^j + 6)/16)` or `ceil((13225 * 128^j + 19780)/512)`. At
  every large j that is not a disjoint cut,
  `I_j >= 2 (floor(j/64) - t_0 + 1)(2^m - 1)` with `t_0 = 18` or 4.
  So `liminf I_j/(j 2^m) < 1/32` gives infinitely many disjoint cuts.
  Computed, and not rerun: for the first pair and `j <= 52`, `I_j` is
  32, 32, 144, 32, 128, 128, 32 at `j = 27, 28, 30, 32, 40, 45, 52`
  and 0 elsewhere; for the second pair and `j <= 58` it is
  2, 2, 6, 2, 6, 2 at `j = 16, 23, 30, 33, 35, 40` and 0 elsewhere.
  The quotient `I_j/(j 2^m)` exceeds `1/32` at `j = 30` for the first
  pair and at `j = 16, 23, 30, 35` for the second, at cuts that are
  disjoint: one count above the threshold does not make a collision.
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_cut_tests|A neighbouring page reports three further tests that a cut passes when it is not disjoint, with their arguments: a count of residues whose continued fractions have a convergent from below before a large digit, a cube of sums in a set of integers, and small gaps on circles at `floor(j/64) + 1` periods; a second reader judged that each implication stands]].

*Report on rational followers, not derived here; a second reader
judged and repaired it.* A statement about these block maps on
rationals with odd denominator must allow families of small height.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|The page on blocks at the pole -5 reports, for both pairs, a rational that follows exactly `P (P + 2)` blocks and then stops, of height at most `gamma p^(2P + 1)` in the coordinate with `Q y' = p y + (p - Q) gamma e`, where gamma is 1 for the pair of L9960 and 9 for the pair of GE_bin; and for the pair of L9960 a second family outside the interval of the periodic points]].
For large P the first `P^2` states of that rational lie inside the
interval, so a floor for rationals that is linear in the number of
blocks is false there. The repaired report needs gamma to be odd, and
it uses only that a rational has one path forwards: a rational can
have two predecessors. The values of the family are not integers, and
they exclude no orbit and no disjoint cut.

**What would reopen the route through certificates.** A certificate
outside the scope of L13508: one that is not weak on all nine
transports, that labels the letters by more context, that uses another
ordered algebra, or that orients the system differently. Within the
scope there is nothing left to search.

*Reported search outside that scope; computed, the programs are not in
the repository and the figures were not rerun.* A first stage was
looked for in three classes that L13508 does not cover, for both
pairs: an interpretation that is weak on the nine transports and on
both block rules and strict on one block rule. Two classes are other
ordered algebras: max-plus with negative entries allowed, every first
offset finite and at least 0; and min-plus with entries from 0 up, in
which every symbol has a finite top-left entry or a finite first
offset. A rule is weak when every entry of its left side is at least
that of its right side, and strict when, in addition, every entry of
the first row is larger on the left or infinite on both sides. The
control is the contracting pair `fffR -> 0R`, `tttR -> 2R`, which has
a certificate.

In dimension one every interpretation was tried. The counts are of
the interpretations that are weak on all eleven rules.

| Class | Entries | Pair of L9960 | Pair of GE_bin | Control |
|---|---|---|---|---|
| Max-plus, negative entries allowed | -3 to 3 | no first stage among 26,202,828 | none among 42,440,888 | 222,800 strict on both rules |
| Min-plus | 0 to 4 | none among 28,826,559 | none among 36,513,782 | 350 strict on both rules |

In dimension two a solver was given 15 minutes for each case. "None"
is its answer that no interpretation with those entries exists.

| Class | Entries | Pair of L9960 | Pair of GE_bin |
|---|---|---|---|
| Max-plus, negative entries allowed | up to 1 | none | not decided |
| Max-plus, negative entries allowed | up to 2 | not decided | not run |
| Min-plus | up to 1 | none | none |
| Min-plus | up to 2 | none | not run |

The control has a certificate in both classes with entries up to 2.

The third class labels the letters by more context. Each letter is
labelled by the value of the numeral before it modulo M, and the
right marker by the value of the whole numeral modulo M. A weight is
a real number, not negative, for each labelled letter; a labelled
rule is weak when the weight of its left side is at least that of its
right side, and strict when it is larger by at least 1. One stage of
such weights makes most labelled block rules strict, and after those
are removed no further block rule can be made strict. For the pair of
L9960 the rules left are 4 of 16 at `M = 8`, 4 of 18 at `M = 9`,
8 of 128 at `M = 64` and 8 of 144 at `M = 72`. For the pair of GE_bin
they are 2 of 18 at `M = 9`, 4 of 32 at `M = 16` and 4 of 256 at
`M = 128`. At `M = 8` the labels left for the first pair are 0 and 7,
the values after which a second block can follow.

So no certificate was found in these classes. The search is finite.
It says nothing about larger entries, about dimension three, or about
the two cases the solver left undecided, and it does not extend
L13508.

**What would settle the arithmetic form.** A proof of infinitely many
disjoint cuts for one pair, which would need an estimate with
cancellation; or, for one pair, words u and v of j blocks with
`c_u = r_v` modulo `Q^j` at every large j, which would show that this
form is the wrong one while leaving the exclusion open.

## Recognized conjectures and exact implication directions

Let $S$ assert the universal cofinal joint supplier in
[the paid transport sketch](paid_carry.md), restricted to hypothetical
least divergent H2 originals. Its consumer proves $S\Rightarrow L528$;
the reverse implication is vacuous. This equivalence is not a
strictly weaker keystone or a construction.

Lagarias's Periodicity Conjecture implies his Divergent Trajectories
Conjecture, which implies L528 and thus $S$; the last implication
is again vacuous. The Divergent Trajectories Conjecture also implies
GE_bin exclusion. The published source is J. C. Lagarias,
*The 3x+1 Problem and Its Generalizations*, *American Mathematical
Monthly* 92(1) (1985), 3–23,
[DOI 10.2307/2322189](https://doi.org/10.2307/2322189).
[[../library/lagarias_1985_generalizations/_index|The source card records the Divergent Trajectories Conjecture on all integers in section 2.7, pages 15–16, and the Periodicity Conjecture and stated implication on page 18]].

The integer implication can be derived directly. Eventual periodic
parity of period $\ell$, with $a$ ones, has block map
$z\mapsto(3^az+C)/2^\ell$. At successive block clocks define
$J_j=(2^\ell-3^a)z_j-C\in\mathbb Z$. Then
$J_j=(3^a/2^\ell)^jJ_0$, so $2^{\ell j}\mid J_0$ for every $j$.
Thus $J_0=0$ and the block orbit is fixed. It cannot diverge.
The Periodicity Conjecture supplies this eventual parity hypothesis
for every integer; it is used here only inside a conditional implication.

No converse from $S$ or GE_bin exclusion to either classical
conjecture is established. No implication to or from the classical
Mahler $3/2$ Z-number problem is known here. Similar rational-base
notation does not establish such a relation.
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge|The page on the Z-number bridge reports one route from L528 to that problem, through the pair of L9960, and the lemma at which it stops]].
