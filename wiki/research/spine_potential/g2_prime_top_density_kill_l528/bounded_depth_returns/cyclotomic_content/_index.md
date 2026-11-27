---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content
desc: Conditional symbolic content certificates, exact limits of a cyclotomic classification, and the unresolved fixed-integer supplier.
tags: []
sources: []
created: 2026-10-25T02:44:37Z
updated: 2026-10-25T02:43:34Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/_index|evidence/]]: Exact finite composition census, symbolic Phi4 checks, complementary calibration, and arithmetic counterexamples.

***

The target is L528: exclusion of a divergent positive integer orbit with
cofinally many present-dominated checkpoints of depth at most one fixed bound.
This note studies a restricted certificate construction on depth-2/3 blocks
with one following even step, called P5. Intermediate depths and gaps in L528
are unrestricted. A P5 construction alone does not supply that coverage.
All deductions here are author-recorded; there is no independent review or
change of standing. The conditional polynomial argument is complete, while
the actual-orbit supplier remains open.

## Exact return and integer consumer

Write the shifted block map as

$$
f_d(z)=\frac{3^d z+2^d}{2^{d+1}},\qquad d\in\{2,3\}.
$$

The actual P5 domain is $D=\{z\in\mathbb Z:z\ge4,\ v_2(z)\in\{2,3\}\}$,
with $d=v_2(z)$. The future time $\operatorname{fut}(z)$ counts complete
blocks ending in $D$, excluding the exit block.

For a nonempty word $w$, let $O,L,E$ be its total odd count, total time and
deposit, so $2^L z'=3^O z+E$. For concatenation,
$E_{vw}=3^{O_w}E_v+2^{L_v}E_w$. Set $A_w=3^{O_w}-2^{L_w}$ and
$C_w=(A_w,E_w)$; then

$$
C_{vw}=3^{O_w}C_v+2^{L_v}C_w.
$$

Every P5 block strictly increases a positive $z$, so its actual return defect
$A_wz+E_w=2^{L_w}(z'-z)$ is nonzero. For general returns, divergence excludes
equal endpoints. Let $g=\gcd(|A_{\rm raw}|,|B_{\rm raw}|)$ be odd and set
$A=A_{\rm raw}/g$, $B=B_{\rm raw}/g$. If $Az_0+B$ is a nonzero integer
divisible by $2^M$, then

$$
2^M\le |Az_0+B|\le z_0(|A|+|B|).
$$

The height on the right is already reduced; it is not divided by $g$ again.
For a local pair at actual prefix $(t,o,E_t)$, pull it back to
$(A3^o,AE_t+2^tB)$ with precision $t+L$, then remove the full odd gcd of
that pair. This retains the cost of the same original integer. The
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|complementary certificate bound]]
pays this cost for its specified words; it does not force their occurrence.

## Numerical content is not full-factor divisibility

Write $O=No_0,L=Nl_0$ exactly, and $P=3^{o_0},Q=2^{l_0}$. Every divisor
of $A=P^N-Q^N$ has prime factors in the product of homogeneous cyclotomic
values $\prod_{j\mid N}\Phi_j(P,Q)$. This observation gives no full-factor
divisibility of $E$ and no rule selecting words on an actual orbit.

The finite domain consists of ordered pairs of pieces $a^mb^na^p$, with
$(a,b)=(2,3)$ or $(3,2)$ and $m,n,p\in\{1,2,3,4\}$, excluding concatenations
that are proper powers. It has 16000 rows and 11616 distinct words. Exactly
48 distinct words satisfy the positive primitive-surplus inequality
$|A|+|E|<2^L\gcd(A,E)$. Only six of those words have the full $\Phi_4(P,Q)$
divisor for the primitive total vector, and those same six have the symbolic
divisibility below. Thus a classification of the positive-surplus words by
this $\Phi_4$ predicate is false. Exact counterexamples are:

