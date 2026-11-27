---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/binary_price
desc: |
  Complementary boundaries, exact recurrence counterexamples and wider
  contact kernels isolate the remaining ordinary price estimate.
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/binary_price

Use the [full-prefix convention](_index.md). All finite results below
are reconstructed by [the exact evidence](evidence/_index.md).
No table is an induction on price.

## Real conditioning leaves denominator height open

L3324 bounds each matching Toeplitz matrix between
$(8/5265)I$ and $5I$. This controls its real inverse and endpoint
solutions. It does not bound cleared rational heights.
For the endpoint solution with $(a_0,a_h)=(1,0)$, the reduced
common denominator has 960, 8083 and 16175 bits at
$h=16,32,40$, while its real $\ell^1$ norm is approximately
$2.3460,2.3491,2.3491$. At $i=64$ the better of the two raw
primitive character prices has margins below $-863,-3739,-7569$
bits respectively. These are finite observations, not an
asymptotic denominator lower bound.

## Binary Schur closure fails in two specified forms

The exact exponents satisfy

$$
e_{2n}=2n^2,\qquad
e_{2n+1}=2n^2+2n+1-\tau(n).
$$

Consequently the even and odd diagonal blocks are Gaussian matrices
$q^{2(r-s)^2}$, while the cross block is
$q^{e_{|2(r-s)-1|}}$. Eliminating one parity means retaining its
full Schur complement, not replacing the cross block by a Gaussian.

A scalar Toeplitz closure, even after diagonal congruence, is false.
At $h=6$ the Schur complement has successive adjacent invariants
$S_{j,j+1}^2/(S_{jj}S_{j+1,j+1})$ equal to

$$
\frac{1753603396098304}{167055666600267949},
\qquad
\frac{44564898816}{2003609109121}.
$$

They differ. A scalar Toeplitz matrix has equal adjacent invariants,
and diagonal congruence preserves them. The same failure occurs at
the retained orders eight and sixteen.

Adding a fixed rank-two boundary correction in the inherited
coordinates also fails after two eliminations. Start with $h=32$.
For each reduced matrix form the displacement
$\Delta S_{jk}=S_{j+1,k+1}-S_{jk}$. Reduction modulo $1000003$,
where all rational denominators are units, gives ranks two and six
after the first and second eliminations. The second rank is an
exact rational rank lower bound. If $S=T+R$ with $T$ Toeplitz
and $\operatorname{rank}R\le2$, then
$\operatorname{rank}\Delta S\le4$, a contradiction.

This refutes the stated scalar and rank-two recurrences. It does
not refute a larger matrix state, growing boundary correction or
a recurrence in different coordinates. The missing input for these
repairs is a quantitative ordinary price bound.

## Complementary boundaries

For $i=m2^t$ with $m$ odd, $0\le k<2^t$, set
$D=i+7$, $f=1-\tau(m)$ and
$b=\tau(m-1)\mathbin{\mathrm{xor}}(t\bmod2)$. Binary complementing
the lower $t$ bits gives

$$
d_{i+k}=D+k-(\tau(k)\mathbin{\mathrm{xor}}f),\qquad
d_{i-1-k}=D-k-2+(\tau(k)\mathbin{\mathrm{xor}}b).
$$

The future and past moments are respectively $q^{e_k^f}/2$ and
$q^{e_k^b}/2$, where $e_k^0=e_k$ and $e_k^1=k^2-e_k$.
Reflection is internal to a contact space only when $f=b$;
otherwise it exchanges the $(f,b)$ and $(b,f)$ spaces.
At mixed states retain two endpoint solutions, rather than
asserting two internal characters.

For the complementary state, $e_1^1=0$, so the identity-modulo-two
pivot proof fails. There is an exact order-two example:

$$
F_+=(1+z)\bigl((1-z)Y+z/2\bigr),\qquad
F_-=(1-z)\bigl((1-z)Y+z/2\bigr).
$$

The two coefficient pairs are independent but their evaluated rows
are collinear. At order three the interior endpoint pivot is
$\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$ and is
singular. These examples refute an every-order extension of L3324
to this state. They do not preclude cofinal rank: the retained
complementary orders eight and thirty-two have two evaluated directions.

