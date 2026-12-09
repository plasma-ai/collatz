---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives
desc: "Exact additive norm certificates, the original-order ideal minimum, a repeated-word obstruction, and the open uniform primitive-word selector."
tags: []
sources: []
created: 2026-10-25T00:42:30Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives

[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/evidence/_index|evidence/]]: Exact dyadic identities, resultants, complete finite selector failures and retained scalar and ideal witnesses.

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of
nontrivial positive shortcut cycles]]. It remains open. This approach seeks
word-dependent additive representatives with full conductor retained. Its
successful finite constructions and its obstruction are author-recorded;
neither supplies a uniform primitive-word selection theorem.

## End-to-end argument and its missing link

For a positive accelerated word $w=(e_0,\ldots,e_{K-1})$, put
$E_j=\sum_{i<j}e_i$, $A=E_K$ and

$$
\rho=\sum_{j<K}3^{K-1-j}2^{E_j},\quad
\Delta=2^A-3^K,\quad
B=\mathbb Z[1/2][z]/(z^K-2^A),\quad
\beta=z-3,\quad P=\sum_{j<K}2^{E_j}z^{K-1-j}.
$$

1. **Held.** A hypothetical nontrivial positive integer cycle gives a
   primitive word other than $(2)$ with $\Delta>0$ and
   $\Delta\mid\rho$. Conversely these two arithmetic conditions give
   a positive odd integer at every rotation: the identity
   $2^{e_i}\rho_{i+1}=3\rho_i+\Delta$ preserves integrality, and
   the rotation numerators and $\Delta$ are odd.
2. **Held, L1122.**
   [[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|Full closure
   is $P\in\beta B$]]. Any $y=hP+\beta g$ with nonzero determinant
   must then have odd norm divisible by $\Delta$. Reducible algebras
   require determinant nonvanishing separately.
3. **[GAP 1] Open.** Construct, from every hypothetical nontrivial
   primitive positive integer word, $h,g\in B$ such that
   $0<\operatorname{odd}N(hP+\beta g)<\Delta$. Support may depend
   on the entire word. No construction using the positive forcing $+1$
   and multiplier three uniformly is known here.
4. **Held conditional on step 3.** Steps 2 and 3 contradict full closure
   and would prove L526. A ladder indexed by fixed carry complexity does
   not complete step 3.

The exact algebraic optimization is

$$
I=(\beta,P)=(\beta,G),\qquad G=\gcd(\Delta,\rho),\qquad
\operatorname{odd}N(y)=G[I:yB],\qquad G\le\mu_B\le\Delta.
$$

Equality $\mu_B=G$ is equivalent to principality of $I$. Assuming
$G<\Delta$ would already assume nonintegrality, and even that assumption
does not generally supply small norm. The
[[theory/g0_cycles/L1123_repeated_word_norm_masking/_index|word $(1,2,2)^5$
has $G=\Delta/5$ but $\mu_B=\Delta$]]. It refutes the all-word
equivalence between nonintegrality and strict additive norm saving.
Primitive-root preprocessing repairs this example. The status of uniform
primitive selection remains open, with no independently confirmed weaker gap.

## Two explicit original-order certificates

For $w=(1,2,2)^2$, $K=6,A=10$ and $\Delta=295$, take

$$
P=(z^2+2z+8)(z^3+32),\qquad
g=\frac{32-z^3}{64},\qquad y=P+(z-3)g.
$$

The factors $z^3-32$ and $z^3+32$ differ by the dyadic unit 64.
Thus $g$ is the idempotent selecting the second component: $y=P$ on
the first and $y=\beta$ on the second. Exactly,

$$
N(P)=0,\qquad N(y)=-2^{26}\cdot59,\qquad
\rho=1357,\quad G=59,\quad 0<59<295.
$$

This repairs nonvanishing and smallness together on this reducible
fixture. It also shows why division by a regular factor of $P$ cannot
characterize additive selection: every such quotient still has norm zero.

For the lower mechanical $(K,A)=(41,65)$ word with prefixes 12 and 13
raised by one, define $\alpha=z^{12}/2^{19}$. Then
$\alpha^{41}=2$, $\alpha^{65}=z$, and

$$
\beta=2\alpha^{24}-3,\quad
F=\sum_{j<41}\alpha^{41E_j-65j},\quad
P=\alpha^{2600}F,\quad
f=\alpha^{40}(\alpha-1)F
 =1-\alpha^{39}+\alpha^{40}-\alpha^{15}+\alpha^{16}.
$$

Let $\pi=\alpha^3-1$, $S=\sum_{j=0}^7\alpha^{3j}$ and

$$
y=\sum_{j=0}^{4}(-\alpha^{3j}+2\alpha^{3j+1})
   +\sum_{j=0}^{7}\alpha^{16+3j}+\alpha^{39}.
