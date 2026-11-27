---
name: research/g0_cycles/global_large_reversal_returns/arithmetic_obstructions
desc: "Exact failures of automatic compensation and a rational large-minimum family; the surviving ordinary sum-integrality gap."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T20:29:55Z
---

# research/g0_cycles/global_large_reversal_returns/arithmetic_obstructions

***

This page separates false auxiliary estimates from the open positive
ordinary-integer source problem. The identities and finite examples are
author-recorded. The
[[research/g0_cycles/global_large_reversal_returns/evidence/_index|shared exact checks]]
reconstruct the specified words and failures from the formulas below.
The full proof sketch is on the
[[research/g0_cycles/global_large_reversal_returns/_index|ordinary-return research page]].

Use $B=2^H$, $c=B-1$, $U=X-BY$, $S=X+BY$ and $W=c-U$ as in
[[theory/g0_cycles/L2057_constant_height_digital_clock/_index|L2057's normalization]].
These differ from the older coordinate $U/b$ and constant $(B-1)/b$.

## Arbitrary anchored offsets

At $H=3$, take normalized word $(1,2,1^8,4,4,4)$ with reversals
at zero-based indices $10,11,12$. This has $t=13,a=23$ and a
positive rational ordinary source. From the first block start to the next,

$$W'=\mu+\lambda W,\qquad
\mu=-\frac{73269}{8192},\quad\lambda=-\frac{177147}{32768},$$
$$W=\frac{7290900}{1426133},\qquad
W'=-\frac{52170606}{1426133}.$$

Thus arbitrary anchor offsets need not be positive. There are two
separated normal ones-runs, outside L2056. Terminal references in L2062
repair offset positivity by allowing a rational centre with its exact
residue; that residue cost must then be retained.

The local ordinary integer transition $(213,35)\mapsto(5,53)$ at
$H=3$ has exponents $(7,1)$. Relabelling gives $(X',Y')=(53,5)$,
$U=-67\mapsto13$ and $W=74\mapsto-6$. It is legitimate; its next
exponents do not continue constant height. It is not in the small positive
$W$ interval used by L2056 and is not a closed ordinary source.

## Rational shadow cost

For a normal motif $v$ of length $\ell$ and total $E$ with
$3^\ell>2^E$, the negative rational reference has magnitude
$p/d=\rho(v)/(3^\ell-2^E)$. Repetitions followed by reversal $r$
give, when the same reference is used at consecutive anchors,

$$V=cp-dU,\qquad
V'=c\left(p+\frac{3p-d}{2^r}\right)
 -\frac{3^{\ell s+1}}{2^{Es+r}}V.$$

For $v=(1,1,2)$ the reference is $19/11$ and the exact clock is
$v_2(V)=4s+1$. A positive integer reference $q_0$ following $s$
copies with odd endpoints must satisfy

$$11q_0\equiv19\pmod {2^{4s+1}}.$$

For $s\ge1$, its least positive solution is
$(19+j_s2^{4s+1})/11$, where $1\le j_s\le10$. Hence
$q_0>2^{4s+1}/11$. No bounded integer dictionary covers this family.
The evidence follows these exact paths for $s=1,\ldots,12$ and checks
the rational shadow on eighteen positive rational words.

Allowing arbitrary rational references does not bound their arithmetic
cost. For $v=(1^{\ell-1},2)$, $\ell\ge2$, the reduced reference is

$$\frac{3^\ell-2^\ell}{3^\ell-2^{\ell+1}}.$$

The numerator and denominator are coprime because their difference is
$2^\ell$ and both are odd. Their sizes grow exponentially even though
the rational value stays bounded. The clock after denominator clearing
depends on this numerator, not just on the real size of the centre.

## Actual-root size relaxations

The common-prefix identity of L2059 remains exact when $N=3^n>q=2^m$,
but its simple sufficient inequality $D>C(B+1)R$ is false at

$$H=1,\ n=3,\ m=4,\ b=(0,1,1,1,1),\ R=19,$$
$$D=2428309,\quad C=103427,\quad (B+1)R=57.$$

Here $D<57C$ but $\gcd(D,C)=1$, so the exact divisor test still
rejects the word. L2060's residue trap also rejects it since
$27\cdot19<16^3$. A failed size relaxation does not invalidate either
exact identity or the more precise arithmetic condition.

For unequal prefixes the weighted cancellation cost is also nonautomatic.
Take $n=4H$, $m=\operatorname{bitlength}(3^n)+1$, and three normal
prefixes with one $2$ at adjacent positions near $n/3$, all other
normal letters one. At $H=5$, the minimum cyclic weighted ratio is
$s/t=3620736145/3688760593$, with

$$tR_0=13606954712469711649,\qquad q^2<33tR_0.$$

The actual reversals are legal and $N/q<s/t$. The same insufficient
cost bound occurs at $H=11,21,37$. Exact gcds exclude each checked
word; this refutes only the claim that the sufficient cost inequality
holds automatically. L2061's integer digit compensation removes this
cost for a fixed small alphabet when the denominators are equal.

## Unequal-denominator compensation

Subtracting a constant reference from unequal denominators produces

$$\Delta_i=(q_0-N)R_i-(q_i-N)R_0.$$

At $H=5,n=20,q_0=2^{33},q_i=2q_0$, take adjacent defect prefixes
with $R_0=3688760593,R_i=3620736145$. Their difference is
$\delta=68024448$, but

$$\Delta_i=-32033351194221002624\equiv47128960\pmod\delta.$$

The unchanged integer digit quotient therefore does not exist.
A replacement must preserve enough arithmetic after this determinant
cost, rather than assuming division by the adjacent-swap factor.

The unequal-block residue trap in L2060 can bypass this failure if the
prefixes share enough low bits. Its finite alphabets take
$n_i=4H+i$, $i=0,1,2$, a single normal $2$ at position
$2H+(i\bmod2)$, and all other normal letters one. Set
$A_0=\operatorname{bitlength}(3^{n_0})-1$ and
$A_i=\operatorname{bitlength}(3^{n_i})+i$ for $i>0$.
At $H=5,11,21,37$, the common modulus $Q=2^{2H+1}$ satisfies both
trap inequalities and the three fixed values are distinct. Hence every
odd cyclic ordering over each alphabet using incompatible types is excluded.
With the defect instead at position one or two, the modulus is only four
and $T>Q$ at those heights. A large shared modulus is not automatic.

## Positive rational words with large minima

For $H\ge5$ and odd $k\ge23$, let

$$n_i=3H+(i\bmod3),\quad t=\sum_i n_i,\quad
a=\lceil t\log_2 3\rceil,$$
$$T_i=\sum_{j<i}n_j,\qquad
A_i=\lfloor aT_{i+1}/t\rfloor-\lfloor aT_i/t\rfloor.$$

The normal prefix has two letters $2$, at zero-based positions
$j_1=\lfloor H/2\rfloor+(i\bmod2)$ and
$j_2=j_1+H+(i\bmod3)+1$, and every other normal letter is one.
Its final reversal is $\rho_i=A_i-(n_i+1)$.
Since $a/t>3/2$, $\rho_i>n_i/2-2\ge3H/2-2>H$, so it is legal.
Each prefix has three separated runs of ones. The construction with odd
$k$ gives a constant-height positive rational source.

Here is a uniform real lower bound, independent of a census. Put
$\beta=3^t/2^a\in(1/2,1)$ and $\lambda_i=3^{n_i}/2^{A_i}$.
The mechanical totals put every nonempty cyclic segment product between
$\beta/2$ and $2$. Also $R_i/3^{n_i}>1/2$: its first two numerator
terms already give $1/3+2/9>1/2$. The positive cyclic return of
$\sigma=S/(B+1)$ has $k$ terms, each greater than $\beta/4$.
Therefore

$$\sigma_i>\frac{k\beta}{4(1-\beta)}.$$

The signed $U$ return has the same positive weights with alternating
signs and denominator $1+\beta$, while the unsigned return has
denominator $1-\beta$. Hence

$$\frac{|U_i|}{S_i}\le\frac{c}{B+1}\frac{1-\beta}{1+\beta}.$$

Since $X=(S+U)/2$, $Y=(S-U)/(2B)$, their common lower bound is at
least $\sigma(1+B\beta)/(B(1+\beta))>\sigma\beta/(1+\beta)$.
Both block values therefore exceed $k\beta^2/[4(1-\beta^2)]>k/12$.
Inside a normal prefix, letters
one increase a positive value, while either of its two letters two
decreases it by a factor strictly less than $4/3$. Thus every ordinary
phase exceeds $3k/64>1$.

This is a rational construction, not a claim about integral source
existence for all its parameters. At $k=41$, exact reconstruction gives:

| $H$ | $t$ | $a$ | $\lfloor\min x_i\rfloor$ |
|---|---|---|---|
| 5 | 655 | 1039 | 31 |
| 11 | 1393 | 2208 | 159 |
| 21 | 2623 | 4158 | 33 |
| 37 | 4591 | 7277 | 48 |

At $H=37$, all $W$ clock magnitude inequalities also hold. The common
residue modulus is $2^{19}$, below $T$. No cyclic choice of one of the
three run anchors per block makes every offset at most the next clock
threshold; the evidence checks all such choices by a three-state cyclic
reachability recurrence. The reduced difference denominator has 7278 bits
and the ordinary source denominator 14553 bits.

These examples are not hard instances for the terminal residue test.
For $H=5,11,21,37$, all six prefix types fail L2062's least-positive
terminal residue test, independent of their legal final reversal exponents.
The least-residue/upper-bound ratio at $H=37$ exceeds
$69941623035352097419048$. The checked words at $k=19,41,101$ also
have no positive integer entry $C=Nu+qv$ with $u,v>0$ odd.
Thus magnitude inequalities fail to supply the arithmetic, but the stronger
exact arithmetic excludes these retained alphabets.

## An admissible entry still needs the ordinary sum

The height-31 word of
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|L1083's difference-graph counterexample]]
has $t=11545611$, $a=23091106=2t-116$, final reversal 32 and
all preceding exponents at most 24. It closes with integral $U=1$
and has $C=N+q$, so its unique positive entry is $u=v=1$.
Every digital clock is valid, yet $a<2t$. The sum reconstruction has
one phase strictly between 1 and 2 and another below $1/B$; it is
not an integral ordinary source. The
[[theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence/_index|constant-memory height-31 replay]]
checks the whole return. Universal rejection of every integral difference
entry, strict descent $v<u$ at every entry, or an exponent-accounting
contradiction using only integral $U$ and the clocks is therefore false.

The stronger combined hypothesis of constant height, integral $U$ and
all ordinary values at least one is not refuted here. Varying-height
examples do not decide that question.

For the full ordinary return put $Z_i=Y_i+U_i/c=(X_i-Y_i)/c$.
Eliminating $R_i$ gives

$$Z_{i+1}=\lambda_iZ_i+\frac{B+1}{Bc}U_{i+1},$$
$$(1-\beta)(cY_0+U_0)
 =\frac{B+1}{B}\sum_{j=1}^k U_j\prod_{\ell=j}^{k-1}\lambda_\ell. \tag{*}$$

At an ordinary $Y$ minimum on a positive-to-positive contracting edge,

$$Y\le\frac{\lambda Bu+v}{Bc(1-\lambda)}.$$

This is below one for the height-31 $u=v=1$ loop. In general, the
minimum is not known to lie on such an edge; an expanding edge gives no
upper bound; and negative excursions in (*) remain uncontrolled by the
entry residue. Replacing their signs by absolute values discards the
potential gain and yields only rational estimates too weak above.

The missing input is a uniform relation between an admissible positive
integer difference entry and the signed ordinary sum, or an equivalent
sum-integrality contradiction. It is unknown, not refuted. The tested
compensations and residue criteria do not supply it.
The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|coupled lattice repair]]
proves a fixed-winding divisor and a finite contracting-component reduction.
Its local endpoint-power and finite-residue failures are retained with exact
integer witnesses. Uniform component control and unit-forcing cycle exclusion
remain open. The height-31 tests consume L2002 and do not enlarge the
ordinary exclusion already supplied by L1084 together with that classification.

