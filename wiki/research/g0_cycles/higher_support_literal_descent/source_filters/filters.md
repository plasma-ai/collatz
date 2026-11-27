---
name: research/g0_cycles/higher_support_literal_descent/source_filters/filters
desc: "Positive and signed source mixtures, integer carry rounding and affine phase states, with exact failures and the successful four-phase return repair."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/filters

All results here are author-recorded. The target rank is always
(primitive odd period, maximum) of the original source. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/_index|whole-cycle sketch]]
still lacks a uniform ordinary-source selector. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/_index|finite evidence]]
retains every source list and declared search range below.

## Polynomial mixtures preserve arithmetic conditionally

For the weighted cyclic shift $(Hz)_i=2^{a_i}z_{i+1}$,
$H^K=2^A I$ and $(H-3I)x=\mathbf1$. If
$v=f(H)\mathbf1$ has positive power-of-two entries $2^{r_i}$,
then $y_i=(f(H)x)_i/2^{r_i}$ satisfies

$$
2^{a_i+r_{i+1}-r_i}y_{i+1}=3y_i+1.                     \tag{1}
$$

This follows by commutation and includes closure. Positive target
exponents imply exact valuations by the odd rotated numerators.
If the coefficients' reduced denominators are coprime to D,
then the target conductor divides the entire source conductor:
the denominator is constrained both by the coefficient ring and
by the closed-word determinant. In particular an ordinary source
gives ordinary target phases. Positivity and rank are separate.

Reduce f modulo $t^K-2^A$ and write $f(t)=\sum_{h=0}^{K-1}c_ht^h$.
When all $c_h\ge0$, each target phase is an average of actual
source phases with weights proportional to $c_h2^{E(i,h)}$.
At least two nonzero coefficients give strict minimum and maximum
improvement on a primitive source, whose phases are distinct.
This solves height once the power-of-two vector exists.

It does not ensure existence. In fact

$$
2^{b_i}=
\sum_h\frac{c_h2^{E(i,h)}}{v_i}\,2^{a_{i+h}}.            \tag{2}
$$

If every $a_i\in\{u,u+1\}$, the only powers of two in the
interval in (2) are its endpoints. Thus every selected shift has
the same exponent at each phase. Two selected distinct shifts
would give a proper period of the source word, contradicting
primitivity. Every positive polynomial mixture is therefore a
single shift and yields only a source rotation on this class.
This is a barrier for this method, not a proof that the source
class contains no ordinary cycles.

There is also an exact failure beyond adjacent source levels.
For $V_1V_2=(1,1,3,1,1,2,1,3)$ the matrix with columns
$H^h\mathbf1$, $0\le h<8$, is invertible. Among all 792
positive words in the (8,13) cell, exactly eight have nonnegative
coefficient vectors, all single source shifts. The whole positive
cone misses strict height, although smaller conductor-preserving
rational targets exist. This refutes a universal rational
positive-mixture supplier, not an ordinary-only supplier.

## Signed and window repairs

The smaller target $(1,2,2,2,1,2,1,2)$ has the signed polynomial
coefficient vector

$$
\left(\frac{38}{31},-\frac{12}{31},\frac7{124},
-\frac{17}{496},\frac7{496},-\frac3{3968},
\frac{25}{15872},-\frac3{15872}\right).
$$

Its common denominator $2^9\cdot31$ is coprime to $D=1631$;
the full G=7 is retained. The period-fifteen target of L2539 and
the repaired G=2435041 target likewise have full signed polynomial
representations with coefficient denominator coprime to D. These
certify already selected targets; invertible source-module reach
does not select a smaller return.

Exact low-support interpolation tests shifts $0,\ldots,4$ with
normalized potential span at most six. Each complete search has
9031 basis assignments. On $V_1V_2$, the fifteen-phase source,
and the G=91, G=497 and G=2435041 sources, no changed literal
target occurs. On 12121222 there are nine changed literal targets
but none of strict height. On the G=2435041 source the additional
supports $(0,1,26,56)$, $(0,1,29,30)$ and $(0,26,29,56)$, each
of span at most four, also give no changed literal target; each
enumerates 369 normalized basis assignments. Larger supports,
spans and phase-dependent filters are outside these failures.