| word | $O$ | $L$ | $N=\gcd(O,L)$ | $\gcd(A,E)$ |
| --- | --- | --- | --- | --- |
| 2323332223 | 25 | 35 | 5 | 115 |
| 23223233 | 20 | 28 | 4 | 371 |
| 32332222322 | 26 | 37 | 1 | 3017 |

All three satisfy the strict surplus inequality and lack the proposed full
$\Phi_4$ divisor. The last has no nontrivial integral total-vector multiple.
Its gcd is a proper divisor of $\Phi_1(3^{26},2^{37})$, illustrating the
difference between a partial numerical factor and an entire cyclotomic value.

The words 3333223322223322, 3322333322332222 and 3322223322333322 do have
$O=40,L=56$, $P=243,Q=128$, and

$$
\Phi_4(P,Q)=75433,\qquad \gcd(A,E)=377165=5\cdot75433.
$$

Their carry polynomials are divisible by $S^{10}+T^{14}$ before evaluation.
The evidence checks the whole declared domain, not just these examples.

Two additional algebraic pitfalls matter. A prime dividing a cyclotomic value
need not give the stated character order when it divides the index. For
$P=243,Q=128$, one has $7\mid\Phi_{14}(P,Q)$, but $Q/P=6$ modulo 7 has
order 2. Separate numerical divisibilities also give an lcm, not generally a
product: with $P=3,Q=2,N=10$, $A=58025,E=55$, both
$\Phi_2(P,Q)=5$ and $\Phi_{10}(P,Q)=55$ divide $A,E$, but their product 275
does not divide $E$. This example refutes that numerical inference, without
claiming that $E=55$ is a P5 deposit. The exact rule for actual words is

$$
v_p(\gcd(A,E))=\min\left(v_p(E),\sum_{j\mid N}v_p(\Phi_j(P,Q))\right).
$$

Nor does complementary cancellation always give the full gcd. In P5 macros
$23,32$, let $R_k=(243^k-128^k)/115$. For the half-word $u=010$, the full
macro word $u\bar u=010101$ satisfies
$\gcd(A,E)/R_3=44329=243^2-243\cdot128+128^2$. It is periodic.
L1020 guarantees $R_k$ divides the content, not equality. The evidence exhausts
all half-words of lengths 2 through 6 and checks that divisor, retaining extra
factors.

## A precise conditional symbolic construction

For $w=d_0\cdots d_{r-1}$, let $o_i,l_i$ be cumulative counts before block
$i$. Define the integer polynomial

$$
\mathcal E_w(S,T)=\sum_i S^{O-o_i-d_i}T^{l_i+d_i}.
$$

It evaluates to the complete deposit at $(S,T)=(3,2)$. Suppose
$O=No_0,L=Nl_0$ for positive integers, and $J$ is a set of divisors of $N$.
Put $F_j(S,T)=\Phi_j(S^{o_0},T^{l_0})$. If every $F_j$ divides
$\mathcal E_w$ in $\mathbb Z[S,T]$, then

$$
\prod_{j\in J}\Phi_j(3^{o_0},2^{l_0})\mid\gcd(A_w,E_w).
$$

Indeed, the distinct $F_j$ are pairwise coprime in $\mathbb Q[S,T]$.
Substitute $S^{o_0}/T^{l_0}$ into a Bezout identity for distinct univariate
cyclotomic polynomials and clear powers of $T$. Any common factor must then
divide a power of $T$, but none of the $F_j$ has $T$ as a factor. Their
product therefore divides $\mathcal E_w$ over $\mathbb Q[S,T]$. Since every
$F_j$ is monic in $S$, polynomial division over $\mathbb Z[T][S]$ gives
integral coefficients and the same zero remainder. Evaluation proves the
claim, and the product also divides $3^O-2^L$ by the cyclotomic factorization.

