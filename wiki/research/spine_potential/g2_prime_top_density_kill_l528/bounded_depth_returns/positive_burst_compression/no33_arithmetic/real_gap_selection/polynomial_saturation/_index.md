---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation
title: "Joint integral polynomial selection and saturation at 8/9"
desc: "Surplus degree pays a full function-field span's product height; uniform degree and affordable specialization remain the two arithmetic gaps."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T17:29:40Z
---

# Joint integral polynomial selection and saturation at 8/9

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence/_index|evidence/]]: Reconstruction of retained integer polynomial rows, complete specialization images, exact minima, point defects and paid Gaussian corrections.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/ge_bin|ge_bin]]: The two bounded-run macro blocks are not covered by the increasing binary-ramp supplier; the full paid sourceful forms still need same-integer nonvanishing.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/limits|limits]]: A conditional modular lifting criterion, its failed automatic hypothesis, and the exact costs that polynomial corrections still need to control.

***

The target is original-source binary-ramp exclusion, a restricted
milestone toward L528. The proposed construction supplies a full paid
rational span of the integral coefficient kernel. The consumer needs no
basis of the entire integer lattice and no real-gap choice among its rows.
The polynomial branch retains two open inputs: a uniform bound on the
largest minimal polynomial degree, and full-rank evaluation of sufficiently
small integral rows at $8/9$. The direct integral branch instead targets
the last required direction in the original two-prime kernel; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/_index|the boundary-image and direct integral-selection sketch]]
retains its paid finite repair and exact open supplier. Arbitrary-no33
coverage and actual-H2 coverage are additional, separate gaps.

The bounded-run macro language $1101110,1110110$ is an explicit additional
test: [[theory/models_computation/burst_compression/L9949_binary_macro_integer_exclusion/_index|GE_bin remains open]].
The [original-source account](ge_bin.md) retains its exact linear price
and the missing same-integer nonvanishing supplier. It is not covered by
the increasing binary-ramp construction.

## Formal equations and the complete price

Fix one infinite binary word $\epsilon$, with
$C_j=\sum_{a<j}\epsilon_a$, and set

$$
q=8/9,\quad z=128/243,\quad
F(X)=\sum_{j\ge0}q^{j(j-1)/2+C_j}X^j,\quad M=8n.
$$

The normalized formal coefficient equations are

$$
T_w(Y)R(Y)=0,\qquad
(T_w)_{i,k}=Y^{\Phi(i-k)},\qquad
\Phi(m)=m(m-1)/2+C_{M+m}-C_M,
$$

where $1\le i\le n$, $0\le k\le2n$. They use exactly the bits at absolute
indices $6n+1,\ldots,9n-1$. Only the equations are local; the original
evaluations retain the entire prefix.

Write $K=\ker_{\mathbb Q[Y]}T_w$, $r=n+1$, and
$d_1\le\cdots\le d_r$ for its reduced minimal degrees. For degree cutoff
$D$, let $C_D$ be the integer coefficient matrix, $M_D=\ker_{\mathbb Z}C_D$,
and

$$S_D=\{9^D R(8/9):R\in M_D\}\subset\Lambda_n.$$

Here $\Lambda_n$ is the complete original integral kernel.
[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 gives the module structure and filtered dimension]]
$\dim K_D=\sum_i\max(0,D-d_i+1)$. It gives one cheap relation and a cubic
sum-of-degrees bound; neither is a bound for an entire paid evaluated span.
L4477 already refutes full span at degree $n^2$.

For $R\in M_D$ of coefficient height $H$, homogeneous evaluation gives
an integral vector with norm less than $H9^{D+1}$.
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the unreduced original evaluations and all prefix costs]],

$$
A=3^EP(z),\quad B=3^EQ(z),\quad
E=68n^2+46n,\quad V=120n^2+75n+7,
$$

$$
\max(|A|,|B|)\le5\|r\|_\infty3^E,\qquad v_2(BF_2(z)-A)\ge V.
$$

## End-to-end sketch and standings

1. **Open H.** Obtain a handled no33 source from an actual divergent H2
   orbit, preserving its ordinary integer. No such reduction is supplied.
2. **Open N.** Extend the arithmetic construction to arbitrary no33 words,
   or reduce them to the binary ramps without replacing the source.
3. **Held original identity and forms.** L4467 gives $F_2(z)=1+b_0$,
   or the reflected $1-b_0$, for a binary-ramp source. All chosen orders
   use this one integer and one infinite word. L4470 supplies the preceding
   exact prices.
4. **Held full-span consumer.**
   [[theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier/consumer|Rank-two evaluation sends a paid full integral span to two independent pairs]].
   A fixed rational value $u/v$ would force both $vA-uB$ to vanish by
   integer height and two-adic divisibility, a contradiction.
5. **Open DEG.** Prove $d_r\le\kappa n^2+O(n)$ uniformly, with enough
   slack below the paid cutoff. L4476's cubic bound on $\sum d_i$ does
   not discharge this.
6. **Held conditional product-height theorem.**
   [[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_index|L9944 constructs integral rows spanning over $\mathbb Q(Y)$ with small product height]].
   For $D\ge d_r$, $a=\operatorname{rank}C_D$, $k=(2n+1)(D+1)-a$ and
   $s=D-d_r+1$, it gives

   $$\prod_{i=1}^r H_i\le
   \left(k^{k/2}(2n+1)^{a/2}\right)^{1/s}.$$

   With quadratic surplus degree, its logarithm is $O(n\log n)$.
   The common multiplicity $h$ of $9Y-8$ in the maximal minors is also
   $O(n\log n)$.