$$

Direct multiplication gives $f=\pi y$ and
$2S\pi-\beta=1$. Divisibility also follows modulo $\pi$:
$f=2\alpha-1$, while $\alpha^3=1$ and $\alpha^{41}=2$
give $\alpha^2=2$ and hence $2\alpha=1$. Since
$\alpha^{-2560}=2^{-63}\alpha^{23}$, the original-order identity is

$$
h=2^{-62}\alpha^{23}(\alpha-1)S,\qquad
g=-y,\qquad y=hP+\beta g.
$$

All denominators are powers of two. The exact norms are

$$
N(f)=570974888453669833,\quad N(\pi)=7,\quad
N(y)=81567841207667119<\Delta=420491770248316829.
$$

This repairs the specific representative in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|two-prefix
counterexample]]. It uses an explicit unit-modulo-$\beta$ identity, not
an assumed reduced denominator. The special divisibility pattern has no
proved extension to arbitrary prefix changes.

## Finite repair tests and exact failure points

The selector that keeps $P$ on nonzero components and uses $\beta$ on
zero components is not uniform. Let $v$ be the lower mechanical $(29,46)$
word with prefixes 12 and 13 raised and use $w=v^2$. With
$g=(2^{46}-z^{29})/2^{47}$, the candidate $y=P_w+\beta g$ has

$$
\operatorname{odd}N(y)=264320742197718287112467443
 >\Delta_w=241631459895276264674893207.
$$

The smallness failure is exactly the raw base-word failure. Nonvanishing
alone does not control size.

For temporal runs, raise the mechanical $(41,65)$ prefixes
$s,\ldots,s+L-1$. The multiplier $u=\alpha^{24}-1$ satisfies
$2u-\beta=1$ but costs $N(u)=2^{24}-1$ in norm. Consider division by
all $\alpha^a\pm1$ with $1\le a<41$ and all
$1\pm\alpha^a\pm\alpha^b$ with $1\le a<b<14$ whose nonunit odd
norm is coprime to $\Delta$, allowing every product with exact dyadic
quotient. Exhaustion terminates because each division strictly lowers
the positive odd norm. The exact minima in this specified divisor set are:

| $(s,L)$ | Raw odd norm | Best direct quotient | Best quotient after $u$ |
| --- | --- | --- | --- |
| $(9,29)$ | 666885732261959617141 | 13609912903305298309 | 13609912903305298309 |
| $(9,12)$ | 451495680482089779891 | 150498560160696593297 | 150498560160696593297 |
| $(8,30)$ | 438963260106252145337 | 438963260106252145337 | 438963260106252145337 |

All three remain above $\Delta$. A larger divisor set or an unrelated
additive correction is not refuted. The attempted repair fails because
the removable factors do not recover more than the multiplier's norm cost.

Each of these words has a scalar signed certificate with denominator
$\Delta$, respectively

$$
x_7+x_{32}-x_5=\frac{-378532306531293601}{\Delta},\quad
x_0+x_{17}-x_{29}=\frac{-270051574440113617}{\Delta},\quad
x_7+x_{32}-x_5=\frac{-364665204576434155}{\Delta}.
$$

All 35 admissible three-prefix raises in $(41,65)$ left unresolved by
the raw norm and the specified greedy binomial-divisor rule also have
signed triples from the extended rotation/block-quotient list. For example,
prefixes $(2,3,30)$ give
$x_0+a_{2,4}-x_{24}=291585072304188879/\Delta$, where
$a_{s,k}=(x_s+1)/2^k$. Their complete words and witnesses are retained.
This is finite complementarity, not a theorem forcing a bounded-support
scalar residual whenever a norm selector fails.

The eight raw-failing temporal runs in this cell with $G>1$ have exact
original-order certificates as well:

| $(s,L)$ | $G$ | Found odd norm |
| --- | --- | --- |
| $(3,13),(3,33),(6,25),(7,7),(12,4),(23,15)$ | 19 | 57 |
| $(8,13),(10,23)$ | 29 | 16385 |

Integer coefficient vectors found by a lattice heuristic are retained
with literal $hP+\beta g$ identities. The checker uses exact arithmetic
and does not rerun the heuristic. These certificates need no assertion of
principality. Computing $G$ here is a finite diagnostic, not a uniform
nonintegrality premise.

For the separate word $(1,1,2,2,1,2,2,2)$, put
$\alpha=z^5/2^8$, so $\alpha^8=2$ and
$\beta=2\alpha^5-3$. With $\pi=\alpha^3-1$,

$$
F=\pi y,\quad
y=2+2\alpha+2\alpha^2+\tfrac32(\alpha^3+\alpha^4+\alpha^5)
 +\tfrac54(\alpha^6+\alpha^7),\quad
