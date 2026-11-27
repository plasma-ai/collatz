---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/selection_and_repairs
title: Selected source characters and failed price shortcuts
desc: |
  Exact selected-coset transference, full endpoint equations, polynomial syzygies, paid positive-ray lifts and determinant repairs with the quantitative gap explicit.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Selected source characters and failed price shortcuts

***

All arguments are author-recorded. The target and normal conventions are in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/source_chain|the complete source chain]].

## Invalid shortcuts

These examples delimit the quantitative question.

1. **False as a general necessity:** a selected character or cone price is
   governed by the last successive minimum. A diagonal lattice
   Z e1 + H Z e2 with h(x)=x1 mod 3 has selected minimum 1 and last minimum H.
   The relevant object is the specified dual-coset distance, not the whole
   dual minimum or the longest basis vector. L10461 supplies its polynomial
   transference factor. The exact computation in the selected-distance argument below uses that object.
2. **False:** a nonintegral 2-adic value cannot have a fixed short rational
   relation or a rational plane. For v=1/3 in Z_2, the plane
   9y0+3y1+y2=0 lies in every congruence lattice
   y0+v y1+v^2 y2=0 mod 2^N. A quadratic algebraic value also supplies a fixed
   relation. No assertion of balanced minima follows just from v not being an
   ordinary integer.
3. **Unproved at the asserted scope:** the evaluation kernel always has rank
   m-3, or the positive-root class is always present. These require rank
   hypotheses. For a prefix F=1+O(z^L), L>2m, all forms satisfy
   P0+P1+P2=0, and the evaluation image has rank at most two. The rational
   native cycle eventually has no form in the positive-root class at all.
   A nonrational extension after that prefix does not repair the fixed finite
   order. The proper general statement is rank(kernel)=rank(Lambda)-rank(image).
4. **Overstatement removed:** non-D-finiteness does not rule out all
   functional equations, nor every available determinant zero lemma. The
   zero-gap argument rules out a polynomial-coefficient linear differential
   equation, hence algebraicity, because its eventual recurrence propagates a
   sufficiently long zero block. It proves nothing about nonlinear or Mahler
   functional equations. No usable such equation for an arbitrary H1 word is
   supplied here.
5. **Overstatement removed:** the displayed 9^m real-plane squeeze failed;
   this does not prove that every argument using real planes fails. An
   improvement using further divisibility or a different chosen determinant
   would need a new estimate. None is claimed here.
6. The greedy 0/1 digit control has only a **finite** zero-gap measurement.
   Unbounded zero gaps, and especially tending pd depth, were not proved for
   it. It is nonliteral in every use.

## Split products and determinant repairs

For anchor truncations p_i, write B_ij=(X-p_i)(X-p_j). If an integral normal
form is represented as A=sum w_ij B_ij and all w_ij(rho)>=0, with one positive,
then A(rho,-C)>0 for C>0. This sign certificate is valid. The claim that four
or more products give an adequate nonzero homogeneous count is not.

**False link N1-count — explicit identities.** All B_ij lie in the
three-dimensional Q(z)-space of quadratics. For example,

    (p_j-p_k) B_il + (p_k-p_l) B_ij + (p_l-p_j) B_ik = 0.   (4)

These are actual polynomial identities; small-degree examples fit the normal
box. Increasing the number of products increases this kernel too. A collision
in their coefficient representation can be the zero polynomial, regardless of
the apparent improvement in the box exponent. A many-point fibre also need
not contain an ordered pair in the proposed cone: x+y=constant is an antichain
in the positive coordinate order. No general cone Siegel lemma follows from
the count.

**Repair N1a — quotient before counting or reducing.** The implemented test
first computes a unimodular HNF of the map from all integral split-product
coefficients to the complete polynomial A. It keeps the integer lifts and
separates its zero rows. It then imposes every contact row on the entire
integral image and reduces in the full weighted A metric. This removes (4)
without substituting a convenient rational sublattice.