The positive two-level-window construction is successful on its
stated class. If a proper window takes exactly the totals u and
$u+d$, then

$$
f(t)=\frac{2^d-2^z}{2^d-1}
 +\frac{2^z-1}{2^u(2^d-1)}t^h,\qquad 1\le z<d,
$$

gives a power-of-two vector and positive literal target exponents.
[[theory/g0_cycles/L2540_two_level_window_descent/_index|L2540]]
proves strict height and full conductor inheritance when the
reduced coefficient denominator is coprime to D. Gap two has
only odd denominator three and is automatically safe for 3x+1.
It includes coprime totals such as 113 mapping to 122.

Arithmetic can fail at other gaps or multipliers. The native
$5x+1$ word 133 gives maximum $97/3<43$ but acquires conductor
three; the word 115 with gap four and z=2 gives a legitimate
ordinary descent to 133. The odd-gcd word $(1^9,4,4,4)$ gives
conductor $223673\mapsto1565711$ under its gap-three, z=1
mixture. These exact failures remain part of the construction's
scope. The small-word check covers 188 constructions from 202
primitive canonical sources; it proves no window-coverage result.

## Integer carries before the power-of-two test

For an ordinary source, choose integers $d_i$ first and require

$$
v_i=1+2^{a_i}d_{i+1}-3d_i=2^{r_i}>0.                   \tag{3}
$$

Then $y_i=(x_i+d_i)/v_i$ satisfies (1). Requiring all target
exponents positive, all target values in $(0,M)$ and the cyclic
carry connection gives a literal ordinary return of lower rank.
Arithmetic is enforced before the exponent and height tests.
For a native multiplier m and forcing c, replace (3) by
$v_i=1+(2^{a_i}d_{i+1}-m d_i)/c$ and require an integer power
of two.

The finite dynamic program places $d_i$ in integer intervals
around $\lambda x_i$, where $\lambda=j/12$ for $1\le j\le48$
and also $19/8$, for 49 distinct slopes. With $z_i=\lfloor
\lambda x_i\rfloor$, the width-w interval is
$\max(0,z_i-w+1),\ldots,z_i+w$, for $w=1,2,4$.
Edges enforce (3), target height and adjacent exponent positivity;
the cyclic path test enforces the last edge as well.

It finds returns on 113 and on the nonleast $5x+1$ cycle through
13. It finds none on the eight- and fifteen-phase hard sources,
the three larger paired sources or the positive minimal controls.
On a rational source, integer d is stronger than retaining its
conductor; these failures do not refute the intended ordinary-only
statement. The complete declared finite searches are retained.

## Exact half-rounding obstruction and tested repair

For an ordinary odd source write $d_i=(x_i+e_i)/2$ with
$e_i\in\{-1,1\}$. Then (3) becomes

$$
v_i=\frac{3+2^{a_i}e_{i+1}-3e_i}{2}.                   \tag{4}
$$

If $e_i=1$, positivity forces $e_{i+1}=1$. A cyclic sequence
is all plus or all minus. All plus gives $r_i=a_i-1$ and
$y_i=x_{i+1}$, only a rotation. All minus gives positive powers
of two only for $a_i\in\{1,2\}$, with r equal to one at
$a_i=1$ and zero at $a_i=2$. Every mixed cyclic word then has
a 12 transition with target exponent zero. Constant one is not
a positive source, and constant two is the fixed cycle. Hence
this width-one rounding cannot give the required changed return
from a nontrivial ordinary source.

Allowing every odd $e_i$ with $|e_i|\le E$ for
$E=3,7,15,31$ still finds no target on $V_1V_2$ or the three
large paired sources. The word 113 succeeds at E=31. At every
bound, and even without a bound, the family has

$$
y_i=\frac{3x_i+e_i}{2^{r_i+1}}.
$$

