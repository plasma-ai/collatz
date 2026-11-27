---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/constructions
desc: "Exact native and retained words, finite source-only selectors, rank-safe paths and ordinary controls for discrete height corrections."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/constructions

***

Use (Lr)_i=2^e_i r_(i+1)-m r_i, G=bL^(-1), D=2^A-m^K,
W_i=m^(K-1-i)2^S_i and d=abs(D)/gcd(abs(D),abs(bQ)). All successful
searches enforce this entire modulus, positive edges including the seam,
nontriviality and rank against the original primitive source. A matrix
calculation is replayed by scalar composition and exact numerator valuations.

## Window and binary corrections

For each length t, allow a target window to lie within rho of the source's
minimum and maximum t-window sums. Width zero is exactly L10599's min-max
class. At the native 3x+5 source through 347, rho=0 gives 947852 positive
words and 17 admissions, all source rotations. Width one gives 3277651
words, 34 admissions and the lower class through 187. Its exact source,
target, height, conductor and rank certificates are in L10600 and L10603.

At the retained source (1^12,2,3,7), width zero gives 815330 positive
words and width one gives 816965. At Q=13 both have 50 admissions in
eight classes: one primitive fifteen-cycle and seven primitive five-cycles.
All eight have lower original rank. At Q=1 neither search admits a word.
The width-one cap is a finite test, not an ordinary-source exclusion.

L10599 identifies width one with h=p-z, p in the full min-max class and
z binary. A source-only finite constructor takes each coordinate order
statistic from every source-rotation subpacket of at most five columns,
then joins binary masks at d before checking all rank inequalities.
It finds the native target from columns {0,7,11,12,13}, using the second
smallest coordinate value. This takes 10516 distinct bases and 2339906
half-profiles in its declared ordering. The retained Q=13 success uses
the median of columns {0,4,7}, at 294 bases and 18257 half-profiles.
These are first-success counts, not complete search sizes.

The latter root is

    179/13=(-1098441*x_7+8116038*x_11-7015605*x_13-1586*x_14)/64.

Its fifteen-cycle is the 179/13 rotation of the L10600 retained target;
C_h=33435947=179*186793. The four-phase relation is checked only after
the source-only selector and every target equation have been proved.
It supplies no independent selector and does not cancel the remaining 13.

All 3648 distinct minima of nonempty balanced rotation subpackets of the
native source are also compared with all 17 lower-target rotations.
No such minimum permits a binary correction, even after a common shift;
the least required drop spread is two. This is a complete finite balanced
subpacket comparison, not a claim about arbitrary shifted minima. Mixed
min-max bases permit the width-one repair. Two levels repair the balanced
minimum class using only columns {0,5}.

## Coupled levels

For p_i>=2 and t_i in {0,1,2}, set a_i=1[t_i>=1], c_i=1[t_i=2].
Then f=2a+c and 2^(p-t)=2^p(1-f/4). The admission condition is
4C_p-sum W_i2^p_i f_i=0 modulo d. The source-only constructor enumerates
all one- and two-column balanced minima, normalized to minimum two.
It joins both levels atomically; it does not require their intermediate
heights to be admitted. L10600 retains the exact bases, drops and returns.

| Input | Bases examined | Half-profiles | Accepted primitive rank |
| --- | ---: | ---: | --- |
| Native 3x+5 through 347 | 21 | 38177 | (17,2773) |
| Retained source, Q=13 | 18 | 7187 | (15,1853/13) |
| Retained source, Q=1 | 114 | 73589 | none; complete stated base family |
| Ordinary 5x+1 through 13 | 1 | 4 | (3,43) |
| Ordinary 3x+59 through 181 | 1 | 11 | (6,559) |

The first two rows stop at success. For native347 the base and once-lowered
stage have conductor 1015513, residues 526894 and 595088 modulo that
number, and maxima 3175208317/1015513 and 3256286893/1015513. The final
maximum is 2773 and the conductor is one. For the retained Q=13 case,
the corresponding residues are 7557 and 84091 modulo 186793, and the
maxima are 588614885/2428309 and 516267281/2428309. The final maximum
is 1853/13 and conductor 13. Literal closure is preserved at every stage;
the prescribed final admission is not.

