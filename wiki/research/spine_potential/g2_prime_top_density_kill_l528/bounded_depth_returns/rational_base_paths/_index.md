---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths
title: "Paired returns as restricted rational-base paths"
desc: "Exact AFS and ceiling-map dictionaries retain one positive integer source; inspected complexity, fractional-parts and transducer results leave a precise restricted-residue stopping question open."
tags: []
sources: []
created: 2026-10-26T11:30:22Z
updated: 2026-12-04T04:00:22Z
---

# Paired returns as restricted rational-base paths

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/evidence/_index|evidence/]]: Exact literal replay, AFS orientation, real shadows, span and converter identities, and escaping, signed and quinary controls.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|sources]]: Exact hypotheses and constants for aperiodicity, complexity, interval, span, language and adic results; none supplies fixed-source stopping for digits 0 and 115.

***

The inspected sources do **not** prove exclusion of an infinite path

~~~text
128 y_(j+1) = 243 y_j + 115 epsilon_j,
epsilon_j in {0,1},    y_0 > 0 an integer,    y_0 = 106 mod 115.
~~~

The exact missing theorem is that every such fixed origin eventually
leaves the residue set {0,127} under U(y)=ceil(243y/128). The
[source comparison](sources.md) records which statements apply and the
constants that prevent stronger conclusions. In particular, the ordinary
aperiodicity theorem and the block-complexity lower bound allow binary
aperiodic words. The available small-interval exclusion has half the width
of the nearest-integer interval obtained here. A stronger normality
assertion in the successor literature is conjectural.

This is an author-recorded source-applicability analysis, not an
independent verification or a proof of the target. It tests a proposed
source input to the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|paired 32/23 return argument]].
Even proving this restricted exclusion would leave the extraction of such
pairs from a general H2 orbit unproved; the full
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528 target]]
remains separate.

## Integer and AFS dictionaries

Put p=243, q=128, R=p-q=115 and r=p/q. For a paired return with
epsilon=0 for the depth pair 32 and epsilon=1 for 23, the exact
normalization is

~~~text
q v' = p v - 9 + epsilon,    x = 36v - 5,
y = Rv - 9 = (115x+251)/36,
q y' = p y + R epsilon.
~~~

Positive integers v correspond exactly to positive integers y=106 mod 115.
Since p=R mod q and R is odd, integrality forces y=0 mod q when epsilon=0,
and y=-1 mod q when epsilon=1. In the latter case py=13 mod 128 and the
least nonnegative ceiling correction is 115. Thus legal transitions are
exactly U(y), restricted to the residues {0,127}. Also p=q=13 mod 115,
with 13 invertible modulo 115, so every legal transition preserves the
coset. Neither the initial congruence nor positivity is discarded.

In the notation of
[[../library/akiyama_frougny_sakarovitch_2008/_index|AFS, Sections 3–4]],
an edge n --a--> n' means qn'=pn+a, with 0<=a<=p-1. Appending a digit
to the most-significant-first finite representation of n follows this
edge. The division algorithm qN_i=pN_(i+1)+a_i runs in the opposite
direction and obtains digits from the least-significant end. Consequently
the proposed path is the finite representation of y_0 followed by the
chronological digits 115epsilon_0,115epsilon_1,... . It is a path through
growing integers, not an infinite expansion of the fixed integer y_0.

The bottom alphabet is {0,...,127}, the top alphabet {115,...,242}.
The proposed path is a bottom path. AFS Lemma 6 controls forward contexts
modulo q^k; Proposition 10 controls terminal suffixes modulo p^k. Swapping
these two moduli would change the arithmetic question.

For any prescribed k-bit word, the pulled-back identity is

~~~text
q^k y_k = p^k y_0 + R sum_(j=0)^(k-1) epsilon_j p^(k-1-j) q^j.
~~~

It fixes exactly one y_0 residue modulo q^k. Since gcd(R,q)=1, the Chinese
remainder theorem supplies positive finite realizers in the required
coset. This proves finite realizability, not a common ordinary integer
realizing all prefixes. The latter distinction is the remaining problem.

## What the real shadows actually imply

For a hypothetical infinite legal path define

~~~text
C = lim_(j to infinity) r^(-j)y_j,
phi_j = C r^j - y_j
      = (R/p) sum_(k>=0) epsilon_(j+k) (q/p)^k.
~~~

AFS Proposition 26 rules out an eventually periodic continuation from a
positive integer. In particular neither symbol can disappear eventually.
The geometric series therefore gives 0<phi_j<1. More precisely,
epsilon_j=0 implies 0<phi_j<q/p, and epsilon_j=1 implies R/p<phi_j<1.
The constant C belongs to (y_0,y_0+1) and is determined by that same path;
it is not a freely chosen real seed.

With xi=C/R, the preserved coset implies

~~~text
{xi r^j} in (106/115,107/115) for every j.
~~~

This is only a necessary condition. A real power orbit in that band,
with integers y_j=115(floor(xi r^j)+1)-9, need only have
qy_(j+1)-py_j in {-115,0,115,230}. The band by itself does not recover
the original two digits.

There is a narrower interval on the circle. Set

~~~text
M_j = (y_j+epsilon_j)/q in Z,    eta = C/q.
qM_(j+1)-pM_j = epsilon_(j+1)-epsilon_j,
eta r^j-M_j = (phi_j-epsilon_j)/q in (-1/p,1/p).
~~~