## Literal control cycles

For multiplier $M$ and forcing $d$, direct composition gives
$x'=M^\ell x/2^E+d\rho_M(v)/2^E$. The deciding closure equation is
$x=d\rho_M(v)/(2^E-M^\ell)$. The exact control checks give:

| Map and start | Word | $\rho_M$ | $2^E-M^\ell$ |
|---|---|---|---|
| $3x-1$, 5 | $(1,2)$ | 5 | -1 |
| $3x-1$, 17 | $(1,1,1,2,1,1,4)$ | 2363 | -139 |
| $5x+1$, 1 | $(1,4)$ | 7 | 7 |
| $5x+1$, 13 | $(1,1,5)$ | 39 | 3 |
| $5x+1$, 17 | $(1,3,3)$ | 51 | 3 |

Negating the first two cycles gives the negative $3x+1$ cycles through
$-5,-17$; the remaining negative control is $-1$ with word $(1)$.
Their doubled primitive representations have $H=0$. They are outside
the positive source hypotheses, while the $3x-1$ map changes the sign
of the affine offsets and therefore of the positive-entry argument.
For $5x+1$ the equal-prefix sufficient inequality would use
$25^n\le2^{2m+n}$ rather than $9^n\le2^{2m+n}$; the terminal
reference based on the fixed negative point $-1$ also does not transfer.
Its two positive control words do not satisfy the equal-denominator
nonconstant-digit hypotheses. Scaling forcing multiplies all affine
offsets and short-interval bounds. No forcing-equivariant exclusion
of any of these cycles is asserted.
Their primitive length and exponent total are coprime, so an even-even-only
cycle reduction passes them vacuously. The missing bridge from that scope
to arbitrary primitive sources is not supplied by these control checks.
The forcing-59 constant-height cycle through 133, with primitive totals
$(6,10)$, gives a nonvacuous even-even control and is retained by the
complete signed-sum lattice calculation.

