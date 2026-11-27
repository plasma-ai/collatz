---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns
desc: "Coupled rational anchors isolate a failed selector and two descent cylinders; an unequal-count family gives a guarded gain at unbounded clocks, while the universal signed source return stays open."
tags: []
sources: []
created: 2026-10-26T22:10:27Z
updated: 2026-10-26T22:18:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/evidence/_index|evidence/]]: Optimization-safe exact checks of coupled anchors, full incoming guards, counterexample and descent cylinders, unequal heads, height boundaries and cycle controls.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/height_normalization|height_normalization]]: Bounded physical source height gives a finite integer pool after a strict binary boundary; late-depth gain assertions remain no-divergence statements, not a prerequisite against direct constructions.

***

The target is an actual improving head into one fixed positive
integer trajectory, with arbitrary counts and lengths and an early
source bit allowed to change. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison|completion comparison]]
supplies exact exclusions of larger sources, but does not force
a first gain. The arguments here are author-recorded.

Use \(T(x)=x/2\) for even integers and \((3x+1)/2\) for odd
integers. Write \(x_t=T^t(n)\), \(A_t=3^{O_t}/2^t\),
\(L_t=x_t/A_t\), and \(J_t=(x_t+1)/A_t\).
A word \(v\) of length \(M\), odd count \(P\), and carry \(C_v\)
is a positive incoming head at \(x_t\) exactly when
\[
 y=\frac{2^Mx_t-C_v}{3^P}\in\mathbb Z_{>0}.
\]
Its relative clock is \(\gamma=(3^P/2^M)/A_t\).
If a further word \(a\), of length \(h\), count \(Q\), carry
\(C_a\), is prepended, its full conductor is
\[
 3^{P+Q}\mid 2^{h+M}x_t-3^PC_a-2^hC_v.             \tag{1}
\]
A guard for \(v\) alone does not discharge (1).

## The whole argument and its open links

1. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's nonrepeating reciprocal estimate]]
   gives finite completion \(L(n)=\lim L_t(n)\) on a divergent
   positive orbit. Conversely a bounded positive orbit is
   eventually periodic; a positive \(+1\) cycle has multiplier
   below one and infinite completion.
2. Choose a minimum-completion source in a divergent joining
   class, breaking ties by the smallest integer source.
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/height_normalization|Finite physical height]]
   makes this minimum well defined.
   [[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|The maximum incoming clock is attained]],
   and [[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_index|prefix optimality]]
   makes every original prefix attaining and noncontracting.
   A join gives \(L(y)=L(n)/\gamma\).
3. **Open first-gain input.** Construct \(\gamma>1\), or a
   smaller source with \(\gamma=1\), from this fixed representative.
   Either contradicts its minimum. The universal assertion has
   no-divergence strength (L529); it is not a certified strictly
   weaker keystone. Its equivalence does not forbid a direct
   construction.
4. **Open cycle input.** Excluding nontrivial positive cycles is
   separate. It and the first-gain input would imply the Collatz
   conjecture. Unconditional smaller-source JOIN for every
   integer \(n>1\) is itself equivalent to the conjecture by
   induction.
5. **Open transport input.** The
   [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|original signed survival estimate]]
   retains its fixed interval, weights, and survival ceilings.
   None of the anchor identities proves its cumulative bound.

The proposed construction must exploit the additional arithmetic of
a fixed positive integer. Formal words, independently resampled
ternary digits, and rational auxiliary trajectories are not incoming
sources. The sources 27 and 31 separate this distinction: 27 is
tight through time 58, whereas 31 already has an incoming gain from
27 at time zero.

## A genuine gain at an arbitrarily large original clock

For every even \(k\geq4\), the sources
\[
 n=2^k-1,\qquad y=2^{k-1}-1
\]
have actual words \(1^k00\) and \(1^{k-1}01\), respectively,
and meet at \((3^k-1)/4\). Their carries are
\(3^k-2^k\) and \(3^k-2^{k-1}\), so
\[
 2^{k+1}\frac{3^k-1}{4}
 -(3^k-2^{k-1})=3^k y.
\]
Both paths are noncontracting at every prefix and the gain is two.
The original clock \(3^k/2^{k+2}\) tends to infinity.
Thus actual side gains are not confined to small original clocks.