For $f=1$, the actual current depth is $D-1$. Evaluation uses
$z=3q^D$ but the pullback factor is $2^{T_i-d_i}$, not
$2^{T_i-D}$. Every finite price below includes that difference,
the entire original prefix, all evaluated content and the exact
odd Cramer lift.

| $i,h$ | Future/past | Primitive row orders | Determinant order | Final order / price bits | Saving greater than |
| --- | --- | --- | --- | --- | --- |
| $16,8$ | Thue/Thue | $417,417$ | $418$ | $418/213$ | $205$ bits |
| $32,16$ | Thue/complement | $1369,1314$ | $1314$ | $1314/658$ | $656$ bits |
| $64,32$ | Thue/Thue | $4761,4761$ | $4762$ | $4761/2381$ | $2380$ bits |
| $48,8$ | Complement/complement | $1921,1921$ | $1926$ | $1921/964$ | $957$ bits |
| $96,16$ | Complement/Thue | $6921,6803$ | $6803$ | $6803/3402$ | $3401$ bits |
| $192,32$ | Complement/complement | $26137,26137$ | $26142$ | $26138/13072$ | $13066$ bits |

Each saving is the strict integer inequality
$2^W>2^s(u+v)$ for the displayed integer $s$. The last Cramer
denominators have 30298 bits and are odd; no coefficient-height
bound is claimed. A positive ordinary bank would satisfy
$M>2^{13066}$ at that cut. A finite lower bound on an unknown
$M$ is not a contradiction.

## Free-coefficient repair

Let the degree be $N=h+r$ with $0\le r<h$, while keeping $h$
contacts at each end. Eliminating $B$ leaves the Toeplitz equations
on rows $r+1,\ldots,h-1$. Their central square block is positive
definite in the matching Thue state, so they have full row rank
and the contact space has dimension $2r+2$.

The finite test constructs exact integer equations, checks the
Hermite kernel transform, reduces the returned integral basis and
projects each returned row to both reflection characters. It then
pulls every candidate to the complete original bank, clears all
denominators, divides the complete evaluated gcd and measures the
actual residual. The table records the best positive **returned
row**, not a minimum over all rows or their combinations.

| $i,h,r$ | Dimension | Order / price bits | Approximate margin |
| --- | --- | --- | --- |
| $16,8,1$ | $4$ | $416/437$ | $-20.97$ |
| $16,8,2$ | $6$ | $395/427$ | $-31.72$ |
| $16,16,2$ | $6$ | $602/701$ | $-98.81$ |
| $16,16,4$ | $10$ | $603/701$ | $-97.19$ |
| $64,16,2$ | $6$ | $3625/4347$ | $-721.30$ |
| $64,16,4$ | $10$ | $3627/4505$ | $-877.10$ |
| $64,32,4$ | $10$ | $4764/5562$ | $-797.03$ |
| $64,32,8$ | $18$ | $4763/5623$ | $-859.44$ |
| $64,32,12$ | $26$ | $4479/5374$ | $-894.56$ |
| $64,48,6$ | $14$ | $5901/7511$ | $-1609.08$ |

At $h=32,r=4$ the returned coefficient height is 857 bits.
The smaller multiplier-only kernel, reconstructing rational $B$,
has a returned positive row of order 4763 and price 5558 bits,
margin approximately $-794.05$. Its numerator denominator has
a factor two; clearing it gives an actual integral pair and that
factor is included in the normalization.

Every returned primitive row in these finite tests remains unpaid.
This is no obstruction to the joint image: the paid odd combinations
in the previous table already demonstrate the difference.
No mathematical conclusion is drawn for uncompleted larger kernels.

## Remaining input and first tests

The scalar recurrence and fixed rank-two correction are false at
the exact instances above. Both binary chains and both characters
have completed finite price tests. Free width improves finite
coefficient height but has not supplied a cofinal estimate.

A viable continuation retains all four boundary states, the full
Schur matrices and growing free boundary width. It must bound a
short boundary basis or a positive endpoint combination, including
actual odd dividends and the full original prefix. The first two
eliminations and the free-width tests establish the algebraic
interface for that attempt. A modular or fraction-free kernel
calculation is preferable to a larger unbounded Hermite expansion.
Another list of ranks or finite savings alone would leave the
hardest link unchanged.
