---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/quotient_controls
desc: "Certified minimum enumeration separates zero canonical arrays from inverse additions and preserves the two-conductor unit gap."
tags: []
sources: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:18:52Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/quotient_controls

***

Let $A=3^t$, $T=2^a$, $D=T-A$, $M=T+A$, $q=2^h$,
$P=qT$ and $Q=T/q$. The canonical half paths are

$$x=r+2Pk,\quad X=R+2Ak,\quad y=s+2Ql,\quad Y=V+2Al.$$

Under exchange, [[theory/g0_cycles/L2846_exchanged_half_quotient_pinning/_index|L2846 gives the exact pinned equations]]

$$R-s=2Dk+2Qj,\qquad V-r=2Dqk-2Aj,\qquad l=qk+j.$$

Unit endpoint bounds give $0\le j<q$ and $Dk+Qj<A$.
At a balanced cut, $j=0,k=l$. If a legal midpoint word exists,
its canonical input would be $(r+s)/2$, while its actual fixed input
would be $(r+s)/2+2Tk=(x+y)/2$. These must not be conflated.
Existence of that word is still a gap; L2845 exhibits legal-word holes.

## Complete cycle cells from a minimum bound

For a positive $3x+d$ cycle of length $n$ and total $K$, multiplying
its equations gives, with minimum $b$,

$$2^K=\prod_i(3+d/x_i)\le(3+d/b)^n.$$

For $d>0$ and $2^K>3^n$, let $B$ be the largest nonnegative integer
with $(3B+d)^n\ge2^K B^n$. Exact doubling and binary search certify
this inequality at $B$ and its failure at $B+1$. Every cell member has
minimum at most $B$. Follow each odd candidate minimum up to $B$ until
it drops below that minimum, returns, or takes $n$ steps. There is no
value cutoff. A primitive period $p$ contributes to the cell precisely
if $p\mid n$ and its total multiplied by $n/p$ equals $K$; it then
contributes $p$ distinct rooted words, not $n$.

For all periods less than $N$, use the smallest integer $K$ with
$2^K>3^n$ at each $1\le n<N$, then maximize the resulting bounds.
This bounds all shorter ordinary cycles. Coprime leastness additionally
restricts $\gcd(b,d)=1$ and must be kept separate from ordinary leastness.

## Pinned controls

All five specified coprime cycles have nonconstant absolute half-height,
zero full canonical carries, zero oriented half quotients and canonical
half endpoints in $(0,2A)$. Each complete half cell is empty.

| $d$ | $(t,a)$ | coprime minimum | full rooted count | inverse-addition sum over cuts | shorter-coprime minimum bound |
| ---: | --- | ---: | ---: | ---: | ---: |
| 49 | $(11,19)$ | 25 | 22 | 101 | 7191 |
| 67 | $(8,15)$ | 17 | 16 | 101 | 2131 |
| 149 | $(13,21)$ | 667 | 26 | 374 | 21868 |
| 191 | $(12,23)$ | 47 | 24 | 350 | 28033 |
| 245 | $(11,19)$ | 167 | 44 | 527 | 35959 |

The forcing-245 full cell also contains a noncoprime cycle of minimum
125; the addition sum in the table concerns the named coprime cycle.
The forcing-49 cycle is not least among ordinary nontrivial cycles:
$(35,77)$ has period two. At forcing 245, 49 is already an exponent-three
fixed point. At 67,149,191 the only shorter ordinary cycle is the standard
fixed point $d$. The retained code certifies these assertions over the
complete shorter-period range, not over a selected start cutoff.

The controls at 49,67,149,245 retain $D$ after normalization; 191 retains
$M$. [[theory/g0_cycles/L2850_zero_quotient_target_transfer/_index|L2850 refutes the relaxed target transfer using either one conductor]].
None of these controls retains both full conductors as an ordinary unit
source. None has all-cut zero inverse additions.

Inverse insertion chooses $j\in\{0,1,2\}$ and forms
$\mathrm{raw}=(2^b(r+Lj)-d)/3$, then reduces modulo $2^bL$.
At forcing 67, for example, the first backwards prefix at minimum 17
has $b=3,j=2,\mathrm{raw}=-9$. Its reduction adds a modulus despite
zero full carries and zero half quotients. These are three different
arrays. [[theory/g0_cycles/L2839_cyclic_noaddition_characterization/_index|The all-cut characterization]]
restricts below-mean-two words to $d=1$, or $d=7$ with no letter two.
It cannot be discarded when assessing the remaining unit mechanism.

The larger complete controls obey the same endpoint and quotient bounds,
retain $D$ and have no half targets:

| $d$ | $(t,a)$ | coprime minimum | full rooted count | inverse additions | shorter-coprime bound |
| ---: | --- | ---: | ---: | ---: | ---: |
| 109 | $(15,26)$ | 19 | 30 | 284 | 42105 |
| 139 | $(37,68)$ | 11 | 74 | 860 | 165699 |
| 179 | $(31,55)$ | 5 | 62 | 1045 | 213383 |
| 211 | $(23,44)$ | 37 | 46 | 803 | 251530 |
| 251 | $(20,37)$ | 91 | 40 | 880 | 96957 |

These are additional finite tests, not an exhaustion theorem.

## Denominator and bounded first tests

Every reduced rational half-cycle denominator divides $D$. The exact
least denominators in the six tested cells are:

| source denominator | $(t,a)$ | least half denominator |
| ---: | --- | ---: |
| 11 | $(4,7)$ | 47 |
| 49 | $(11,19)$ | 347141 |
| 67 | $(8,15)$ | 73 |
| 149 | $(13,21)$ | 502829 |
| 245 | $(11,19)$ | 347141 |
| 191 | $(12,23)$ | 31 |

For prime $D$, absence of denominator one forces every remaining word
to have denominator $D$; the code supplies a legal example. Otherwise,
73 and 31 are the least prime divisors and complete scans at those
forcings show attainment. Thus general monotone or divisor transfer of
denominators fails. Transfer from denominator one is still the open target.

A declared bounded collection consists of all coprime minima at most
4000, primitive periods at most 80 and odd $d\le1001$ prime to three,
without a value cutoff. After requiring nonconstant **absolute** half-height
and strict slope it contains 205 sources: 143 have the endpoint bounds,
161 the pinned-digit range, and 142 both bounds and zero half quotients.
None has all-cut no-addition. Signed-height nonconstancy alone is not the
source-domain test.

For forcing seven without letter two, a complete search through primitive
period 400 has minimum bound 698465. Its only coprime cycle is $(5,11)$
with word $(1,3)$ and totals $(2,4)$, outside strict slope. The unbounded
no-two cycle question remains open. Both finite domains are rerun by the
full [evidence command](evidence/_index.md); they are omitted only by
its documented quick mode.
