---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient
desc: The actual two-dimensional source image has a useful complete index upper bound; its ordinary escape estimate remains open.
tags: []
sources: []
created: 2026-10-27T19:00:00Z
updated: 2026-10-27T21:54:36Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient

***

## Target and construction

The target remains the single word $d_i=10+i$,
$g_i=\lceil3(11+i)/10\rceil$, not all $X_{1/10}$ or L527.
All deductions here have author standing. The target is open.

[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the same original bank at every prefix]]
in the chart $y=(a-2)x+\eta=2^d m$, $y_0=1024M$, with reset

$$2^{g_i+d_{i+1}}m_{i+1}=a^{d_i}m_i+\eta(2^{g_i}-1).$$

Use $F=\mathbb Q(t)$, $t^{20}=2$, $r=t^{26}/a$,
$z_0=t^{295}/a^{11}$, $z_1=(a/2)z_0$, $b=(a/2)^{10}$,
and $\Theta(z)=\sum_{k\ge0}r^{k(k-1)/2}z^k$.
The dyadic field source is
$X=\eta a^{-10}(\Theta(z_0)-b\Theta(z_1)+b)$ and $\rho=\pi(X)$.
Projection has weights $1,1,2,2,2,2$ on
$E=\{0,3,8,11,15,16\}$. It is not generally multiplicative.

For $h\ge1$, $m=4h+4$, take

$$H(v)=\prod_{s=0}^1\prod_{k=m+1}^{m+h}(v-r^{-k}/z_s),\quad
U=u_0+u_1v+u_2v^2\in\mathbb Z[t][v].$$

Writing $HU=\sum f_iv^i$, put
$A_U(z)=\sum f_ir^{-i(i+1)/2}z^i$ and
$B_{s,U}=[A_U(z)\Theta(z_sz)]_{\le m}$.
Let $A=A_U(1)$ and
$C=\eta a^{-10}(B_{0,U}(1)-bB_{1,U}(1)+bA)$.
The five equations $\pi(At^e)=\pi(A)\pi(t^e)$,
$e\in E\setminus\{0\}$, define the saturated rank-55 source
lattice $S_h$. They suffice for projection of the actual source.

[[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 supplies the canonical integral output and its uniform value]]:

$$D=2^d a^{28h+60},\quad
d=\left\lceil\frac{234h^2+804h+78}{20}\right\rceil,\quad
Q_U(x)=D(\pi(A)x-\pi(C)),\quad
K_h=d+\left\lceil\frac{65h^2+890h+622}{20}\right\rceil.$$

Every output has dyadic value at least $K_h$, allowing zero.
Define the **actual source image** $I_h=\{(c_1,-c_0):U\in S_h\}$,
using the actual coefficient pair of $Q_U(x)=c_1x-c_0$.
Its rank is two. No bound on an input representation is needed when
the output coefficients themselves can be bounded.

## End-to-end sketch and the ordinary gap

1. **Proved:** the original bank of a realizing positive integer is
   $M=\rho$, and every actual image vector has the stated lower value.
