---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/verify/consumer_review/attacks
title: Adversarial controls for the Hardy consumers
desc: Exact attacks on weakened hypotheses and boundary cases, with the hypotheses
  that exclude each counterexample.
tags: []
sources: []
created: '2026-10-26T20:26:18Z'
updated: 2026-10-26T20:35:38Z
---

# Adversarial controls for the Hardy consumers

Read depth: the four retained statement and proof extracts, in full, and the
operating rules identified in [the report](report.md). The algebra and
control checks below were worked out within this examination. No author
evidence or outside mathematical premise was used.

Each test below identifies what it could falsify and the hypothesis that
decides the outcome. Computation consists of the displayed exact algebra;
there is no numerical sampling or executable mathematical checker. References
to the general derivations are to [derivations.md](derivations.md).

## A. A zero streak in the leading Hankel determinants

The suspect inference was that a string of zero leading determinants might
be treated as a permanent rank bound. Take

$$
F(s)=1+s^4,\qquad f_0=f_4=1,\quad f_t=0\quad(t\ne0,4).
$$

Then

$$
\Delta_1=1,\quad\Delta_2=\Delta_3=0,\quad
\Delta_4=-1,\quad\Delta_5=1.
$$

For instance the size-four matrix is

$$
\begin{pmatrix}
1&0&0&0\\
0&0&0&1\\
0&0&1&0\\
0&1&0&0
\end{pmatrix},
$$

and its determinant is -1. The size-five matrix has antidiagonal
entries 1 and zeros before the antidiagonal except for the (0,0)
entry. Only the reversal permutation contributes to its determinant,
which is 1.

If one prematurely takes r=1, the solved recurrence has q_0=0. Its
first nonzero residual is e_3=f_4=1. Formula (3.1) of the derivations
then gives Delta_4=(-1)^3=-1, exactly the missed determinant.
The frozen proof instead chooses the largest nonzero size, whose
existence comes from the all-large-N separation argument. This
attack therefore does not defeat it.

An independent initial-zero case is F=s: Delta_1=0 and Delta_2=-1.
The zero series and a nonzero constant series are handled separately
by the derivation's antidiagonal argument and its r=1 recurrence.
No inference from the first vanishing minor is justified or used.

## B. Removing integer coefficients defeats the separation

Replace the integer-polynomial condition by rational coefficients and take

$$
f_t(u)=\frac1{t+1},\qquad h_0=1,\quad h_t=0\ (t>0),\qquad g_t=f_t.
$$

These are constant functions of u. Their combined squared energy is
1+sum_{k>=1}1/k^2<infinity, and integral log|h_0|=0. All the
other parameter hypotheses hold.

The series is not rational over K=Q(u). Otherwise a nontrivial fixed
recurrence would give

$$
\sum_{k=0}^q\frac{q_k(u)}{t-k+1}=0
$$

for all sufficiently large integers t. The left side, viewed as a
rational function of an indeterminate T over K, has infinitely many
zeros and is identically zero. Multiplication by T-k+1 and evaluation
at T=k-1 forces q_k(u)=0 for each k, a contradiction.

Here every leading Hankel determinant is nonzero. Indeed,

$$
(H_N)_{ij}=\frac1{i+j+1}=\int_0^1x^i x^j\,dx,
$$

so H_N is positive definite: its quadratic form on any nonzero real
vector is the integral of the square of a nonzero polynomial.
With this h, D_N=H_N. Its nuclear norm is its trace, and

$$
\delta_N=\frac1N\sum_{i=0}^{N-1}\frac1{2i+1}\longrightarrow0.
$$

Thus norm decay alone does not force eventual determinant vanishing.
The rational determinant constants can have arbitrarily negative
logarithmic means. The frozen theorem excludes this witness because
f_1=1/2 is not an integer polynomial. Its integer-polynomial
logarithmic separation is doing essential work.

## C. A nonzero multiplier supported on an arc

This tests replacing the logarithmic hypothesis by the weaker assertion
that h_0 is merely a nonzero L2 function. Let v=1-u and

$$
E=\{u\in\mathbb T:|1-u|\leq1/2\},\qquad
f_t(u)=(1-u)^{t^2}.
$$

The set E has measure strictly between zero and one. Put
h_0=1_E, h_t=0 for t>0, and g_t=1_E f_t. Then f_t is an integer
polynomial and the convolution relation holds. Moreover,

$$
\sum_{t\geq0}\|g_t\|_2^2
 \leq \mu(E)\sum_{t\geq0}4^{-t^2}
 \leq \frac43\mu(E),\qquad
\sum_{t\geq0}\|h_t\|_2^2=\mu(E).
$$