The first test was run at m=33,43,56 on half-clock, unit resets, the retained
unit realizer, actual x0=27, and the greedy source-three control. It uses the
four deepest available truncations below m/2, retaining every even block;
the unit realizer has only three such anchors at m=33, and all three are used.
At half-clock the results are:

| m | anchors | representation kernel rank | zero-polynomial rank | form rank |
| --- | --- | ---: | ---: | ---: |
| 33 | 2,5,9,14 | 126 | 102 | 24 |
| 43 | 5,9,14,20 | 124 | 103 | 21 |
| 56 | 9,14,20,27 | 128 | 111 | 17 |

The constructed positive rays below certify nonzero specialized images.
Their prices do not determine the minimum over the evaluated cone.
The x27 control has a retained cone form at m=43
with weighted log price 34.490, safely above its source floor.

**Repair N1b — actually construct the selected positive ray.** Add back the
exact polynomial identity kernel, map the whole contact kernel to the values
(w_ij(rho)), and solve for a last-coordinate positive ray. Clear every
denominator. The output is an explicit integral lift with all other weights
zero at rho, together with its full A and full coefficient content. Primitive
division is checked afresh for integral coefficients and all normal contact
rows; no precision is assumed to survive unchecked.

These lifts exist in all fifteen cases. Some resulting primitive weighted
log prices are:

| source | m=33 | m=43 | m=56 |
| --- | ---: | ---: | ---: |
| half-clock | 516.483 | 664.124 | 831.950 |
| unit resets | 297.665 | 331.974 | 381.087 |
| unit realizer | 170.177 | 332.266 | 556.618 |
| x27 | 539.933 | 987.747 | 1553.442 |
| greedy source three | 117.510 | 167.071 | 237.593 |

These are exact constructed upper prices displayed logarithmically. They are
not minimum lower bounds. All original source and integer-lift factors are
retained in [[theory/g1_tower/L12557_selected_quadratic_certificates/_index|the finite certificate statement and its replay]]. The bad upper bound is not a no-go
theorem for a better cone vector. It does reject treating the affine lift as
free. The proposed distinction “cheap cone on formal words, expensive on
integral controls” was not established by this first construction.

**Different repair N3 — a monomial-determinant approximant basis.** Start
with three identity rows. At coefficient k, compute their discrepancies against
(1,F,F^2), eliminate all but one discrepancy over Q, and multiply the pivot
row by z. Clear each resulting row to its primitive integer polynomial. Over
Q[z] the rows span the exact order-k contact module, and each step multiplies
the determinant by a nonzero rational constant times z. Thus at order N,

    det B(z)=b z^N,  b a nonzero integer.              (5)

The entire determinant, every cleared coefficient, and contact are checked.
When all shifted row degrees max(deg P0,deg P1+1,deg P2+1) are at most m-1,
push each row to the allowed cap by a common power of z. The specialized
matrix has nonzero determinant. Therefore one row escapes every fixed C.

This is a genuine escape certificate, not a qualitative claim of a rank that
was not computed. It does not imply the integral span is saturated. For the approximant test, the bounded 1/2 digit source replaces the
greedy 0/1 source; the other four sources and all three orders agree.
At all fifteen approximant cases the caps fit. The half-clock maximum weighted log prices
are 409.238, 671.082, 1063.117 at m=33,43,56; on unit resets they are 60.900,
93.803, 146.982. For half-clock m=33, b has 856 bits, only 41 of them its binary
valuation. Clearing the rational module basis is therefore a real cost. These
prices also fail to furnish the required bound. Again, they say nothing about
the cheapest vector in the entire integral contact lattice, which the original
head construction prices much better.

**Post-mortem.** The split cone added many redundant polynomial variables and
then imposed a stricter sign condition than the original source-escape problem.
Quotienting and full integral lifting repair the invalid construction, but not
its price. The three-row basis replaces the sign cone by an exact determinant
certificate; its clearing/saturation cost then becomes the unbounded input.
Repeating either arbitrary basis construction at larger m is not the next
attack. A class-specific estimate is still the appropriate repair.

## A specified character and its exact dual distance