## Greatest-cap pruning and the full join

L10601 gives an exact greatest feasible rank-and-edge drop. It is compared
with all feasible drop sets at every cap in four finite examples: 27 caps
each for two multiplier-five bases, nine for the 3x-1 word 12, and 64
for the least offset-59 source. The feasible drop counts are 7,20,0,8.
The family need not be downward closed, so final candidates are rechecked.

Starting at the original constant clock of native347, depths one and two
exhaust 168 and 2256 half-profiles with no target. Depth three finds the
ordinary target through 187 after 2127 half-profiles and four modular
joins. No lower target word or value is supplied as an input. At the
retained {0,4} minimum base, the same prune-and-join procedure at depth
two finds Q=13 after 81 half-profiles and one join. Its Q=1 run exhausts
846 half-profiles with no join. It also repairs the nonleast multiplier-five
and offset-59 controls below. These facts do not assert a uniform depth.

If p>=h are both strict-rank positive-edge heights, every
min(p,h+l) retains those properties. This conditional path can lose
admission between its endpoints. The native intermediate has maximum
36453275/14303 and residue 352231 modulo 1015513; the retained one has
maximum 361761749/2428309 and residue 26168 modulo 186793. Both are
strict rational descents. Neither is admitted at the required final Q.

## Native, sign and forcing controls

The tested source words include 3x-1 through 5 and 17, words 12 and
1112114; 5x+1 through 13 and 17, words 115 and 133; and 3x+59
through 181 and 217, words 111313 and 121213. Their exact phases are
regenerated from the words, and their primitive counts include coprime
cases. The trivial unit source is word 2. Negative 3x+1 cycles through
-1,-5,-17 have words 1,12,1112114 and phases equal to the negatives of
the corresponding positive 3x-1 controls. Their valuations and seams are
checked explicitly. Their Green inverse is not entrywise positive, so
the positive-source rank theorem is not asserted for those signed inputs.

On the original constant binary base p=1, the full cube counts are:

| Source | Masks | Positive-edge masks | Admitted masks | Strict lower targets |
| --- | ---: | ---: | ---: | ---: |
| Unit fixed point | 2 | 2 | 2 | 0 |
| 3x-1 through 5 | 4 | 3 | 3 | 0 |
| 3x-1 through 17 | 128 | 20 | 2 | 0 |
| 5x+1 through 13 | 8 | 4 | 2 | 0 |
| 5x+1 through 17 | 8 | 6 | 2 | 0 |
| Least offset-59 source | 64 | 27 | 10 | 0 |
| Native 3x+5 through 347 | 131072 | 2592 | 2 | 0 |

Thus a useful proper source-cube point is not automatic for a nonleast
ordinary native source. The native347 and 5x+1-through13 examples have
lower returns which this restricted cube misses. The two-level and
pruned depth-three constructions repair both. At their declared finite
scope, neither construction accepts the two 3x-1 inputs, least 5x+1 input
or least offset-59 input. This is consistent with their exact conditional
consumers and supplies no ordinary-unit existence theorem.

The integral-clock relaxation is tested at the least and nonleast
multiplier-five sources, least offset59 and retained Q=1. L10602 keeps
the full multiplier-five counterexample. At least offset59 the relaxed
word 212212 has maximum 2183/5<559 after its clock is multiplied by five;
36 binary corners have positive edges and eight are admitted, with none
of lower maximum. At retained Q=1 the relaxed five-fold maximum is
557/13; multiplication by 13 makes its clock integral, but 5832 positive
binary corners have no admitted member. The same relaxed word 223 at
nonleast multiplier-five115 admits corners of maximum43<83. The repair
must keep the individual dyadic choices rather than infer impossibility
from one terminal control.