7. **Open SAT.** Turn that family into an integral family independent at
   $8/9$ while keeping individual degrees and coefficient heights paid,
   or prove robust evaluation for the whole bounded coefficient body.
   A cheap polynomial repair is first-tested in L9945. Constant relations
   can be exponentially large in degree even at point defect one.
   Generic cofactors spend a cubic sum of row degrees.
8. **Conditional restricted conclusion.** The concrete cofinal supplier
   [[theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier/_index|L9947 asks for degree at most $2n^2$, height $2^{o(n^2)}$, and independent values]].
   It leaves margin with leading coefficient
   $120-72\log_2 3>5.88$, and hence excludes binary-ramp rational sources.
   Steps H and N remain necessary to reach L528.
9. **Open GE.** Exclude an ordinary positive source with complete tape in
   $1101110,1110110$. L4395 pays short sourceful forms with linear surplus;
   nonvanishing at that same integer remains unsupplied. L9947 does not
   discharge this extra target.

More generally degree $\theta n^2+O(n)$ is affordable with subquadratic
coefficient height when
$\theta<(120-68\log_2 3)/\log_2 9=3.855\ldots$.
Applying the surplus-degree lemma at L9947's particular cutoff requires
$\kappa<2$. A larger bound with $\kappa<3.855\ldots$ would instead feed
the generalized cutoff consumer, not prove L9947 as stated.
No strict-weakness relation between the open supplier and L528 is asserted.

## Finite integral families

The retained witnesses lie in the complete integer coefficient body.
Every polynomial equation and full homogeneous evaluation is checked
directly. Each resulting family has evaluated rank $n+1$.

| $n$ | Window | Largest coefficient | Largest individual degree | Certified original margin |
| ---: | --- | ---: | ---: | ---: |
| $4$ | Center defect | $1$ | $18$ | $>149$ bits |
| $4$ | Fixed Thue--Morse word | $1$ | $15$ | $>159$ bits |
| $6$ | Center defect | $3$ | $69$ | $>236$ bits |
| $6$ | Fixed Thue--Morse word | $3$ | $64$ | $>252$ bits |
| $8$ | Center defect | $5$ | $127$ | $>399$ bits |
| $8$ | Fixed Thue--Morse word | $14$ | $88$ | $>520$ bits |

The center defect is the local word $0^{2n-1}10^{n-1}$; these tests vary
the word with $n$. The Thue--Morse tests instead use the same infinite
word $\epsilon_j=\operatorname{popcount}(j)\bmod2$ at the original indices.
The order-eight Thue--Morse family lies already in $M_{88}\subset M_{128}$.
The integer certificate for a margin $m$ is

$$5\max_{i,k}|r_{i,k}|\,3^E\,2^m<2^V.$$

No floating-point sign test is used. These finite data do not supply
cofinality, and the Gaussian edge theorem
[[theory/models_computation/burst_compression/L9948_gaussian_edge_span/_index|L9948 supplies only its explicitly restricted constructive family]].
Its long constant windows already fall within L4475's coverage.

## Failures that determine the next operation

[[theory/models_computation/burst_compression/L9946_degree_cutoff_integral_specialization/_index|L9946 refutes index-free specialization at the largest rational minimal degree and a factor-one last-minimum bound]].
Even surjectivity of $S_D$ onto $\Lambda_n$ would not imply a cheap
representative. The [arithmetic limits](limits.md) give a conditional
rank-stable reduction-modulo-primes criterion and a counterexample to
assuming its hypothesis.

[[theory/models_computation/burst_compression/L9945_primitive_point_defect_family/_index|L9945 refutes the inference from small primitive rows and full function-field rank to full evaluated rank]].
It also realizes the generic rational lower bound with polynomial
coefficient height at most $32$. Its defect-one family needs a raw
constant relation of height $9^L$, while one bounded-coefficient polynomial
operation repairs it.

Individually clearing canonical rational rows can retain a large index.
Canonicalization removes an arbitrary weak-basis choice; it does not
prove an integral height theorem. Joint selection in $M_D$ avoids that
specific loss. The polynomial route needs integral point saturation or actual boundary
lifts with quadratic individual degree and subquadratic height. L9950
identifies the filtered obstruction and bounds the nonunit origin index;
it leaves the height of those lifts open. L9951 retains a genuine
index-eight obstruction and two paid repairs. L9952 repairs the order-24
staircase degree failure by a full original integer span, motivating
L9954's direct cofinal last-direction estimate. An index-only theorem
still leaves the polynomial operation unpaid.

The alternate shortest-direction supplier L9943 remains open. L9937
already gives its rationality alternative; this is not a new weaker
keystone. The polynomial route attacks the original arithmetic exclusion
directly through a spanning family.

## Evidence and controls

From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence/main.py
~~~

The entry point uses explicit checks, including under Python optimization,
one FLINT thread, and a 4 GiB ceiling. It reconstructs the finite objects
from the retained assets and formulas. The general proofs remain author
recorded, tier 0; L9947 is open without a tier.

The quinary replacement pays $25^D$ and the complete $5^E$ prefix factor,
which already exceeds $2^V$. Real convergence alone does not distinguish
the maps. The parent research owner's existing evidence retains the
order-six real-gap vector and native signed and quinary cycles, including
the full quinary denominator recomputation. No real infinite sum is
identified with a two-adic sum, and no source is replaced across orders.