The original head is

    h(A)=[z^(m-1)](P1 F+P2 F^2)=-[z^(m-1)]P0.

Only that P0 coefficient survives in I_A modulo three, so

    I_A = -2^(m-1) h(A) mod 3                         (6)

for **every** integer C, without assuming 3 divides C. The entire projection
ideal is the gcd of h on a unimodularly certified integral kernel basis.
The recomputed ideals are 4,8 on the unit input, 12,12 on the primitive
input, and 64,256 on half-clock at m=33,43. The primitive input has all even
block lengths even, so F=0 mod 3 and the head is absent. Its full source-image
ideal has ternary valuation one, so (3) with k=1 repairs the character there.

Put the weighted lattice in its Euclidean span, and define

    mu_h=min{||A||_(w,2): chi(A)!=0},
    delta_h=min{||v||_2: <v,A> = chi(A)/3 mod Z
                         for every A in the lattice}.

The Gaussian argument reproduced below gives

    1/3 <= mu_h delta_h <= (r ln 2+2 ln(5/2))/pi.       (7)

For reference, the argument compares the primal and shifted-dual Gaussian
character sums. Splitting each Gaussian at mu_h or delta_h bounds both tails
by 2^(r/2)exp(-pi mu_h delta_h/2), and the nontrivial third-root real part
is -1/2. This gives the stated factor. Passing to the full weighted l1 norm
costs at most sqrt(3m-2). This consumes the specified character, not a minimum
of the whole dual.

**Finite certificates.** A constructed selected primal vector of squared
weighted Euclidean norm p gives delta_h^2>=1/(9p). An explicitly constructed
dual vector d gives delta_h^2<=||d||^2. These statements are checked by exact
rational arithmetic and pairings against a fresh entire integral kernel,
without trusting reduction output or a floating inverse Gram matrix.

| source | m | selected full l1 log price | log2 lower bound for delta | log2 upper bound for delta |
| --- | ---: | ---: | ---: | ---: |
| unit | 33 | -3.177 | 3.941 | 5.322 |
| unit | 43 | -5.812 | 6.431 | 8.558 |
| primitive, I/3 mod 3 | 33 | -2.095 | 0.849 | 0.849 |
| primitive, I/3 mod 3 | 43 | -7.540 | 6.645 | 6.645 |
| half-clock | 33 | 4.912 | -3.579 | -0.391 |
| half-clock | 43 | 4.436 | -2.978 | 0.942 |
| x27 | 33 | 22.092 | -20.640 | -20.640 |
| x27 | 43 | 32.130 | -30.633 | -30.633 |
| nonliteral source three | 33 | 11.541 | -10.468 | -10.468 |
| nonliteral source three | 43 | 15.756 | -14.568 | -14.568 |

Rounded coincident endpoints are not a claim of exact equality. The exact
rational norm squares are retained. These are selected-class bounds, not
merely large basis-vector prices. For example, the x27 m=43 certificate gives
mu_h>=2^29.0478 in the weighted Euclidean norm on the entire head class.
The source-three vectors are captured below their full integer floor. The
unit-source constant still makes its consumer floor about -640/-636, so the
cheap unit representatives do not exercise the cofinal contradiction regime.

**Open quantitative input.** At one cofinal collection of actual-H1 orders,
for an explicit nonzero escape character, prove

    delta_h >= 2^(-(gamma-epsilon)m-o(m)).             (8)

Then (7) constructs the required l1-priced representative, with only a
polynomial loss. This is an explicit selected-coset inverse problem. It is
not a proved weakening of L527, and choosing one particular character can
be stronger than merely asking for some escaping form.

There is also a conditional source-induced *upper* bound: when the top head
is nontrivial, the vector whose (j,a) weighted coordinate is

    +/- 3^(m-2) (-C)^j / 2^(2m-2)

represents the head character, by (6) and 2^(2m-2)=1 mod 3. Projection onto
the lattice span only shortens it. Hence
delta_h<=O_C(sqrt(m))2^(-gamma*m). Dividing by the full common source precision
can strengthen it. This is a consequence of the hypothetical integer source,
not a prohibition against proving (8) from literal H1 and contradicting that
source. The same caution applies to the source-adapted character.