2. **Proved:** with $e_h=2h^2+29h+60$, the lattice
   $B_h=\{Q\in I_h:3^{e_h}\mid c_0\}$ has index $3^{e_h}$.
   Every leading coefficient is divisible by $3^{e_h}$, so every
   vector outside $B_h$ has no integer root. This is
   [[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|L3668's residue argument passed to the output quotient]].
3. **Proved, author standing:** for $J_h=\det I_h$ and
   $\alpha=\log_2 3$, the complete index satisfies
   $\log_2J_h\le(299/20+13\alpha/2)h^2+o(h^2)$.
   [[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|L3680 supplies INDEX* from a subquadratic source-ideal bound]],
   including every prime and the bounded excess dyadic order.
4. **[Q-SHAPE] Open:** along that same sequence, if $\lambda_h$ is
   the shortest Euclidean length in $B_h$, prove
   $\delta_h^{\rm im}=\tfrac12\log_2\det B_h-\log_2\lambda_h
   \le(\alpha/2)h^2+o(h^2)$.
5. **Proved conditional implication:** Minkowski supplies a nonzero
   vector of $I_h$ of length at most $\sqrt{2J_h}$. Q-SHAPE puts
   every nonzero bad vector above that radius. Q-INDEX then gives
   full primitive value-height margin at least
   $(299/40-13\alpha/4)h^2+o(h^2)$.
   [[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_index|The complete-index analysis gives this implication]], using
   [[theory/g1_tower/L3675_proportional_gap_image_escape/_index|L3675's escape argument and fixed-integer contradiction]].

The positive coefficient in step 5 is approximately $2.32387$.
Q-SHAPE remains open, and its strict weakness relative to the tape
exclusion is unknown. The sharper proposed Q-INDEX bound
$\log_2J_h\le K_h+(41\alpha/20)h^2+o(h^2)$ also remains open;
L3675 proves its stronger conditional margin. INDEX* suffices for
the displayed positive budget without proving that sharper assertion.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image|odd-saturated pair construction]]
removes odd-index costs by exact integral lifts and full content
cancellation. It replaces the ternary guard by an independent pair.
Its cofinal second-minimum condition is equivalent to irrationality
of the compatible bank and is also open.

## Exact arithmetic available for the index problem

Let $G_5$ be the $60$-by-$5$ primitive integer constraint matrix and
append the leading and constant columns to obtain $G_6,G_7$.
If $i_j=[\mathbb Z^j:\operatorname{row}_{\mathbb Z}G_j]$, then

$$J_h=i_7/i_5,\qquad l_h=\gcd_{I_h}c_1=i_6/i_5.$$

[[theory/g1_tower/L3674_proportional_gap_image_determinants/_index|L3674 proves these identities and exact kernel and weighted-volume formulas]].
They use matrices with at most seven columns. Thus a proposed
cofinal identity can be tested directly without reducing a full
rank-55 input lattice or consulting any bank digits.

[[theory/g1_tower/L3672_proportional_gap_leading_two_content/_index|L3672 proves that the canonical leading coefficient has minimum two-adic order one at every h]].
[[theory/g1_tower/L3673_proportional_gap_odd_place_factorial/_index|L3673 adds regularized odd-place congruences with factorial orders]]:
for $N=10\ell$, $Q=(2^{13}/a^{10})^\ell$, $e_p=v_p(Q-1)>0$,
and its stated nonresonance hypotheses,

$$v_p(c_0+\rho_pc_1)\ge n e_p+v_p(n!),\qquad n=\lfloor h/N\rfloor.$$

These are simultaneous affine congruences and index **lower**
divisibilities. They do not establish Q-INDEX. The regularized
$\rho_p$ need not equal the dyadic $\rho$ or an integer $M$.
At $p=50857$ the actual index first acquires this factor at $h=10$;
the first three compatible roots are $15790$, $1980997654$ and
$105272449506403$ modulo $p,p^2,p^3$.

The corresponding supplier
$D_h^{\rm cyc}=\prod_{j\le\lfloor h/10\rfloor}(a^{10j}-2^{13j})$
has logarithm $(\log_2a)h^2/20+O(h)$. Its good-prime part is
not a common divisor of both coefficients: with the exact projected
denominator at $h=10$, that common content is $2$, while
$D_h^{\rm cyc}=50857$ and the leading coordinate has a $50857$-unit
value. Even optimistically granting the whole supplier as coefficient
content, the unweighted sufficient count has coefficient

$$\frac{299}{20}-\frac{2109}{220}\log_2 3
< -\frac{201}{880}<0,$$

using $\log_2 3>19/12$. This rules out that supplier as a repair
of that particular estimate. It is not an upper bound on actual
primitive margins or a refutation of the quotient construction.

## Finite ordinary escape certificates

The evidence rebuilds $I_h$ from the source matrix. It also rebuilds
$B_h$ and the larger-index filter
$B_h^{\max}=\{Q\in I_h:l_h\mid c_0\}$.
L3674 gives $[I_h:B_h^{\max}]=l_h/c_h$, where $c_h$ is the common
content of the whole image. Outside this filter integer nonvanishing
survives full primitive division. This maximality concerns only the
universal leading-divisor test.

For either bad lattice, exact Lagrange--Gauss reduction checks
preservation of determinant, $\|b_1\|\le\|b_2\|$ and
$2|\langle b_1,b_2\rangle|\le\|b_1\|^2$.
These imply that $b_1$ is a shortest nonzero vector: for coefficient
of $b_2$ of magnitude at least two use its perpendicular component,
and for magnitude one use the nearest reduced projection.
The exact inequality $\|b_1\|^2>2J_h$ certifies separation.
Both bad lattices pass at every listed order.

| $h$ | Primitive lower value and exact value | Coefficient norm bits | Conservative margin |
|---:|---:|---:|---:|
| 4 | 611 | 469 | 142 |
| 8 | 1670 | 1167 | 503 |
| 10 | 2375 | 1631 | 744 |
| 12 | 3205 | 2162 | 1043 |
| 20 | 7708 | 5016 | 2692 |
| 40 | 27341 | 17246 | 10095 |
| 64 | 66691 | 41518 | 25173 |

For these finite tests the smallest denominator of the actual projected
source columns is used; its dyadic factor and the lower value are
adjusted together. The canonical outputs are a common scalar multiple,
so the primitive witnesses and shortest-vector separation are unchanged.
The norm bits are bit lengths of the full coefficient one-norm, hence
conservative upper bounds on its logarithm. The selected primitive rows
have leading coefficient divisible by three and constant a three-unit.
An independently computed original-bank recurrence checks their exact
nonzero values only after selection. The bank is absent from reduction.

The conservative bad-image deficits at $h=20,64$ are approximately
$0.3460,0.1004$; the maximal-filter deficits are $1.1462,0.0191$.
These are distinct lattices. Finite success with one alone would not
justify the other's separation. Neither series proves a cofinal bound.
The full finite witnesses and checks are retained in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|the source-image evidence]].

