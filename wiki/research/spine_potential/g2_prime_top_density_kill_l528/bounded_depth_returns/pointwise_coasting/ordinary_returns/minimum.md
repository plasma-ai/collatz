---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/minimum
title: "Growing clocks, complete paid banks and global minimality"
desc: "Exact ordinary histories separate output clock advance, output growth, forward price retention and minimum over the entire eventual-language class."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Growing clocks, complete paid banks and global minimality

***

All statements use the positive shortcut three map and the price and
paid bank of the [descent sketch](_index.md). The finite examples are
ordinary integers with complete computed futures, not alleged members
of an infinite language. All results are author-recorded.

## Moving the complete output clock does not force value growth

Match total odd counts of the fixed input and output. When input
advances a GE block, advance the output until it has made five more
odd steps, retaining every intervening even step. A positive integer
cannot halve forever, so this output word always exists. If
$x=2^h y+b$, $h=s+j-t$, the input word has length 7 and deposit
$C_u$, and the output word has length $L$ and deposit $C_v$, then

$$
h'=h+L-7,\qquad
b'=\frac{243b+C_u-2^hC_v}{128}.                 \tag{1}
$$

The exponent in the last term is the old $h$. Equation (1) is
obtained from the two actual affine word maps. It keeps an unbounded
joint state and advances the output clock, but need not increase its
value. Matching total odd counts may also skip a common future with
a nonzero odd-count offset.

Fix for every horizon

$$
n=918571683993821058195536210810599,\qquad
m=n\mathbin{\gg}1=459285841996910529097768105405299.
$$

Their prices are $(114821460499227632274442026351325,3)$ and
the same odd part with depth 2. The input has word $1110$ followed
by eighteen GE blocks, ending at cut 130. Its bit length is 110,
the output's 109, and input price first falls at 157. Exact returns
of (1) are:

| $t$ | $s$ | $x$ | $y$ | $h$ | $b$ | full $D(x),D(y)$ |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 116 | 160 | 44126318806653132394844238054385040551 | 1254145411356067040595812 | 45 | -60345886131033 | 9,0 |
| 123 | 177 | 83771058359505556030837108181371600423 | 2325113944698519064826 | 55 | -25171333378589145 | 9,4 |
| 130 | 185 | 159034118604373829027292322563072647680 | 2207041752194297393570 | 56 | -386119125217123840 | 0,1 |

Both input return words are $1110110$. The complete output words
are $00101100000001001$ and $01001111$, of lengths 17 and 8,
each with five ones. Both clocks advance after their last source
bits, and the input retains its original price, but the output values
decrease. Full-depth bounds do not fix this failure.

Waiting instead for a new output record above $y_{160}$ fails on
the complete future. Its maximum after time 160 is
$627072705678033520297906=y_{160}/2$, at time 161. The output's
cycle starts at 523 and first repeats at 525. The pair first shares
an input state at 562/485, value 425, after both the language segment
and the price loss. No later output time can repair that record test.

## First-height returns: a valid conditional scheduler

Suppose the input stays in GE and the same paid output is unbounded.
Choose an input boundary of value $X$ greater than the current output
state. Advance that output to its first state $Y\ge X$. Its previous
state $z<X$ must be odd, so

$$
X\le Y=\frac{3z+1}{2}\le\frac{3X-2}{2}<\frac32X.
$$

The next GE boundary satisfies $X'>243X/128>3X/2>Y$.
The next first crossing exists and strictly increases both output
clock and value. Repetition therefore gives genuine growth on one
unchanged output. An unbounded deterministic positive integer orbit
in fact tends to infinity: a repeated state would make its entire
future bounded, and a nonrepeating orbit leaves every finite set.
Thus unboundedness here is exactly the missing divergence premise.
The scheduler does not prove it, nor output H2 or class membership.

If $g=Y-X$ and the next literal words have multipliers/deposits
$p_i,C_i,M_i$ and $p_o,C_o,M_o$, then

$$
g'=\frac{p_o}{M_o}g+
 \left(\frac{p_o}{M_o}-\frac{p_i}{M_i}\right)X+
 \frac{C_o}{M_o}-\frac{C_i}{M_i}.                \tag{2}
