---
name: theory/g0_cycles/L13057_paired_subcritical_height/_proof
title: Multiplicative rotation and a subcritical height bound
desc: "An exact rotation-gap cover pays the affine forcing, bounds subcritical cycle height, and reduces the stated band to an integer minimum check."
tags: []
sources: []
created: 2026-10-30T06:06:07Z
updated: 2026-10-30T06:06:07Z
---

# Multiplicative rotation and a subcritical height bound

This is the author-recorded proof of
[L13057](_index.md). Let $m>1$ and $M$ be the least and greatest odd
states of a positive cycle with cyclic word in $(22|122|1122)^*$.
Repeated periods are allowed throughout.

## Block coordinates and the actual minimum

Set $u=(x+1)/2$. A row of exponent one sends $u$ to $3u/2$;
a row of exponent two sends it to $(3u+1)/4$. Consequently a block
$1^i22$, $i\in\{0,1,2\}$, sends

$$u\longmapsto a r^i u+c,
\qquad a=9/16,\quad r=3/2,\quad c=7/16.\tag{1}$$

Every exponent-one row strictly increases $x>1$ and every exponent-two
row strictly decreases it. A least state is therefore a block boundary.
Root the cycle there and put $u_0=(m+1)/2=\mu$.

The peak immediately before the two final exponent-two rows is an
actual cycle state. If $M\le Rm$, every block boundary satisfies

$$\mu\le u_j\le B:=\frac{9Rm+23}{32}.\tag{2}$$

Indeed, in the $u$ coordinate that peak is at most $(Rm+1)/2$,
and two exponent-two rows send it to $(9u+7)/16$.
All prefixes of the repeated cycle obey (1) and (2), regardless of its
period.

## A finite rotation cover

For $0\le j\le N$, let $t_j$ be the unique number in $[1,r)$ of
the form $a^j r^{\ell_j}$ with $\ell_j\in\mathbb Z$. These numbers
are distinct: an equality would imply a nontrivial equality between
powers of 2 and 3. Sort them as $s_0<\cdots<s_N$ and define

$$G_N=\max\{s_{j+1}/s_j:0\le j<N\}
       \mathbin{\vee} r s_0/s_N.\tag{3}$$

For any choices of integers $k_j$, the numbers $a^j r^{k_j}$ have
maximum/minimum ratio at least $r/G_N$. To see this, take logarithms
modulo $\log r$. If their real representatives fit in an interval
shorter than $\log r$, its complementary circular interval contains
none of the points. That complement is at most the largest circular
gap $\log G_N$. Thus their span is at least $\log(r/G_N)$.
A span of at least $\log r$ already satisfies the conclusion.

Moreover $G_N\to1$. The rotation angle $\log a/\log r$ is
irrational: $a^q=r^p$ would give both $2q=p$ and $4q=p$, hence
$q=0$. The elementary density argument for an irrational rotation
applies. In detail, pigeonholing arbitrarily many fractional multiples
produces a nonzero multiple with circular distance to zero below any
given $\varepsilon$. Consecutive multiples of that small positive or
negative rotation form an $\varepsilon$-dense finite set, all still
integer multiples of the original angle. A sufficiently long initial
orbit contains this finite set. Its largest gap tends to zero.

For rational $R<8/3$, exact rational comparisons in (3) therefore find
an $N\ge2$ with $9RG_N<24$ after finitely many trials. For an
arbitrary real $R<8/3$, the same conclusion follows with any rational
upper bound for $R$ below $8/3$. This is the stated computability of
a height bound from a specified subcritical band.

## Paying the affine forcing

Let $I_j$ be the sum of the first $j$ block labels and put
$P_j=a^j r^{I_j}$. Rearranging (1) and multiplying yields the exact
identity

$$P_j=\frac{u_j}{u_0}
      \prod_{h=1}^j\left(1-\frac{c}{u_h}\right).\tag{4}$$

Every factor is positive, and $u_h\ge\mu$. If
$L:=1-Nc/\mu>0$, the elementary product bound
$\prod_h(1-v_h)\ge1-\sum_h v_h$ for $0\le v_h\le1$ gives

$$L\le P_j\le B/\mu\quad(0\le j\le N).
\tag{5}$$

Combining the rotation cover with (5), and replacing $G_N$ by any
upper bound $\Gamma\ge G_N$, gives the necessary condition

$$\frac{B/\mu}{1-Nc/\mu}\ge\frac{r}{\Gamma}.
\tag{6}$$

Substituting (2) and $c=7/16$ into (6) simplifies to

$$\Gamma(9Rm+23)\ge24(m+1)-21N.\tag{7}$$

Therefore, whenever $9R\Gamma<24$,

$$m\le H(R,N,\Gamma):=
\frac{21N+23\Gamma-24}{24-9R\Gamma}.\tag{8}$$