## Exact obstructions and live continuation

[[theory/g1_tower/L3677_proportional_gap_local_shape_countermodel/_index|L3677 gives an integer-root countermodel with arbitrary finite actual odd jets]]:

$$I_{\rm mock}=\langle(3^e,-3^eR),(0,2^KD)\rangle,
\quad R\equiv M\pmod{2^K},\quad R\equiv R_{\rm odd}\pmod D.$$

It has the expected local determinant and bad index, but has the short
integer-root vector $(3^eD,-M3^eD)$. Thus the local information alone
does not force Q-SHAPE. The actual projected source matrix is the
additional structure the next argument must use.

[[theory/g1_tower/L3676_proportional_gap_scalar_stabilizer/_index|L3676 shows that rational scalars are the entire stabilizer of the descent space]].
Nonrational scalar field units cannot balance that entire space.
Coupled source-coordinate transformations remain outside this result.
The rank-53 null-kernel volume also gives no obstruction to the
weighted basis theorem: its necessary deficit lower bound is negative
in the tested range. The sign of that lower bound proves neither shape
estimate.

The weighted rank-55 route remains a valid sufficient alternative.
Its ability to exclude some rational banks is a consequence, not a
counterexample or a reason to discard it. Strict weakness was never
established. A useful reformulation may be stronger or equivalent to
the target without becoming invalid as a sufficient proof route.

The next mathematical task is an ordinary shape estimate for the
actual source image or a cofinal independent-pair estimate after odd
saturation. The complete upper certificate is supplied by
[[theory/g1_tower/L3678_proportional_gap_index_certificate/_index|L3678's source-ideal and pure-constant sublattice]],
with [[theory/g1_tower/L3679_mixed_grid_local_multiplicity/_index|L3679's full multiplicity bound]]
closing its source-ideal rate. Further local lower divisors alone
do not address the remaining ordinary gap.
The ordinary connection and its exact saturation from
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_connection|the source-connection analysis]]
remain available for this purpose. The centered and combined-source
height routes remain open alternatives.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_obstructions|The bounded repair account records the affine boundary exception and the tested sparse, cofactor and near-node constructions]].

## Controls and integrality

The source and odd-place statements retain $a$ and $\eta$.
At $h=4$, the $3x-1$ image has the same finite margin $142$ and
the $5x+1$ image has margin $66$. The actual cycles
$(d,g,M)=(2,1,1)$ for $3x-1$ and $(2,3,1)$ for $5x+1$ retain
bank root one. Their charts are $x-1$ and $3x+1$; the latter also
requires $2^dM\equiv\eta\pmod3$. These constant-depth cycles are
outside the unbounded-depth tape. No argument here excludes them.

The contradiction consumes one positive integer original bank. Other
depth increments, shallow or intermediate stretches, other $X_c$ words,
arbitrary H1 sources, selected-pd windows and the remaining obligations
of L527 are not supplied by this calibration.
