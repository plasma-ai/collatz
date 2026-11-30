---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin
title: "GE_bin: the ordinary binary macro exclusion remains open"
desc: "The ordinary binary macro exclusion is a restricted 243/128 ceiling stopping problem; exact shadows and paid-window tests leave it open, a route through termination certificates is excluded, and an arithmetic form is stated."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-11-30T18:25:42Z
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

**What would reopen the route through certificates.** A certificate
outside the scope of L13508: one that is not weak on all nine
transports, that labels the letters by more context, that uses another
ordered algebra, or that orients the system differently. Within the
scope there is nothing left to search.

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