## Interface with one normal exponent two

Consider a crossing-to-reversal segment with $n-1$ normal letters,
one of them two at zero-based position $m-1$, and all others one.
Direct summation gives its numerator

$$R=3^n+2^m3^{n-m}-2^{n+1}.$$

The total is $n+\ell$ when its final reversal is $\ell>H$.
An integral input $r$ and output $s$ therefore satisfy
$cR-3^nr=2^{n+\ell}s$, and in particular

$$r\equiv cR(3^n)^{-1}\pmod {2^{n+H+1}}.$$

A uniform descent theorem for every small crossing input $0<3r<c$
would be a local statement stronger than the family closures proved here.
A crossing segment need not start immediately after a reversal, which is
where the blocks in L2056--L2062 start.

For complete reversal blocks with a single normal two, L2056 covers a
two at either end of the normal prefix. L2060 covers a fixed common
internal prefix at arbitrary odd count with nonconstant final totals.
L2061 also covers two adjacent defect positions when length and total
are common and $2^A>3^n$. These give uniform profile restrictions on
specific classes; they do not prove every such local return decreases.
When positions, lengths and totals all vary, the displayed residue
classes need not agree, and the unequal-denominator determinant may lose
the digit factor. Neither a general normal-defect/profile bound nor an
arbitrary single-two descent follows from these criteria.

An all-normal-one exclusion at the level of the difference conductor
alone has a weaker source premise than L2056, which uses $a<2t$ from
the ordinary source. Their shared family consequence does not identify
their full statements. The unresolved extension must keep this distinction.

## Possible replacement inputs

Three directions require additional mathematics before they provide a full
repair. First, an entry-dependent sum-conductor estimate must distinguish the
height-31 entry $u=v=1$ from a full ordinary source; that entry passes the
local test and fails the sum. Second, an unequal-denominator compensation
must handle the nonzero remainder $47128960$ above without losing its
useful 2,3 factors. Third, a joint constraint on adaptive run anchors and
terminal residues could be tested on the height-37 word: all clock magnitudes
and the anchor-choice test permit it, while its terminal residue rejects it.
These first tests expose the missing inputs. No constructed global invariant
covering their complements is asserted.

The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed-sum repair]]
replaces the first direction's local cost bound by an exact positive
coordinate on the whole integer component. Its finite contracting-component
reduction has a complete forcing-59 first test. The missing unit-forcing
large-output component and the uniform extension are stated there; the
unchanged unequal-denominator quotient is not being reused as a proved input.