For \(k=18\), this gives \(n=262143,y=131071\), endpoint
\(96855122\), and original clock \(387420489/1048576>2^8\).
This is an elementary initial-run identity, not a classification of
all stems or absence of every earlier incoming gain.

[[theory/models_computation/pair_trace/L6020_high_clock_unequal_join/_index|L6020 adds an incoming head with its complete modulus nine]].
For any \(k\geq4\), any actual \(1^k00\) source with \(9\mid n\)
has the head
\[
 v=1101^{k-1}01,\qquad z=(4n-9)/9<n.
\]
Both count and length increase by two, and the relative gain is
\(9/4\). This supplies a positive test for the unrestricted
unequal-word construction before original contraction. At fixed
physical height it has only finitely many parameters; it is not
a uniform supplier for one bounded source.

## First completion crossings produce small rational anchors

Take actual sources \(n,n+\delta\), \(\delta\geq1\), with
same-time states \(X_s,Y_s\), clocks \(A_s,B_s\), and counts
\(O_s,P_s\). Set
\[
 D_s=X_s/A_s-(Y_s+1)/B_s.
\]
If their current parities are \(e,f\), the exact completion
identities give
\[
 D_{s+1}-D_s=\frac{e}{3A_s}-\frac{1-f}{B_s}.        \tag{2}
\]
Since \(D_0=-\delta-1\), at a first positive crossing \(t\)
the original preceding step is odd. Multiplication by
\(A_t=3A_{t-1}/2\) gives
\[
 0<\rho=A_tD_t\leq\tfrac12.
\]
If \(P_t\leq O_t\), then
\(\rho=X_t-3^{O_t-P_t}(Y_t+1)\) is integral, a contradiction.
Hence \(g=B_t/A_t=3^d\) with \(d\geq1\), and
\[
 Y=gX-K,\qquad K\geq2,\qquad \rho=(K-1)/g.         \tag{3}
\]

A positive reduced rational \(p/3^e\) clears to an integer after
exactly \(e\) odd steps. An even step halves the numerator. An odd
step removes one denominator factor, and a positive numerator cannot
be halved indefinitely. Before denominator clearing, ignoring even
halvings yields, for initial \(0<\rho\leq1/2\),
\[
 m\leq(3/2)^{e+1}-1.
\]
This does not assert \(m<n\) for every source, convergence of \(m\),
or a join from \(m\) into the actual original orbit.

For an integer \(c\geq1\), let \(\rho_c=(K-c)/g\).
If \(2^h\mid Y+c\), the side matches \(-c\) and the original
matches \(\rho_c\) through \(h\) bits. Their initial differences
are divisible by \(2^h\) with odd denominators, and each common
step decreases binary valuation by one. The actual source stays
fixed throughout this argument.

The original choice \(c=1\) can supply no shadow bits: at the
first crossings of \(16199998659579\) and \(1065252552699\)
against their source-plus-four trajectories, the match lengths
are zero, while the anchors \(4/9\) and \(409/2187\) clear at
times five and thirteen. One must choose a different anchor or word.

## Selection, repair, and coverage

[[theory/models_computation/pair_trace/L6021_positive_anchor_selection/_refutation|The exact selector]]
follows \(X\) through its \(d\)-th next odd step, of length \(h\).
Let \(p_*\) be the least positive residue of \(gX\) modulo \(2^h\).
A positive anchor matches the whole clearing word exactly when
\(p_*<K\). The criterion succeeds on these actual states:

| Original source and time | \(d\) | \(K\) | \(h\) | \(p_*\) | Cleared integer |
| --- | --- | --- | --- | --- | --- |
| 16199998659579 at 37 | 2 | 5 | 3 | 1 | 1 |
| 16199998659579 at 44 | 3 | 28 | 4 | 9 | 2 |
| 1065252552699 at 39 | 7 | 410 | 10 | 34 | 9 |

The universal positive-anchor assertion is nevertheless false:
at \(n=394519010299,t=37\), one has \(g=9,K=5,h=3,p_*=6\).
Every positive anchor fails before integer clearing, even though
the original is noncontracting through time 40.
[[theory/models_computation/pair_trace/L6021_positive_anchor_selection/_refutation|A negative anchor \(-10/9\)]]
repairs a narrower cylinder \(n+2^{42}\ell\) and proves its
first actual descent at time 42.

