---
name: theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor/_proof
desc: "The reverse contact cofactors have an all-order collision divisor with multiplicity; numerical height remains separate. Proof and scope."
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T04:05:30Z
---

# theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor/_proof

***

All statements have author standing, tier 0. The target remains the one tape
$d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$. All other words and the full
L527 obligation remain open.

Use [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]] and its notation (P1)–(P9), with p>=q>=1 and
m>=p+q+2. In particular all beta entries below are nonzero. The result is
a divisor theorem for the actual two coupled reverse sources. It does not
identify specialization gcds with rational-polynomial gcds.

## Symbolic cofactor divisor with full multiplicity

Treat the multiplier as an indeterminate x and T=8^n as the prescribed
rational constant. Write Phi_k=eta*x^E_s(k)*beta_k with beta_k dyadic and
independent of x. Removing row and column powers of x from the contact
matrix leaves the polynomial matrix

    N_ij(x)=beta_(p+i+1-j)*x^(ij),  0<=i<q, 0<=j<=q.            (P10)

The removed column factor is
x^(j(p+1)-j(j+21+2s)/2); the removed row factor is x^E_s(p+i+1).
Their complete size still matters in an ordinary-height calculation.
This normalization is only for the symbolic common-factor analysis.

Suppose x_0!=0 and R_0=2^13/x_0^10 has exact order L. Iterating the
first-source recurrence gives c_(k+10L)=C_s^L c_k. For its second companion
the multiplier is C_s^L*8^-L. Therefore their difference satisfies a
constant-coefficient recurrence of order at most 20L on k>=1. After reversing columns the contact matrix is Hankel, of rank at most
20L. Row/column multiplication by nonzero scalars then gives
rank N(x_0)<=20L.

This rank drop supplies its full multiplicity, as follows. Locally put
x=x_0 exp(u) in characteristic zero. Then

    N(x)=sum_(ell>=0) u^ell/ell!
                   diag(i^ell) N(x_0) diag(j^ell).

Factor N(x_0) into rank r<=20L. The displayed sum writes N as an infinite
product whose columns are indexed by (ell,v), 1<=v<=r, with column order
ell. Cauchy--Binet for any q-minor requires q distinct such indices. Its
order is at least sum_(i=0)^(q-1) floor(i/(20L)). The local variable change
has nonzero linear term, so the same multiplicity holds at x=x_0.

Collect the simple characteristic-zero roots of all the cyclotomic factors.
Every q-minor of (P10) is divisible in Q[x] by

    D_q(x)=product_(j=1)^floor((q-1)/20)
                         (x^(10j)-2^(13j))^(q-20j).             (P11)

At a root with R_0 of order L its multiplicity in this product is
sum_(r>=1)(q-20rL)_+, exactly the sum of floors above. This is an all-order
divisor, not a conjectured absence of other factors.

When the beta entries are nonzero, the unique extremal monomials in the
determinants also give common x-order binom(q,3), and largest cofactor degree
q(q^2-1)/3. Explicitly, the smallest exponent among all minors is
sum_(i=0..q-1) i(q-1-i)=binom(q,3), using columns 0,...,q-1 in reverse
order. The largest is sum_(i=0..q-1) i(i+1)=q(q^2-1)/3, using columns
1,...,q in increasing order. Strict rearrangement makes each extremal
determinant term unique, with nonzero beta product. After division by
that monomial and (P11), the largest remaining
formal degree is

    q(q-1)(q+4)/6 - 10 sum_(j<=floor((q-1)/20)) j(q-20j)
       = (13/80)q^3+O(q^2).                                    (P12)

Here the first term is exact; the second is the degree of (P11).
Extra common factors, if any, have not yet been divided in (P12).

For the actual family m=5q,p=q, the exact modular-polynomial test at the
prime 1000000007 finds no additional common factor at the following orders.

| q | common nonzero-root degree | residual primitive polynomial degree |
|---:|---:|---:|
| 4 | 0 | 16 |
| 8 | 0 | 112 |
| 12 | 0 | 352 |
| 16 | 0 | 800 |
| 20 | 0 | 1520 |
| 24 | 40 | 2536 |
| 32 | 120 | 5832 |
| 40 | 200 | 11240 |
| 48 | 440 | 19112 |
| 60 | 800 | 36960 |

All beta entries are nonzero at the reduction prime. The unique leading
determinant coefficients therefore remain nonzero there. A characteristic-zero
common factor cannot lose leading degree on reduction: its leading coefficient
divides these unit leading coefficients after dyadic clearing. The modular
gcd upper degree equals the already-proved divisor degree. These are consequently
certificates of the COMPLETE nonmonomial rational-polynomial gcd for those
finite orders, not just a search for selected factors. The script uses exact
fraction-free elimination, replays the full cofactor kernel, and takes the
polynomial gcd of every maximal cofactor.

Crucial limitation: formal degree is not an ordinary numerical-height lower
bound at x=3. Specialization can create extra common integer content, or an
evaluated pair can cancel further. Neither (P12) nor these finite gcds prove
a negative cofinal margin. The automatic symbolic-factor repair leaves a
cubic residual degree; it has not supplied the required quadratic norm bound.

## Specialized arithmetic content and final outputs

`reverse_integer_content.py` reconstructs the rational contact matrix directly
from (P1), clears and primitively reduces each row, computes the entire signed
cofactor vector, verifies the kernel, and divides the COMPLETE integer gcd.
It then compares the part of that gcd outside 2a with |D_q(a)|. At all the
following orders there is no row content outside 2a. Row normalization may
remove powers of a, but D_q(a) is coprime to 2a for a=3,5. Therefore the
specialization divisor survives without an unpaid row-normalization correction.

| q | bits of D_q(3) | bits of EXTRA common content outside 2a | largest fully primitive cofactor bits |
|---:|---:|---:|---:|
| 8 | 1 | 1 | 259 |
| 16 | 1 | 1 | 1594 |
| 24 | 63 | 4 | 4894 |
| 32 | 188 | 14 | 10876 |
| 40 | 313 | 70 | 20432 |
| 48 | 692 | 152 | 34101 |
| 60 | 1259 | 286 | 64706 |

The bit length of 1 is 1 in this table. The extra contents at q=24 and 32
are exactly 11 and 12005; the full larger integers are in the exact reconstruction returned by `reverse_integer_content.py`.
All two- and a-parts were also removed, not omitted. At a=5 the q=8,24
fully primitive cofactor sizes are 348 and 6800 bits, and q=24 has 48 bits
of extra content outside 2a. Eta only changes a common sign.

These measurements do not establish an asymptotic content bound, and these
are contact-coefficient heights, not yet the final output heights. They show
that the newly identified symbolic divisor and actual full integer content
do not produce a small cofactor in these finite tests. An arithmetic gain
outside that divisor remains a logically open cofinal possibility.

To test whether evaluation and the FINAL coefficient gcd supply the gain
missing at cofactor level, `reverse_large_outputs.py` applies the full
original L3687 output construction at q=32,40, with m=5q,p=q. It clears every
rational denominator and divides the full two-coefficient gcd, then evaluates
the original bank independently. The resulting (V,H,V-H) are
(18215,25459,-7244) and (27736,42464,-14728). Their V values also equal (P7).
Thus this additional reduction does not rescue those two selected outputs.
No shortest-output claim or cofinal failure follows. The checker reconstructs the exact primitive output coefficients, rather than
using stored success or approximate heights.
