---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/controls
desc: "Exact rational and general-forcing controls isolate the missing integer input, including a succinct full-phase word and an exceptional-position repair test."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/controls

***

These controls concern specific failed implications in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|sum-fold sketch]].
None is a positive integer forcing-one countercycle. Their exact checks
are retained under the shared evidence entry point's `--section controls`,
with the elementary map controls in `--section bounds`.

## A primitive word passing every real phase bound

Put $H=37$, $J=17893411524264$, and

$$
\begin{aligned}
p={}&7424487058133643226760315326773094104089923645409653507784052165424058333411159500681369602,\\
q={}&4684329789982734508069668273531137423535988313371414820725252763148986544730991453819737163,\\
a={}&Jp,\qquad t=Jq,\qquad r=(a-t-37)/37.
\end{aligned}
$$

The retained witness is fixed in `evidence/util/full_phase_control.py`;
checking it does not rerun the continued-fraction search that found it.
Positive atanh series with rational remainder bounds certify
$0<a-t\log_2 3<1$. Also $r$ is odd, $0<r<t$ and $t\le64r$.
Define, for $0\le i<t$,

$$
\epsilon_i=\left\lfloor\frac{(i+1)r}{t}\right\rfloor
-\left\lfloor\frac{ir}{t}\right\rfloor,\qquad
\alpha_i=1+37\epsilon_i+37[\,i=t-1\,].                         \tag{1}
$$

Reverse exactly at the positions with $\epsilon_i=1$, and construct the
full source word by the alternating $\alpha_i\pm H$ rule of
[[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_index|L2005]].
The last letter is a reversal. The full word has one unique largest
exponent 112, one exceptional partner 38, and otherwise exponents 1 and
75. Hence its primitive period is $2t$. The positive-word fixed-point
formula gives a positive rational source and every exact phase. In
particular $z_i=\rho(\operatorname{rot}_i\alpha)/D$ is the normalized
sum loop; the signed affine numerator divided by $M$ gives $w_i$;
$u_i=(z_i+w_i)/2,v_i=(z_i-w_i)/2$ reconstruct every original pair.

Exact modular powers give

$$g_D=45812984491,\quad g_M=616318177,\quad
G=28235375084422392907,\quad F=669.$$

The word is rejected by the constrained-source test. Modulo 17,
$2^a+3^t=0$, but its normalized full affine return is $x\mapsto x+14$.
Since the normalization denominator is a power of two, this proves
$17\nmid\rho(w)$, hence $M\nmid\rho(w)$. This control is expressly
outside the $M$-integral residual class.

Nevertheless it satisfies every real phase lower bound. The periodic
profile of (1) has width at most $H+37=74$. Indeed
$\sum_{j<i}\alpha_j=i+H\lfloor ir/t\rfloor$ for $0\le i<t$,
so subtraction of $ai/t$ leaves a term in $(-H,0]$ and a term in
$(-37,0]$. Each run has at most 64 letters and total $A_k\le138$.
The unsigned numerator of $z_i$ dominates in absolute value the signed
numerator of $w_i$, giving

$$\frac{|w_i|}{z_i}\le\frac D M,\qquad
u_i,v_i\ge\frac{z_i}{\Lambda+1}>\frac{z_i}{3}.$$

The backward expansion in L2003 has $t$ positive summands.
Its profile width is at most 74 and its total positive logarithmic drift
is less than one. Thus

$$z_i>\frac{t}{3\cdot2^{75}},\qquad
c_k=\frac{Gu_k}{2^{A_k}}>\frac{Gt}{9\cdot2^{213}}>1.$$

The last inequality and $t>9\cdot2^{75}$ are checked exactly as integer
comparisons. The latter makes $v_i>1$, so every inverse source phase is
greater than one. This proves failure of a phase-only exclusion on the
relaxed rational domain. It leaves the assertion restricted to
$M$-integral words unproved and unrefuted.

### Exact compressed word products

The lower mechanical binary word of length $n$ and weight $k$ consists of
blocks $0^{d-1}1$. Their lengths are $\lfloor n/k\rfloor$ or one more;
the longer-block indicators form the upper mechanical word of length
$k$ and weight $n\bmod k$. Conversely the upper word consists of
blocks $1\,0^{d-1}$ controlled by the lower word. These identities reduce
both lengths by the Euclidean algorithm and apply to products in any
monoid.

The checker uses four-by-four matrices carrying both orientation states
and their affine values. It verifies the recursion against expansion of
every lower and upper word of length at most 80 at every density, then
applies the exact recursion to the fixed large witness. The large-word
result depends on the block identities, not on extrapolating the small
tests.

### First changed-sum repair

