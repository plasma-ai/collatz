---
name: theory/g1_tower/L3314_critical_clock_pair/_proof
desc: |
  Literal clock bounds, a two-term denominator and a positive finite-sum
  identity give a cofinal linear saving at the same original bank.
created: 2026-10-27T23:58:49Z
updated: 2026-10-27T23:58:49Z
---

# theory/g1_tower/L3314_critical_clock_pair/_proof

Put xi=2/3, alpha=log_2(3/2), and lambda=log_2(3)=1+alpha.
In particular 1/2<alpha<3/5. Real and dyadic evaluations of a
series are always distinguished.

## The literal source and its real boundary

The successive support gaps and clock increments obey

$$
 p_{j+1}-p_j=j+7,\qquad
 \alpha(j+7)-3<g_j<\alpha(j+7)-1.                 \tag{1}
$$

Thus g_j is a positive integer. Since G_0=0 and
c_j=2^(G_(j+1))-2^G_j, the ordinary telescoping identity is
1+sum_(i<j)c_i=2^G_j. This is the exact literal coefficient rule.

Write t_j=c_j xi^p_j. From the floor defining G_(j+1),

$$
 0<t_j<2^{G_{j+1}}\xi^{p_j}
 \leq\frac{2187}{512}\left(\frac38\right)^j.
                                                               \tag{2}
$$

Consequently Phi_R(xi)<=2187/320 and f_R(xi)<=3/5.
Also log_2(c_j)=alpha p_j+O(j), so the coefficient root test
gives radius exactly 2^(-alpha)=xi, including the shift by six.
No larger real disk is assumed. Integer coefficients ensure
convergence at xi in the dyadic field.

For completeness, the stated reset schedule has formal H1. Let
S_j=sum_(i<j)d_i=j(j+11)/2 and tau_j=S_j+G_j. At the start of
odd run j the future-maximality score is H_j=3d_j-2tau_j.
It decreases between starts by 3-2(d_j+g_j), and tends to minus
infinity. Inside the odd run the score decreases by five per step.
An even-block time is dominated by the next odd start, because
3d_(j+1)>2g_j by (1). Future maxima therefore exist. If a
present-dominated time lies in odd run j with remaining depth r,
comparison with the next start gives

$$
 5r\geq3d_{j+1}-2g_j
 >(3-2\alpha)(j+7)+2\longrightarrow\infty.          \tag{3}
$$

Thus every sufficiently late present-dominated depth tends to
infinity. This is a statement about the formal word.
For full real reset banks Y_j=x_(tau_j)+1 the homogeneous multiplier
from the initial bank is
(3/2)^S_j / 2^G_j=2^((2-alpha)j+{alpha p_j}).
For the normalized banks Y_j/2^d_j it is
2^((1-alpha)j+{alpha p_j}); both grow. The real affine tolls
are positive. These observations assert no integer realization.

## One cancellation and its positive image

Fix j>=5. Put s=j+6, w_i=2^g_i-1 and

$$
 B=w_{j-1}-2^{g_{j-1}}w_jZ^s,\quad
 D=p_{j-1}+1,\quad N=p_j+s=p_{j+1}-1.              \tag{4}
$$

The terms at degree p_j cancel exactly. The highest earlier
shifted support is p_(j-2)+s=p_(j-1)+1=D. The next shifted
support is p_j+s=N, and the next unshifted one is N+1.
Hence, with A the degree-D truncation of B Phi, both polynomial
degrees are at most D and ord_Z(B Phi-A)=N. There are no
discarded coefficients between D and N.

By (1), g_(j-1)>=3 and

$$
 \frac{t_j}{t_{j-1}}
 =\frac{(2^{g_j}-1)\xi^s}{1-2^{-g_{j-1}}}
 <\frac{3/4}{7/8}=\frac67.
                                                               \tag{5}
$$

Therefore B(xi)=w_(j-1)(1-t_j/t_(j-1))>w_(j-1)/7>0.
The exact finite-sum identity

$$
 A(\xi)=B(\xi)\sum_{i=0}^{j-2}t_i+w_{j-1}t_{j-1}>0             \tag{6}
$$

proves positivity of the numerator without assuming positivity of
its coefficients. At clearing degree n=D+6, the original image is

$$
 u=3^nB(\xi)>0,\qquad v=2^6 3^D A(\xi)>0.         \tag{7}
$$

Both numbers are ordinary integers. Thus uY+v cannot vanish at
any positive real bank Y, in particular at the same positive
integer used in the dyadic hypothesis.

## Full price and the actual dyadic tail

For a polynomial P write ||P||_xi=sum |P_k|xi^k. Equation (5)
gives ||B||_xi<2 w_(j-1)<2^(g_(j-1)+1). Truncation and the
positive source bound (2) give ||A||_xi<=||B||_xi Phi_R(xi).
The complete coefficient price, with the entire original shift,
satisfies