For $j=4$, reduce each monomial by $S^{2o_0}=-T^{2l_0}$ and collect signed
coefficients at the remaining exponent pairs. Vanishing of every coefficient
is the exact symbolic test. This stronger hypothesis avoids the prime-order
and multiplicity problems; it need not detect every large numerical gcd.

The inverse affine identity gives $E/3^O\le4$, hence
$|A|+|E|<5\cdot3^O$ in P5. A certified divisor $D$ therefore gives local
surplus at least

$$
L-O\log_2 3+\log_2 D-\log_2 5.
$$

The full prefix cost and actual occurrence must still be proved. Approximating
the ratio $O/L$ cannot produce this factorization: when $\gcd(O,L)=1$, an
integral representation $O=No_0,L=Nl_0$ has $N=1$. A nearby large base vector
does not create an exact cyclotomic divisor.

## The nonzero real endpoint term

The proposed alternative to large content would identify two completions of
the same inverse series. On a hypothetical positive P5 orbit, put
$\mu_i=2^{d_i+1}/3^{d_i}$ and
$S_m=\sum_{j=1}^m\prod_{i<j}\mu_i$. The exact identity is

$$
z_0=\left(\prod_{i<m}\mu_i\right)z_m-\tfrac12 S_m.
$$

The series converges really to $S_{\mathbb R}\in[16/11,8]$ and two-adically
to $-2z_0$. The terminal term tends to zero two-adically. Really it tends to
$z_0+S_{\mathbb R}/2>0$. Divisibility of large primitive forms supplies no
reason for this real term to vanish. Absence of the chosen symbolic factors
does not even establish a general small-gcd estimate.

As a logical counterexample to identifying limits across completions,
$(2^m-1)/(2^m+1)$ tends to 1 really and to -1 two-adically. This is not a
positive P5 realizer. Equality $S_{\mathbb R}=-2z_0$, if established for the
actual orbit, would contradict positivity directly; aperiodicity supplies no
such equality theorem here. The rigidity input is open, not refuted by the
rational-sequence example.

For the shortcut $5x+1$ map, the shift $y=x+1/3$ makes the odd step
$y\mapsto5y/2$ and the even step $y\mapsto y/2+1/6$. Runs of two or three
odd steps followed by one even step thus have inverse multipliers $8/25$ and
$16/125$. The corresponding sum of products converges in both completions,
with real sum in $[16/109,8/17]$. Real convergence is therefore not a
distinction from $3x+1$; the shifted lattice and affine constants differ.
For $3x-1$, the shift $z=x-1$ gives the depth-two cycle anchor $z=4$ and
vanishing form $11(z-4)$. This defeats unconditional nonvanishing, while
remaining consistent with a divergence-only consumer. The polynomial
construction by itself supplies no map-specific integer exclusion.

## Exact remaining obligations

The fixed-integer supplier must produce cofinally many nonzero original-seed
forms with unbounded precision minus primitive logarithmic height. This is
sufficient for L528; equivalence and strict weakening have not been proved
for the selected forms. A polynomial identity on chosen words is not that
supplier. A P5 supplier would additionally need coverage of all P5 boundary
histories and a separate argument for general H2 returns with deep excursions.

The [[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|runwise boundary-family bound]]
retains its restricted scope. The arbitrary-switch inequality
$\operatorname{fut}(Z_a)<\lfloor\log_2 Z_a\rfloor+1$ remains open for
$Z_a=7(3^{3a+2}-1)/22$, $a\ge6$, $a\equiv1\pmod5$, with $Z_a$ in the
P5 domain. Finite cylinders realized by different parameters do not supply
one fixed infinite positive realizer.

Three concrete next tests remain: classify partial numerical content beyond
the six symbolic examples; pull promising forms through the complete original
prefix at actual members of the $Z_a$ family; and formulate a quantitative
fixed-parameter estimate that controls the nonzero real terminal term without
assuming away the orbit. None follows from the finite screen. The evidence
below checks only the declared finite arithmetic, not these obligations or
the whole target.