Move the extra 37 divisions from the last position in (1) to one of the
first 64 reversal positions. This retains $a,t,H,r$, the unique exponent
112 and hence primitivity, the profile-width bound, and all real phase
inequalities. It changes the sum loop and its numerator, unlike the
fixed-sum operation obstructed by L2006. The exact affine products yield:

| Prime factor of $M$ | Passing exceptional positions among 1--64 |
| ---: | --- |
| 17 | 10, 33, 39, 40 |
| 97 | none |
| 113 | 3 |
| 577 | none |
| 593 | none |

The factor-17 obstruction can therefore be repaired locally, but none of
these 64 words is $M$-integral. This bounded test does not exclude other
positions, several exceptional blocks, or other numerator surgeries.
Even a word passing all five tests would still need full $M$-divisibility
and the remaining source integrality, not merely finitely many residues.

## Two-run deletion fails without a new conductor identity

Take $H=3$, $\alpha=(1,4,1,4,2,4)$ and reversals at positions 1, 3, 5
(zero-based). The full word is
$(1,7,1,1,2,7,1,1,1,7,2,1)$. Multiplication by forcing
$d=4294435855$ clears its entire source denominator and gives a primitive
ordinary integer source. The first two runs have the same shared dyadic
depth 2. Keeping only the last run gives $\alpha'=(2,4)$ and word
$(2,7,2,1)$, whose first value at the same forcing is

$$\frac{3132361512637}{803},$$

not an integer. Thus equal local sharing depth does not preserve the new
conductor after deletion. The control uses forcing $d$, not forcing one.
Keeping the old boundary values would instead require the deleted block
to return an original source value, contradicting primitivity. A possible
repair must change values and prove a new full numerator identity.

## Profile multiplicity is real

For odd $r$, take $t=\lfloor rH/\log_2(3/2)\rfloor$ and distribute run
lengths as $q_k=\lfloor(k+1)t/r\rfloor-\lfloor kt/r\rfloor$. Each run
has normal letters 1 and a final reversal letter $H+1$. Then
$a=t+rH$ and $1<\Lambda<3/2$. At post-reversal starts the periodic
profile lies in an interval of width $Hr/t<1$. Those starts are the
profile's local maxima, since normals decrease it and reversals increase
it. At a global maximum, each of their $r$ backward summands exceeds
$(1/3)(1/2)(2/3)=1/9$, so $\Phi_{\max}>r/9$.

For arbitrarily large odd prime $r$, the two neighboring run lengths
both occur, so the binary reversal word cannot have a smaller period:
the number of repeats would divide $r$ and would force all run lengths
equal. The full positive-height word is also primitive. The proposed
uniform removal of this multiplicity therefore fails even for primitive
rational sources.

Exact checks retain three explicit examples:

| $H$ | $r$ | $t$ | $a$ | Integer part of $\Phi_{\max}$ |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 101 | 517 | 820 | 59 |
| 35 | 101 | 6043 | 9578 | 81 |
| 35 | 503 | 30095 | 47700 | 343 |

All fail $M$-integrality. These controls say nothing against a restriction
using additional ordinary-integer information.

## Required map and lift controls

| Map and starting value | Primitive odd period, exponent total | Failed hypothesis |
| --- | --- | --- |
| $3x-1$, 5 | $(2,3)$ | Negative forcing; no even-even primitive constant-height presentation |
| $3x-1$, 17 | $(7,11)$ | Same |
| $3x+1$, $-1$ | $(1,1)$ | Negative source; no even-even primitive presentation |
| $3x+1$, $-5$ | $(2,3)$ | Same |
| $3x+1$, $-17$ | $(7,11)$ | Same |
| $5x+1$, 13 | $(3,7)$ | Different multiplier; no even-even primitive presentation |
| $5x+1$, 17 | $(3,7)$ | Same |

For each listed word, any repetition making both totals even has a half
shift equal to a whole number of primitive periods and therefore height
zero. The checker verifies fourfold repetitions explicitly; the general
statement follows from the parity of the two primitive totals.

The local positive pair $(213,35)\mapsto(5,53)$ is valid with exponents
7 and 1 and height 3. It gives a large twisted reversal $-67\mapsto13$.
But neither paired difference is divisible by 9, whereas the normalization
for a globally closed integer source requires the full 3-part of
$2^6-1=63$. It tests the local/global distinction, not the target itself.

The positive $3x+59$ cycle
$(133,229,373,589,913,1399)$ has exponent word $(1,1,1,1,1,5)$ and
$H=2$. It satisfies the complete source normalization with $G=5,F=3,c=19$;
at forcing one the quotient is $19/59$. It also has denominator
$\delta=5$ in its positive swap loop, with no lower allowed height.
The sum phase bound at forcing 59 gains $\log_2 59$, so it is not subject
to the forcing-one exclusions.