For a reduced source phase $x_i=n_i/q$, the numerator
$3n_i+e_iq$ is coprime to q, since $\gcd(n_i,q)=\gcd(3,q)=1$.
Thus no source conductor prime cancels. This entire family cannot
remove 186793 from the first-test source. The
[[theory/g0_cycles/L2539_four_phase_cyclotomic_return/_index|four-phase integer relation]]
escapes this obstruction and supplies full closure, not merely
a larger half-affine search box.

## A fixed affine block map raises the original rank

Let $R_1=122$, $R_2=1122$, and use the formal intertwining map
$H(x)=(29x-65)/18$ with targets $Q_1=113$ and $Q_2=3111$.
The two affine identities are checked directly by composition.
This can improve a rank based on excess and number of blocks;
it goes the wrong way for the primitive-period/maximum rank.

Let X be the largest actual source macro boundary. The second
block has map $(81x+73)/64>x$ on positive inputs, so a maximal
boundary must have label 1. Every included source phase is at
most $(9X+5)/4$. At that label-1 boundary the target includes

$$
\frac{9H(X)+5}{4}=\frac{29X-55}{8},
$$

which exceeds the source upper bound when $X>65/11$.
For an ordinary source each macro boundary is $1\pmod{18}$:
the two terminal exponent-two steps give $16x=9u+7$, hence
$x=1\pmod9$, and x is odd. Boundaries 1 and 19 enter the
fixed cycle; explicitly $19\mapsto29\mapsto11\mapsto17
\mapsto13\mapsto5\mapsto1$ in odd steps. A nontrivial
ordinary source therefore has every boundary at least 37.

The target cannot hide a primitive-period decrease. The numbers
of ones between consecutive target threes are 0, 2, 3 and 5 for
label pairs (1,2), (1,1), (2,2) and (2,1), respectively. These
four distinct gaps recover the source label word. A repeated
target would repeat the labels and hence the source word. A
primitive source therefore gives a primitive target of the same
odd period, and the fixed map strictly increases its original rank.

The maximum and period statements hold in all 38 primitive
positive canonical R1/R2 label words of length at most nine.
For example labels 11122 have coprime totals (17,27), source
maximum $1314739549/5077565$ and target maximum
$2653980553/5077565$, both primitive seventeen.

## Expanded phase states do not repair the tested guards

For a broader finite family use the actual source state

$$
H_{h,j,b}(x)=29\,2^h3^j(x-1)/18+b.
$$

Generate states with $-1\le h\le4$, $-1\le j\le1$,
$-64\le b\le64$, retaining $58\,2^h3^j+b>0$.
For a source block $B_s=1^s22$, $s=0,1,2$, and destination
$(h',j',b')$, enumerate every positive target word of length
$s+2+j'-j$ and exponent sum $s+4+h-h'$. Keep exactly the
formal affine identities and the strong component containing
$(0,0,-2)$. It has 182 states and 681 edges. Every retained
identity is checked independently at two rational points.

There are two literal sources with s-lists in
`evidence/assets/phase_sources.json`: the G=2435041 source above
and the distinct mixed list
$(1,0,2,1,1,1,2,1,2,2,1,2,2,1,2,2,1)$.
At every actual macro cut, remove edges whose target phases fail
strict source height. Neither cyclic word has a closed remaining
path. Removing macro segmentation and directly decoding each of
the 182 seeds gives one larger-maximum return on the mixed source
and none on G=2435041. All 23387 seeds with
$-4\le h\le8$, $-3\le j\le3$, $-128\le b\le128$ give
the same outcome. These tests do not exclude other slopes or
larger state families. The fixed-map rank theorem and the finite
graph failure are distinct statements.

## Post-mortem

Positive mixtures offer an exact height mechanism but can have
no nontrivial literal forcing vector. Signed mixtures certify
known targets without supplying one. Integer carry selection
enforces arithmetic but has not yielded a uniform literal return.
The half-affine repair has an exact conductor obstruction, which
the four-phase relation genuinely passes. The concrete live
continuation is the latter correction-and-decoding operation,
coupled to the complete potential formulation on words outside
its aligned cyclotomic run. Uniform ordinary nonvanishing remains
unknown, with all literal and original-rank requirements retained.