Both signs occur infinitely often. The guaranteed torus arc has width
**2/p=2/243**, not 1/p. A bound on distance to the nearest integer is
not a one-sided fractional-part band of the same width. In particular,
the small-interval theorem in the source comparison cannot be applied by
dropping the factor two or by ignoring the wrap at zero.

The fixed source also has the exact 2-adic expression

~~~text
y_0 = -(R/p) sum_(j>=0) epsilon_j (q/p)^j in Q_2.
~~~

Indeed the terminal term (q/p)^k y_k tends to zero 2-adically because
y_k is an integer. This expansion uses the reciprocal base 128/243.
The Frougny–Klouda periodicity theorem instead has p/q>1 and an adic
prime dividing its numerator. At 243/128 that prime is 3. Reading the
same chronological word as a left-infinite 3-adic expansion, or swapping
p and q while retaining the theorem's p>q hypothesis, is invalid.

## The exact missing arithmetic statement

The sufficient source theorem would be

~~~text
For every fixed y in Z_(>0) with y=106 mod 115,
there exists j>=0 such that U^j(y) mod 128 is not in {0,127}.
~~~

It is a specialization of the proper-residue stopping question discussed
in the successor literature, with an extra initial congruence. It is
weaker than full digit occurrence or normality of every bottom word; the
source comparison does not establish a strict logical separation from
L528 or assign a keystone standing.

An equivalent useful height statement is the following. Let h(k) be the
least positive y=106 mod 115 that survives k legal transitions. These
nonempty sets are nested, so h(k) is nondecreasing. The requested
exclusion holds exactly when h(k) tends to infinity. If h(k) stayed
bounded, its integer values would stabilize and the stabilized source
would survive every k. Conversely an infinite source bounds every h(k).
A uniform effective lower bound tending to infinity would therefore
suffice. A fixed finite seed floor, or one positive least lift for each
word length, does not suffice.

The complete proposed implication chain has only two supplied links:
the paired recurrence has the exact U-map dictionary, and a theorem of
fixed-source stopping would exclude it. **[GAP]** None of the inspected
results supplies that stopping theorem or an unbounded lower bound for
h(k). Aperiodicity, bounded left iteration, finite digit conversion,
span-set geometry and real confinement do not fill this link in the
forms inspected. This failed import does not refute the target or all
rational-base approaches. No unconditional source-backed replacement
for the link is established here.

*Report on rational followers, not derived here.* A statement about
this map on rationals with odd denominator must allow families of small
height.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|The page on blocks at the pole -5 reports, for this pair and for the pair with p=9 and q=8, a rational that follows exactly P(P+2) blocks and then stops, of height at most gamma*p^(2P+1) in the coordinate of that page, where gamma is 9 for this pair and 1 for the other]].
Its first P^2 states lie in the interval of the periodic points, for
every P at this pair and for P>=6 at the other, so a bound for the
length of a path of rationals inside the interval that is linear in
the logarithm of the denominator is false. These rationals are not
integers, and they exclude no orbit. A second reader judged the report
and repaired it; the page has the repaired statements.

## Finite applicability checks and controls

The [local evidence](evidence/_index.md) replays the complete legal word
111100000010110001 from

~~~text
v_0 = 389961010600340513669297705657816,
x_0 = 14038596381612258492094717403681371,
y_0 = 44845516219039159071969236150648831.
~~~

This is the retained finite witness used by
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292's failure of automatic nonzero evaluation]].
Every one of its 126 shortcut steps has the required positive state and
parity. Each terminal representation is the original AFS prefix followed
by the indicated digits. Equal windows satisfy the divisibility used in
Dubickas's complexity proof. The finite real-shadow identities, span and
adjacent-bottom identities, and finite right conversion are checked too.
An infinite conclusion is not inferred from this fixture.

Unrestricted U gives these distinct controls:

| Seed | First states | First digits qU(y)-py | Consequence |
| --- | --- | --- | --- |
| 4 | 4,8,16,31 | 52,104,80 | A legal bottom path need not use the paired alphabet. |
| 106 | 106,202,384,729 | 98,66,0 | The required initial coset alone does not impose legal transitions. |
| 10111 | 10111,19196,36443 | 115,76 | A legal first transition does not force the next one. |

The same AFS, successor/span and conversion constructions work on these
escaping orbits. The finite fixture and the controls give 46 integer
inputs to the right converter, with maximum carry 250, below the bound
floor(pq/(p-q))=270. The control from 10111 also loses the original coset
after its second step and does not retain the derived real band.

For 3x-1, the same literal parity words give

~~~text
128x' = 243x-251-36epsilon,
x=36v+5,    y_minus=115v+9,
128y_minus' = 243y_minus-115epsilon.
~~~

This is the **floor** map, with residues {0,1} and coset 9 mod 115.
The positive cycle 5,7,10,5 consists of depth-two runs, rather than the
paired 32/23 geometry. No statement here excludes it.

For 5x+1 the same two seven-step parity words instead give

~~~text
128x' = 3125x+1087+100epsilon,
x=100v+29,    y_5=2997v+880,
128y_5' = 3125y_5+2997epsilon.
~~~

The endpoint normalization uses that the next pair begins with at least
two odd steps. On residue 127, the least ceiling correction is 53;
the required correction 2997 adds a further 23 to the next state.
Thus y_5'=ceil(3125y_5/128)+23epsilon, not the ternary U dictionary.
The multiplier is 3125/128>2. Four finite macros are replayed for each
signed and quinary control; no infinite quinary behavior is asserted.