The formal series with coefficients v^{t^2} is not rational over
Q(v)=Q(u). In a putative recurrence
sum_{k=0}^q q_k(v)v^{(t-k)^2}=0, let nu_k be the finite order
of the nonzero rational function q_k at v=0. If k_* is the largest
nonzero index, then for every k<k_*,

$$
\bigl(\nu_k+(t-k)^2\bigr)
 -\bigl(\nu_{k_*}+(t-k_*)^2\bigr)
 =\nu_k-\nu_{k_*}+2t(k_*-k)+k^2-k_*^2
 \longrightarrow\infty.
$$

For large t there is a unique term of least order at v=0. Dividing
by that power of v and evaluating the remaining regular functions
at zero shows that it cannot cancel. This contradicts a recurrence.

This is not a counterexample to L4404: h_0 vanishes on E's
positive-measure complement, so integral log|h_0|=-infinity.
It demonstrates why integrating only over a favorable arc or retaining
only nonzeroness would be insufficient. It is a test of the parameter
statement, not a purported analytic bidisk example.

## D. An unbounded Toeplitz multiplier that satisfies the hypotheses

Take f_0=1 and f_t=0 for t>0, and let

$$
h_t(u)=g_t(u)=\frac1{t+1}.
$$

All these functions are constant in u. The coefficient energies are
finite, h_0=1, and g=hF with F=1. Yet the finite Toeplitz operators
do not have bounded operator norms uniformly in N. If z has all N
coordinates equal to 1/sqrt(N), then ||z||=1 and

$$
\|T_h z\|^2
 =\frac1N\sum_{i=0}^{N-1}
       \left(\sum_{k=1}^{i+1}\frac1k\right)^2
 \geq\frac{\lfloor N/2\rfloor}{N}
       \left(\sum_{k=1}^{\lfloor N/2\rfloor}\frac1k\right)^2,
$$

which tends to infinity.

Nevertheless D_N=h_col h_col^T, and
delta_N=N^{-1}sum_{t<N}1/(t+1)^2 -> 0. The determinant
polynomials vanish for N>=2, exactly as required. The argument in
Section 2 of the derivations survives an example in which an assumed
bounded Toeplitz multiplication operator would fail.

## E. Weak limits: lost normalization, phase cancellation, and changing sources

### Constant-coordinate normalization

For any finite graph prefix F_N, its squared H2 norm is N, since
its distinct time exponents make its N monomials orthogonal.
Without the normalization in (iii), choosing h_N=1/N gives

$$
\|h_N\|_2^2+\|h_NF_N\|_2^2
 =N^{-2}+N^{-1}\longrightarrow0.
$$

The multiplier and product both disappear. The frozen normalization
h_N(0,0)=1 rules this out by preserving one continuous coefficient
functional. Section 6 uses precisely that coefficient, not weak
lower semicontinuity of the norm alone.

### Phase cancellation

Let v_j(u)=u^j on the circle. Then |v_j|=1 and
integral log|v_j|=0 for every j, but v_j converges weak-star to zero
in L-infinity(T). To verify this, first pair against any trigonometric
polynomial, whose pairing is eventually zero, and then approximate
an arbitrary L1 test function by such polynomials.

Thus a bounded logarithmic modulus does not in general survive a
complex weak-star limit. This directly attacks a possible misuse of
lower semicontinuity of integral -log|v|. The frozen outer-factor
construction avoids that misuse: its time-zero coefficient is real,
positive, and at most one. Its functional is integral -log v on
that order interval, for which Section 7 proves lower semicontinuity.
The phase witness is outside that interval.

### Positive collapse

For a fixed positive-measure set E, let v_j=e^{-j} on E and
v_j=1 elsewhere. These functions lie in (0,1] and converge to a
function vanishing on E, but integral -log v_j=j mu(E) is
unbounded. More generally, if v_j in (0,1] converged weak-star to
zero on E, Jensen on E would give

$$
\int_E-\log v_j
 \geq-\mu(E)\log\left(\frac1{\mu(E)}\int_E v_j\right)
 \longrightarrow\infty.
$$

The uniform logarithmic hypothesis forbids this failure. Section 7
establishes the stronger conclusion of a finite logarithmic integral
on the whole circle, not only nonzeroness.

### Changing the marked source

For illustration, take the artificial prefixes

$$
F_j(s,u)=u^j\sum_{t=0}^{j-1}s^t,\qquad h=1-s.
$$