## Literal endpoint cancellation

This formulation retains the exact affine class and all contact rows.
Let J be the N by (3m-2) coefficient matrix of A(z,F) mod z^N, with columns
(j,a) at the native degree caps. Let W=diag(rho^a), let V=W ker_R J, and let
h be the integer coefficient vector with -1 at (0,m-1) and zero elsewhere.
The integer kernel of J is saturated. Thus every integral linear functional
on it extends to Z^(3m-2), and its weighted dual is
projection_V(W^(-1) Z^(3m-2)). Consequently the top-head coset has the exact
distance formula

    delta_h = min_(u in Z^(3m-2), t in R^N)
                 || W^(-1)(h/3+u+J^T t) ||_2.         (9)

This is not a relaxation to an unpriced source dual. An adapted character
uses an integral extension of that character in place of h; saturation
guarantees its existence, and the full integer basis constructs it.

In particular a small candidate in (9) supplies, for each allowed column,

    |u_(j,a)+h_(j,a)/3
        + sum_(k=0..N-1-a) [z^k]F^j t_(a+k)|
       <= delta_candidate rho^a.                    (10)

Each t_l may be reduced modulo Z into [-1/2,1/2], compensating u by an
integer row combination. The j=0 equations then put the low t_l near integers
and t_(m-1) near 1/3, with their exact weighted errors. The unknown high
coordinates t_m,...,t_(N-1) have to solve the F and F^2 equations together.
Bounding those high-coordinate cancellations is the missing input; they are
not independent integer variables and have no positivity sign.

Here is the literal structure that a repair can use without discarding a
cluster. Let s_k=1+sum_(i<=k)c_i=2^(E_k), and extend t_N=t_(N+1)=0. Define
the backward-convolution quantities T_j(a)=sum_k [z^k]F^j t_(a+k). Then

    T_1(a)+t_a = sum_k s_k (t_(a+k)-t_(a+k+1)),       (11)
    T_2(a)+2T_1(a)+t_a
      = sum_(k,l) s_k s_l
          (t_(a+k+l)-2t_(a+k+l+1)+t_(a+k+l+2)).       (12)

Both follow exactly from F+1=(1-z)G_hor. On any complete constant staircase
block k in [b,e), the contribution to (11) is

    2^(E_b) (t_(a+b)-t_(a+e)).                       (13)

Thus long odd runs reduce this dual condition to their endpoints; no internal
even letter or source factor has been dropped. Equation (12) is the compatible
second-order condition. This is a dual-coordinate use of the horizontal
identity, not a new universal-point or original-image descent construction.

**First test of this formulation.** [[theory/g1_tower/L12557_selected_quadratic_certificates/_index|the finite certificate statement and its replay]] reconstructs an
integer extension and exact rational t from the four actual dual witnesses
(half-clock and nonliteral source three, m=33,43), using unimodular HNF. It
reduces t modulo one and verifies (9)--(13), including every full constant
block, against the original matrix. The source-three cumulative coefficients
s_k are not powers of two; the half-clock coefficients are. The test does not
prove a quantitative lower bound. It leaves a precise repair task: use tending
pd depth and the complete power-of-two staircase to prevent the high t
coordinates from cancelling the forced head fraction with the accuracy in
(10) at exponent gamma-epsilon. A generic singular-value estimate, finite-field
normality, or the fact that the number of deep anchors grows does not do this.

The actual source-induced small dual shows why this must use more than an
integer value or formal contact. No such endpoint inverse theorem is proved
here. The next required estimate is to derive a deterministic error
propagation or alternative short integer relation from (11)--(12), keeping
all endpoint terms; if that step already admits the literal half-clock prefix
at the proposed accuracy, revise it before using it. The retained exact t vectors are available for that test. This is the remaining credible analytic
construction, not a request for a larger lattice census.

## Gaussian transference, with its full argument

