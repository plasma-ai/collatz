---
name: theory/g0_cycles/L8697_unbounded_return_calibrations/_proof
desc: "Modular identity blocks and irrational rotation make the physical minimum unbounded."
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8697_unbounded_return_calibrations/_proof

For a block $W$, work in $Y=X+1$ and let

$$
M_W=\begin{pmatrix}
3^l/2^e &(C_W+2^e-3^l)/2^e\\0&1
\end{pmatrix}.
$$

All denominators are units modulo $43^2$. Exact computation from the
three fixed words verifies

$$
M_A^7=I\pmod{43},\quad M_B^6=I\pmod{43},\qquad
M_A^{301}=I\pmod{43^2},\quad M_B^{258}=I\pmod{43^2}.
$$

For $H$, both the slope defect $1-(M_H)_{11}$ and its offset
$(M_H)_{12}$ have valuation one at 43. Every product
$A^{301r}B^{258s}H$ therefore has $v_{43}(D)=v_{43}(C+D)=1$.
L8695 gives $v_{43}(G)=0$. The return count
$18\cdot301r+19\cdot258s+61$ is odd.

Put

$$
\alpha=195\log2-123\log3>0,\quad
\beta=130\log3-206\log2>0,\quad
\gamma=661\log2-417\log3.
$$

The ratio $\theta=258\beta/(301\alpha)$ is irrational. Otherwise the
nonzero determinant $123\cdot206-130\cdot195=-12$ would force
$\log3/\log2$ rational, contrary to unique factorization.

The elementary density theorem for irrational rotations implies that
the fractional parts of $s\theta-\gamma/(301\alpha)$ approach one
along an unbounded sequence of positive $s$. Taking $r$ to be the
ceiling gives $r\to\infty$ and

$$
\Lambda=301r\alpha-258s\beta+\gamma\longrightarrow0^+.
$$

For completeness, the density fact follows by pigeonholing fractional
parts of multiples of an irrational number to obtain nonzero rotation
steps of arbitrarily small size; their successive multiples meet every
open interval. Applying this also to each tail gives infinitely many
hits. The complete affine slope is $\exp(-\Lambda)<1$, so the constant
positive forcing gives a positive closed rational source.

Use $U,V,n,d$ from L8696, and let $y$ be the actual canonical anchor
after $A^p$, where $p=301r,j=258s$. Its cancellation identity gives

$$
dy-n=\frac{U+V(2^{206}/3^{130})^j}
 {3^{417}(\exp\Lambda-1)}.
$$

The numerator is bounded below by $U+V>0$, so $y\to\infty$.
The $A$ map contracts towards $n/d$, and $y>n/d$; thus all preceding
$A$ boundary values are at least $y$. The $B$ map expands every positive
value, so all $B$ boundaries and the entry to $H$ are at least $y$.

Each internal physical value in a fixed block $A,B,H$, on either
sheet, is an affine function of its canonical block entry with
nonnegative constant and positive slope. The exact replay checks that
every such slope is greater than $1/4$; the initial phase with constant
zero causes no difficulty. All physical values consequently exceed
$y/4$. Their minimum tends to infinity.

L8695 supplies physical closure of these odd-return sources, and L8696
excludes their positive anchors from the ordinary integers. Distinctness
or a least-period formula is not used in this scope statement.