$$

The term proportional to $X$ remains. A bounded interval for $Y/X$
is not a finite set of integer gaps. Neither real compactness nor
integrality forces $g=0$.
[[theory/g2_divergence/L9343_postbit_defect_growth/_index|L9343 refutes integer-gap and normalized-gap descent on an actual post-bit return]],
including full $D\le9$ for its fixed example.

For A group four blocks, because $(9/8)^4>3/2$; for B group seven,
because $(2187/2048)^7>3/2$. The fixed A source in the sketch gives
five growing returns whose input full depths are $6,5,5,6,6$ and
output full depths $23,25,27,29,31$. These output cuts precede
its bit boundary; they refute a bound from relative height alone.
The fixed B pair gives two growing returns before the complete
output future falls below the next input level. The native crossing
estimate has $q/2$ in place of $3/2$; it is not itself a
positive-three exclusion mechanism.

## All paid outputs can miss a finite minimum window

For the fixed $n$ above, every one of its 109 proper positive
prefixes was followed to actual repetition and reaches the 1,2
cycle. The largest value anywhere in that entire bank of futures is

$$
1033393144493048690469978237161924,
$$

at $j=1$, output time 2. It is below the first GE entry at input
time 4, of value

$$
1550089716739573035704967355742887.              \tag{3}
$$

Every partial GE prefix has multiplier at least one and nonnegative
deposit. All values in the prescribed GE stretch are at least (3).
No choice from the complete paid bank supplies even its first height
crossing, including the part after the source bits end. The earliest
input merger with any bank member is at time 556, value 335, after
price loss 157 and language end 130. This is a counterexample to
finite-window availability, not to an infinite-class supplier.

## Forward price retention is weaker than global minimality

Conditionally, if $n=8u-1$ has word $1110$ followed by infinite GE,
it is automatically a forward price minimum. The first three odd
steps change its odd part to $3u,9u,27u$. At time 4 the state is
$X=(27u-1)/2$. Every subsequent GE state $z$ is at least $X$ and
has depth at most three. Therefore

$$
u(z)\ge\frac{z+1}{8}\ge\frac{27u+1}{16}>u.
$$

Requiring this infinite forward inequality would add no new
restriction to that entry family. The needed minimum ranges over
the whole eventual class, including all sources with a common future.

Indeed the fixed $n$ above has a genuine cheaper predecessor

$$
a=483856689511148540942504670715047,
\qquad \operatorname{price}(a)
=(60482086188893567617813083839381,3),
$$

with literal word $1110110$ and $T^7(a)=n$.
This $a$ is not a binary prefix of $n$; it diagnoses the false
global-minimum inference and is not substituted as the paid output.
For a legal inverse $M_1$ of a depth-three source of odd part $u$,
its odd part is $(128u-17)/243<u$, by solving the affine equation.
Only legal integer inverses are covered.

The stronger fixture $a$ is divisible by 3. A positive-three odd
step always has value 2 modulo 3, so every predecessor of a multiple
of 3 must be even. Thus all ancestors at $a$'s original cut are
$2^k a$, $k\ge0$. For $k>0$ they have depth zero and odd part
$2^k a+1>u(a)$, hence higher price. Cheap ancestry at the original
cut cannot eliminate this fixture; branches joining its later future
are not controlled by this observation.

All 108 paid prefixes of this second, fixed original also reach the
1,2 cycle. Its word begins $11101101110$, then eighteen GE blocks;
the latter end at 137, and price first falls at 164. Its first GE
entry is (3), at time 11. The entire paid-bank maximum is
$688928762995365793646652158107952$, still below (3). Its earliest
paid input merger is at 563, value 335. Its half-prefix is
$241928344755574270471252335357523$, of the same odd part as $a$
and depth 2. These are two separate original-source tests, never
successive replacements of one original in an infinite argument.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|retained evidence]]
recomputes every bank member, cycle, peak, first meeting and price.
A cap that does not reach repetition is an error, not a certificate.
The same carry equations are checked on the native controls. Their
cycles do not satisfy the divergent-input hypothesis, and the
positive-three depth cutoff is never applied to native five.