For a rank-r Euclidean lattice and a nontrivial integer character modulo q,
let mu be the smallest norm with nonzero character and delta the distance
of its specified dual coset. The bound is

    1/q <= mu*delta <= (r ln 2+2 ln 3)/pi.

For q=3, replace ln 3 in the upper bound by ln(5/2). The following
argument is the same deduction as
[[theory/g1_tower/L10461_polynomial_selected_character_transference/_index|L10461's specified-character transference]],
included to retain the relied-on proof. In the formulas below its modulus
is denoted m, independently of the normal-order parameter.

Let $V$ be the real span of $\Lambda$. Choose a lattice basis and its
Euclidean dual basis. Assigning the prescribed pairings $h(b_i)/m$
constructs a representative $a\in V$ of the nontrivial coset
$D_h=a+\Lambda^*$. This coset is discrete and misses zero. Both minima
in the statement are attained and positive. Pairing a nonzero-head vector
with any vector of $D_h$ gives a noninteger multiple of $1/m$, so
Cauchy--Schwarz proves $\mu\delta\geq1/m$.

Write

$$
 \theta_L(s)=\sum_{x\in L}\exp(-\pi\|x\|^2/s^2).
$$

Periodizing the Gaussian over a fundamental domain and computing its
Fourier coefficients gives

$$
 \theta_L(s)=\frac{s^r}{\det L}\theta_{L^*}(1/s).
$$

Indeed the coefficient at $y\in L^*$ is
$s^r\exp(-\pi s^2\|y\|^2)/\det L$. The Gaussian and its Fourier series
are absolutely convergent. The same formula with a translation, followed
by the triangle inequality, gives

$$
 \theta_{a+L}(s)\leq\theta_L(s),\qquad
 \theta_L(\sqrt2s)\leq2^{r/2}\theta_L(s).                 \tag{1}
$$

The second inequality follows because the dual theta sum decreases when
$s$ increases in the Poisson expression.

The normalized character sum

$$
 R(s)=\frac{\sum_{x\in\Lambda}e^{-\pi\|x\|^2/s^2}
              e^{2\pi i\langle a,x\rangle}}{\theta_\Lambda(s)}
     =\frac{\theta_{D_h}(1/s)}{\theta_{\Lambda^*}(1/s)}>0              \tag{2}
$$

is real; changing the sign of the coset does not change its theta sum.
Every vector of norm less than $\mu$ has trivial character. Splitting
the remaining Gaussian exponents in half and using (1) yields

$$
 R(s)\geq1-2T(s),\qquad
 T(s)\leq2^{r/2}e^{-\pi\mu^2/(2s^2)}.                   \tag{3}
$$

Here $T(s)$ is the Gaussian mass outside the open ball of radius $\mu$,
divided by the entire mass. This estimate uses no minimum of the whole
lattice. On the dual side every point of $D_h$ has norm at least $\delta$.
Another split, then both inequalities in (1), gives

$$
 R(s)\leq e^{-\pi s^2\delta^2/2}
       \frac{\theta_{D_h}(\sqrt2/s)}{\theta_{\Lambda^*}(1/s)}
       \leq2^{r/2}e^{-\pi s^2\delta^2/2}.               \tag{4}
$$

Take $s^2=\mu/\delta$ and set
$t=2^{r/2}e^{-\pi\mu\delta/2}$. Equations (3)--(4) imply
$1-2t\leq R(s)\leq t$, hence $t\geq1/3$. Taking logarithms proves
the stated upper bound. For $m=3$ the real part of a nontrivial character
is $-1/2$, so (3) has $3/2$ in place of $2$. Then $t\geq2/5$, giving
the sharper constant. The character need not be surjective for the
general bound.

Finally $\|v\|_2\leq\|v\|_1\leq\sqrt U\|v\|_2$. Apply the first
inequality to a selected $l^1$ minimizer and the second to a selected
Euclidean minimizer. This proves the last assertion. The argument never
replaces the selected coset by an arbitrary short dual vector.

All finite assertions are at their stated inputs; [[theory/g1_tower/L12557_selected_quadratic_certificates/_index|the finite certificate statement and its replay]] checks the retained witnesses.