A different positive-anchor repair applies to
\[
 N=16199998659579+2^{44}j,\qquad j=84+128\ell.
\]
At time 44, \(Y=27X-28\) and
\(A=22876792454961/17592186044416\).
Choose \(c=7\). Then \(\rho_c=7/9\), \(2^7\mid Y+7\), and
the forced suffixes are original \(1111000\) and side \(1011011\).
The original anchor path is
\[
 7/9\to5/3\to3\to5\to8\to4\to2\to1.
\]
At the least source \(1493943626390523\), the time-51 endpoint is
\(1229375579429341\). Its clock is \(3^{32}/2^{51}<1\);
all earlier clocks are at least one. Each lift adds \(2^{51}\)
to the source and \(3^{32}\) to the endpoint. Hence every source
in this whole cylinder first descends at 51.

A finite atlas at the time-44 relation uses \(c=1,\ldots,55\).
Each anchor gives a finite certificate of original contraction,
a side completion crossing, or a side prefix that is not attaining.
The 55 certificates reduce to 14 disjoint binary cylinders.
They miss \(j=4\), source \(86568742837243\), whose actual first
descent is at 54. The atlas is not an all-source cover. A side-head
exclusion is a comparison conclusion and is kept separate from
an original descent certificate.

## The remaining conversion into an actual head

Clearing a positive anchor produces
\(X_h=m+(Y+c)/2^h\), not an equality \(X_h=m\).
[[theory/models_computation/pair_trace/L6022_word_preserving_transplant/_index|L6022 supplies the full transplant calculation]].
A donor \(Y\) with word \(\beta\), length \(M\), count \(P\),
and endpoint \(Z\), gives a head at \(x\) only if
\[
 z=Y+\frac{2^M(x-Z)}{3^P}>0,\qquad 3^P\mid x-Z.   \tag{4}
\]
Changing a negative representative by a multiple of \(2^M\)
changes neither \(z\) nor this guard. If donor and desired source
are both at most \(L\), and \(2^M\geq L\), (4) must be a literal
donor landing. A large donor or a different word is still allowed.

The live construction therefore seeks a new early word, with
adaptive counts and lengths, satisfying the signed return
\[
 Z-x=3^Pk,\qquad Y-z=2^Mk,\qquad
 1\leq z<L_t(n),\qquad 3^P/2^M>A_t,               \tag{5}
\]
for an integer \(k\), with every further incoming guard (1).
A strict gain contradicts minimum completion; an unconditional
smaller-source JOIN needs \(z<n\) or a separate descent argument.

The failed first test is donor 17, word \(1010\), target 8:
the source \(121/9\) is nonintegral under every representation
shift. The successful test is donor \(1051=27+2^{10}\), with
word \(1101111101\), endpoint \(6743=182+3^8\), target 182,
and source 27. It realizes L6020 for original source 63.

**Open input.** No source-dependent rule is proved to select
a new word satisfying (5) on every tight bounded-height source.
Resetting zero anchors does not yet force a sufficiently long
even run, and enlarging a finite atlas does not establish coverage.
The positive unequal-count family demonstrates a permitted repair;
it does not supply the general selector.

## Integrality and controls

All conclusions about actual heads use one positive integral source
and its entire conductor. Auxiliary rational or negative trajectories
supply only matching-bit identities. Binary lifts certify a family
of individual integer orbits, each with its parameter fixed; they
are never resampled during an orbit.

The \(3x-1\) cycle \(5,7,10,5\) has a zero anchor following
\(110\), but its matched clock is \(9/8>1\).
The \(5x+1\) cycle \(13,33,83,208,104,52,26,13\) has a zero
anchor following \(1110000\), with clock \(125/128<1\) and no
value below 13. Thus coefficient contraction alone is not actual
descent. The minimum-completion premise or a separately checked
value inequality is essential. L6020's replacement, meanwhile,
fails its full conductor for multiplier five.

[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/_index|The existing inverse-clock evidence]]
keeps 27 tight through 58, the first smaller-source join at 59
to \(23=T(15)\), its visits to 31, 47, and 251, the exact
39-symbol shorter-word witness, and expanding periodic zero-saving
controls. None is replaced by a fixed-count census.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival transport evidence]]
retains the original 115/57 census, the \(N=16\) removal deficit
\(41/32\), and the stopped \(3x-1\) and \(5x+1\) quadratic
controls. No signed cancellation estimate is inferred from (5).