The omitted case $L\le0$ gives $m\le7N/8-1$. For $N\ge2$,
$R\ge1$, and $\Gamma\ge1$, the right side of (8) is larger:
after multiplying by its positive denominator, the difference is
$\Gamma[(63N/8-9)R+23]>0$. Thus (8) covers that case too.
This proves the general height assertion, including the forcing term.

## Exact certificate for the stated band

Take

$$R=\frac{5333}{2000},\qquad N=18640,\qquad
\Gamma=\frac{40001309}{40000000}.$$

The following small integer certificate specifies the order of all
$N+1$ rotation points. Put $p=26452$, $q=18641$, and
$s=(-p)^{-1}\pmod q=14078$. For $0\le j<q$, let

$$n_j=sj\pmod q,\qquad
\ell_j=\left\lceil\frac{p n_j}{q}\right\rceil.
\tag{9}$$

The $n_j$ permute $0,\ldots,q-1$, with $n_0=\ell_0=0$.
Consecutive exponent differences $(\Delta n,\Delta\ell)$, including
the closing gap to $r$, are precisely

| Difference | Multiplicity |
| --- | ---: |
| $(14078,19977)$ | 4563 |
| $(-4563,-6475)$ | 14078 |

For both rows, exact integer arithmetic verifies

$$1<a^{\Delta n}r^{\Delta\ell}<\Gamma.\tag{10}$$

The product of all gaps is $r$, since their total exponent differences
are $(0,1)$. Starting at one, (10) therefore places (9) in strictly
increasing circular order in $[1,r)$. These are exactly the normalized
rotation points; no approximation to a logarithm enters the certificate.
It proves $G_N<\Gamma$. The
[evidence entry point](evidence/main.py) regenerates (9), the two
multiplicities, and every exact inequality.

Equation (8) with these rational constants gives

$$9R\Gamma<24,\qquad
H(R,N,\Gamma)=\frac{31315120060214000}{57171927}
<548000000.\tag{11}$$

## The ordinary integer step

At a block boundary the preceding two exponent-two rows give
$16x=9y+7$ with $y$ odd. Hence $x\equiv1\pmod9$, and oddness
strengthens this to $x=18z+1$ with $z\in\mathbb Z$.
For a nonbase positive cycle $z\ge1$. The block maps and their exact
integer domains are

| Label | Map on $z$ | Domain |
| --- | --- | --- |
| $0$ | $9z/16$ | $z\equiv0\pmod{16}$ |
| $1$ | $(27z+1)/32$ | $z\equiv13\pmod{32}$ |
| $2$ | $(81z+5)/64$ | $z\equiv11\pmod{64}$ |

The first two maps strictly decrease positive integer $z$. A cycle's
minimum must therefore start label 2, so

$$m\equiv199\pmod{1152}.\tag{12}$$

For all 475695 candidates $m=199+1152t\le548000000$, the evidence follows
the actual integer recurrence and the phase automaton for $1^i22$.
Every trajectory either leaves the grammar or drops below $m$.
A second implementation uses the exact block maps in the table and
independently rejects every same candidate. A return or an exhausted
iteration guard is a failure of the check, never an accepted exclusion.
Thus (11) and (12) leave no possible ordinary cycle in the stated band.

This is a finite minimum check after a uniform all-period reduction;
it does not extrapolate a tested period or input floor. The base state
one is excluded from the statement and survives its native control.

## Controls and limits

The evidence recomputes the native cycles of $3x-1$ through 5 and 17,
of $5x+1$ through 13 and 17, and the positive base and negative $3x+1$
cycles through $-1,-5,-17$. Their exponents are computed using their
own multiplier and forcing. Only the positive base has the cyclic
paired grammar. The height proof also specifically uses the constants
$a=9/16$, $r=3/2$, and positive forcing $7/16$ in (1); these are
not interchangeable with the controls' recurrences.

The distinction between rational and ordinary cycles is essential.
The block word $212121121211$ has a positive rational cycle with

$$m_{\mathbb Q}=\frac{321790111816279896203}{420491770248316829},
\qquad
\frac{M_{\mathbb Q}}{m_{\mathbb Q}}=
\frac{829458750925448011453}{321790111816279896203}
<\frac{5333}{2000}.$$

Here each block label means $1^i22$. Exact rational replay verifies
closure, the stated extrema, and the literal valuations with odd
denominator. The height bound permits this cycle; the integer minimum
check does not apply to it. Denominator clearing would lose the native
forcing and cannot replace that check.

For $R\ge8/3$, the denominator in (8) is nonpositive for every
$\Gamma\ge1$. The argument therefore supplies no height bound for
the wider paired branch. Nor does it supply a dwell bound for arbitrary
finite windows at ratio $8/3$. Those remain separate problems.