$$
 \begin{split}
 C&=3^{D+6}\bigl(\|B\|_\xi+\xi^6\|A\|_\xi\bigr)\\
  &\leq3^{D+6}\|B\|_\xi(1+3/5)
   <3^{D+6}2^{g_{j-1}+2}.                         \tag{8}
 \end{split}
$$

Every remaining unshifted tail term has dyadic order at least
p_(j+1)+G_(j+1); every shifted tail term has order at least
N+G_j+g_(j-1). The support and the clock both increase. Thus
if f_2(xi)=-Y, then

$$
 uY+v=-3^{D+6}\xi^6(B\Phi-A)_2(\xi),\qquad
 2^V\mid uY+v,
$$

where V is the integer in the statement. Possible cancellation
between later terms only increases their total dyadic order.
No evaluated-content division is used.

The floor bounds give G_j>alpha p_j-2j-1 and
g_(j-1)>alpha s-3. Consequently

$$
 V>\lambda N-2j+2,\qquad
 \log_2 C<\lambda(D+6)+\alpha s+1.
$$

For the second candidate in the minimum defining V, use
p_(j+1)=N+1; it has the stronger lower bound
lambda(N+1)-2j+3. Subtraction, with N-D-6=2s-7, yields

$$
 V-\log_2 C>
 \lambda(2s-7)-\alpha s-2j+1
 =\alpha j+6-\alpha>j/2+5.                        \tag{9}
$$

For one fixed positive integer Y, eventually 2^V>YC. But (7)
makes uY+v a positive ordinary integer, while (8) bounds it by
YC and its dyadic divisibility bounds it below by 2^V. This
contradiction proves the asserted exclusion. Separate finite
realizers of the word play no role.

## What can transfer and what is still missing

The cancellation itself applies to any literal source with
increasing supports p_i and positive clocks G_i. For j>=2 put
s_i=p_i-p_(i-1), delta_j=max(0,s_j-s_(j-1)),
D_j=p_(j-1)+delta_j and N_j=min(p_j+s_j,p_(j+1)).
Assume s_j<=D_j<N_j. The same B cancels degree p_j, and
the numerator can be truncated at D_j. Its image is positive
whenever t_j<t_(j-1), by the same finite-sum identity. Its
valuation is at least

$$
 6+\min(p_j+s_j+G_j+g_{j-1},p_{j+1}+G_{j+1})
$$

for the fixed original shift six. Define the finite positive sum
T_j=sum_(i<j)t_i and Lambda_j=1+xi^6 T_j. The same truncation
bound gives C<3^(D_j+6)2^(g_(j-1)+1) Lambda_j, without requiring
the infinite real series to converge. Writing E_j=alpha p_j-G_j,
a sufficient growing saving is

$$
 \lambda s_j-\lambda\delta_j-E_j
 +\min(s_j,s_{j+1}+g_j-g_{j-1})-\log_2\Lambda_j
 \longrightarrow+\infty.                                      \tag{10}
$$

along such indices with decreasing t_j. If Phi_R(xi) is finite,
the term log_2 Lambda_j is bounded and may be omitted. A different
fixed nonnegative prefix can be carried in the complete graph;
it replaces Lambda_j by a constant plus a positive constant times
T_j, which changes its logarithm by a bounded quantity.

The critical clock proves (10). More generally, fix
alpha<beta<alpha+2 and a positive integer a with
alpha(a+1)>beta+1. Set p_j=j(j+2a+1)/2,
G_j=floor(alpha p_j-beta j), and use the full shift a.
Then g_j>alpha(j+a+1)-beta-1>0, so the coefficients are literal.
Their weighted terms satisfy

$$
 \log_2 t_j=(\alpha-\beta)j+O(1),\qquad
 E_j=\beta j+O(1),\qquad s_j=j+a,\quad\delta_j=1.
$$

In particular sum t_j converges. There must be cofinally many
indices with t_j<t_(j-1): otherwise this positive sequence would
be eventually nondecreasing although it tends to zero. Since
g_j-g_(j-1)=alpha+O(1), the expression (10) is
(2+alpha-beta)j+O(1), which tends to infinity. The positive
first-form argument at those same indices proves the stated
parameter-family exclusion. The proof uses the actual strict
decreases; it does not assume that every weighted term decreases.

In contrast, for g_j=1 and
quadratically increasing p_j, E_j=alpha p_j-j is of quadratic
size while the positive terms in (10) have linear size. Thus this
raw-price criterion does not pay on that unit-gap calibration. This
does not rule out further savings from actual odd evaluated content.
Formal H1
alone has not supplied (10), a replacement with more cancellations,
or any cofinal second-minimum estimate. No arbitrary-H1 conclusion
is drawn.