Then h(0,0)=1 and hF_j=u^j(1-s^j), with total squared energy 4.
Coefficientwise, F_j tends to zero because the spatial exponent
escapes. Its limit is no prescribed nonzero graph series.
These are different constant marked sequences, not prefixes of
one fixed sequence and not a claimed family of shortcut orbits.
They show exactly why the stabilization in (6.1) cannot be replaced
by an assertion about varying finite sources.

## F. A positive integer graph with all three analytic properties but no boundedness

Take the artificial sequence x_t=2t+1. It consists of positive
integers and is unbounded, but

$$
F(s,u)=\frac{u}{1-su^2},
\qquad
(1-su^2)F_N=u\bigl(1-s^N u^{2N}\bigr).
$$

The polynomial h=1-su^2 has h(0,0)=1 and squared norm 2.
The displayed product has squared norm 2, so the total energy is
4 for every N>=1. By the independently derived Jensen inequality,
M_N<=log 4. Thus (ii), (iii), and (iv) hold for this unbounded
positive integer graph.

This would refute any argument extending the analytic consumer to
arbitrary positive integer sequences. It does not refute L4405.
For fixed j, |x_{t+j}-x_t|=2j, so the decisive orbit separation
fails. The first three states 1,3,5 also cannot belong to one
permitted shortcut map: they would require a+c=6 and 3a+c=10,
hence a=2. The frozen domain requires odd a>=3. The actual
dynamics, not merely integrality of the exponents, excludes this
witness.

## G. Signed cycles, quinary cycles, and terminal rows

Direct substitution in the specified shortcut map gives the following
orbits. Parentheses denote the repeated portion; the listed K,p are
valid preperiod and period values.

| a,c,n | Orbit | K,p | Exact total energy for h=1-s^p |
| --- | --- | --- | --- |
| 3,-1,1 | (1) | 0,1 | 4 for every N>=1 |
| 3,-1,5 | (5,7,10) | 0,3 | 2+2 min(N,3) |
| 3,-1,20 | 20,(10,5,7) | 1,3 | 2+2N for N<=3; 10 for N>=4 |
| 3,1,1 | (1,2) | 0,2 | 2+2 min(N,2) |
| 5,1,1 | (1,3,8,4,2) | 0,5 | 2+2 min(N,5) |
| 5,-1,1 | (1,2) | 0,2 | 2+2 min(N,2) |

For the signed three-cycle, the odd steps are
(3*5-1)/2=7 and (3*7-1)/2=10, followed by 10/2=5.
For its transient example, 20/2=10 enters that cycle. In the
product with 1-s^3, the only nonzero interior difference once N>=4
is the row t=3, namely u^7-u^{20}. Its squared energy is 2.
The six initial and terminal singleton rows contribute 6, and h
contributes 2, giving total 10. This attains 2+2K+2p.

For the positive quinary cycle, the two odd steps are
(5*1+1)/2=3 and (5*3+1)/2=8, followed by the halvings
8,4,2,1. These are actual finite cycles, not numerical guesses
about long trajectories. The theorem correctly accepts them.
The computations make no claim about any other quinary orbit.

The cases N<p, K=0, and p=1 are explicit in the table. Section 8
proves the row count for every K,p,N, so the table is not being used
as an extrapolation to the infinite parameter range.

## H. Boundary zeros in Jensen and in the spatial Hardy coefficient

Take q(u)=1-u. Its boundary logarithm is integrable even though
q(1)=0, and its logarithmic mean is zero by the root calculation
in Section 2. Thus a boundary zero of the initial spatial Hardy
coefficient is not a missing lower-bound hypothesis.

For a bidisk polynomial with an identically zero exceptional slice,
take H(s,u)=(1-s)(1-u). It has H(0,0)=1, and

$$
\log|H(s,u)|=\log|1-s|+\log|1-u|
$$

almost everywhere on T^2. Each summand is integrable with mean zero.
The slice u=1 is identically zero but has spatial measure zero.
The full logarithmic integral is zero. The slice argument in
Section 8 explicitly accounts for such exceptional slices before
using Fubini, so this case does not expose a gap.

An initial time zero is a different issue. With F=1 and
h=g=s^3 u^2(1-u), both functions are nonzero bidisk polynomials but
the original h_0 is identically zero. Removing the first time power
gives the spatial coefficient u^2(1-u); removing its zero at the
spatial origin changes no boundary modulus. Its logarithmic mean
is zero. This checks that L4404's bidisk consequence does not
silently require the original h_0, or h(0,0), to be nonzero.

## Outcome of the tests

The witnesses in B, C, E, and F would defeat specific weakenings or
misreadings of the hypotheses. A, D, G, and H stress genuine boundary
cases that remain covered. None is a counterexample to either frozen
statement, and the independent derivations do not require an additional
hypothesis. The focused verdict and its limits are in the report.