\beta+2\alpha^5\pi=1.
$$

Consequently $y=(\alpha^2/2^{10})P+\beta y$ and
$N(y)=-1/1024$, while $\rho=12377$, $\Delta=1631$ and the raw
odd norm is 7. This removes that particular mod-7 factor; it establishes
no synchronous-mixture theorem.

## Degree choice, calibration and controls

Changing degree gives a sound interface, not a free transfer of norm
smallness. For $k\ge1$, $A=a+sk$, $K=b+rk$, consider

$$
C=\mathbb Z[1/6][t]/(2^a t^k-3^b),\qquad
\kappa=3^rt-2^s.
$$

Substitution gives $C/(\kappa)=\mathbb Z/\Delta\mathbb Z$;
the prime-to-six part of $N(\kappa)$ is $\Delta$. The leading
coefficient is a unit, so this is a free rank-$k$ algebra. For
$k=K,s=r=1,b=0$, $z=2/t$ identifies it with $B[1/3]$; for $k=1$
it is the scalar ideal $(\Delta,\rho)$. Clearing powers of three can
increase an original-$B$ odd norm, and embedding a scalar numerator as
a constant raises its norm to the $K$th power.

The small-block identities are

$$
x_i+1=2^{k_i}a_i,\qquad
3^{k_i}a_i-1=2^{\ell_i}x_{i+1}
\quad\text{for blocks }(1^{k_i-1},\ell_i+1).
$$

On one positive integer orbit all $x_i,a_i$ are positive odd integers.
The one/two-block calibration is supplied at its stated scope by
[[theory/g0_cycles/L1060_signed_block_and_motif_calibration/_index|L1060's
signed residuals and complete finite remainders]]. Its infinite tails
consume L328's published logarithm estimate with the disclosed source
qualification; that external proof is not rederived here. The exact
finite check is not a replacement for it. None of L1122, L1123 or the
finite additive identities uses that estimate. The elementary one-block
identity $P(z-2)=2^K(2^\ell-1)$ gives
$\operatorname{odd}N(P)=(2^\ell-1)^{K-1}$, illustrating the difference
between scalar and degree-$K$ certificates.

The full-conductor norm implication preserves actual controls:

| Cycle | $\Delta$ | Raw odd norm | Odd norm after tested divisor rule |
| --- | --- | --- | --- |
| $3x+1$ through $-17$ | $-139$ | 54905 | 139 |
| $3x-1$ through $17$ | $-139$ | 54905 | 139 |
| $5x+1$ through $13$ | 3 | 225 | 225 |
| $5x+1$ through $17$ | 3 | 9 | 9 |
| $3x+1$ through $-5$ | $-1$ | 1 | 1 |

Positive $+1$ is used in the positive block quotients; multiplier three
is used in their equations and the logarithmic margin. No counterpart
of this positive arithmetic input is supplied for uniform norm smallness.
The structural ideal argument alone is insensitive to these distinctions.

## Remaining obligation and scope of the failures

[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|L1056 defeats the raw
norm supplier]], and multiplication by algebraic integers cannot save its
odd norm. It does not defeat unrestricted additive correction.
[[theory/g0_cycles/L1054_additive_congruence_compression_obstruction/_index|L1054
has a specified polynomial-choice and controlled-gcd scope]], which must
not be extended to every integer-only selection rule. Relative norms
preserve the final absolute norm.

The product-order calculation in
[[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_proof|L1122's proof]]
separates component smallness from lifting into the original order.
L1123 shows a further limitation: an overorder may absorb a nonintegral
closure defect entirely. Primitive reduction removes its displayed word;
absence of such masking would still not prove the needed ideal minimum.

The failed run multiplier has an exact finite counterexample set, and
the scalar and ideal repairs succeed on their specified inputs. No
credible uniform supplier follows from them. The unresolved statement is
simultaneous regularity and strict norm saving for arbitrary primitive
words, using integer-orbit structure without assuming $G<\Delta$.
No impossibility theorem for every such construction is claimed.

[[research/g0_cycles/integral_conductor_systems/norm_repair|The direct
norm-correction test]] checks a different local repair on the L1056 word:
all 122 single and 7320 two-position signed monomial corrections to its
normalized 21-term representative fail to decrease the exact odd norm.
That finite trap leaves larger support, dyadic coefficients and temporary
increases outside its scope; it does not settle the uniform selector above.

All retained finite statements are recomputed by
[the evidence driver](evidence/_index.md). The obstruction's universal
quantifier is justified by L1123's monic-polynomial proof, not by finite
search. Bounded searches for primitive masking examples are discovery
procedures only; their absence of a witness supplies no new premise.
