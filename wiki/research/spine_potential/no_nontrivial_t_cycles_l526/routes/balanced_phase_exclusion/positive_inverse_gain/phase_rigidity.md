---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/phase_rigidity
desc: |
  Tests of phase-sensitive analytic contraction, finite invariant-measure
  rigidity and rational approximation for the complete positive inverse
  law. Integer chains prevent a uniform summable-norm gap, a positive
  rational cycle retains a resonant Mellin atom, and literal closing
  words pay their full approximation height. The strict rate is open.
tags: []
sources: []
created: 2026-10-21T20:41:59Z
updated: 2026-10-21T20:41:59Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/phase_rigidity

***

The target is L526, every positive periodic point of shortcut Collatz
being one or two. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/syracuse_measure|Syracuse-measure
identity]] retains all inverse words and turns the strict inverse rate
into a bound on positive integer cylinders. This page attempts that
bound through the analytic push on positive integer coefficients, then
attempts the weaker cycle-only conclusion through phase rigidity of
finite invariant measures. Actual integer approximate invariant vectors
decide the proposed norm contraction. A finite positive rational cycle
tests what the phase argument has discarded. Finally, the rational
fixed point of a literal word tests an integer-arithmetic repair.

The exact identities and scoped obstructions below are Plasma AI
author work at tier 0. None proves a strict inverse rate or any part of
L526. The invariant-measure classification is equivalent to L526; the
strict rate and the analytic continuation proposed below are stronger
sufficient conditions, with no converse established. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|full
sketch]] retains the other suppliers and their qualifications.

## An analytic push with every integer coefficient retained

Let $u>1$, put $h_u(z)=z^{-u}$ on positive odd integers, and define

\[
 q_u(z)=\left(1+\frac1{3z}\right)^{-u},\qquad
 (K_uf)(n)=\sum_{U(z)=n}q_u(z)f(z).
                                                               \tag{1}
\]

This is a bounded positive operator on $\ell^1$ of the positive odd
integers. The path telescope of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_proof|L933(a)]]
gives the exact identity

\[
 (K_u^mh_u)(n)=n^{-u}T_u^m1(n).
                                                               \tag{2}
\]

There is no geometric-law substitution in (2). Every exponent, integer
incidence, source and later return of the original sum remains present.
Consequently, with the measure and normalization of the linked page,

\[
 (K_u^mh_u)(n)=n^{-u}\lambda_u^m
                 \mu_u(n+3^m\mathbb Z_3).
                                                               \tag{3}
\]

For $|z|<1$ consider the generating function

\[
 G_u(t,z)=\sum_{m\ge0}t^m
             \sum_{n\ge1\atop n\ {\rm odd}}(K_u^mh_u)(n)z^n.
                                                               \tag{4}
\]

At $|t|\le1$ this is absolutely convergent. Indeed,
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902's
complete Green bound]] gives

\[
 \sum_m(K_u^mh_u)(n)=n^{-u}V_u(n)\le(3n+1)Z_u,
 \qquad Z_u=\sum_{z\ge1\atop z\ {\rm odd}}z^{-u}<\infty.
                                                               \tag{5}
\]

**Attempted supplier.** Prove that (4), as a nonnegative series, is
finite at some $t_0>e^{u/600000}$ and $0<r<1$. A single finite value
would give

\[
 T_u^m1(n)\le n^ur^{-n}G_u(t_0,r)t_0^{-m}
                                                               \tag{6}
\]

for every positive odd $n$, and L933's repeated-cycle consumer would
prove L526. The constants in (6) may grow exponentially in the root;
this is not the polynomial-constant supplier of L939. Nor does an
arbitrary collection of finite root constants imply convergence of
(4) at any $t_0>1$.

The generating function keeps the positive integer coefficients, so
this attempt uses more than the moduli of Fourier coefficients. The
needed extension is in the time variable $t$. Spatial analyticity in
$|z|<1$ at $t=1$ is already (5), and gives no such extension.

### Why the two natural analytic norms do not provide the extension

**Proposition 1.** For every $u>0$ and $m\ge1$,
$\|K_u^m\|_{\ell^1\to\ell^1}=1$. The same holds after killing any
fixed finite set of positive odd integers. Positive, finitely supported
approximate invariant vectors exist outside every such set. For each
$0<r<1$, the push is unbounded in the coefficient norm
$\|f\|_r=\sum_n|f(n)|r^n$, even on nonnegative finite sequences.

*Proof.* Every column of $K_u$ has one nonzero entry $q_u(z)<1$, so
the norm of every power is at most one. For integers $H,L\ge1$ set

\[
 z_j=3^j2^{L+1-j}H-1\quad(0\le j\le L).
                                                               \tag{7}
\]

Every $z_j$ is positive odd, and $3z_j+1=2z_{j+1}$. Thus all the
first $L$ odd-map exponents are exactly one. For fixed $L$, sending
$H$ to infinity makes the product of its $L$ column weights tend to
one and puts the whole chain outside any fixed finite set. This proves
the norm assertion without assuming the existence of another cycle.

For $v=L^{-1}\sum_{j<L}\delta_{z_j}$, the two end coefficients of
$K_uv-v$, and then its interior coefficients, give

\[
 \|K_uv-v\|_1
 \le\frac2L+\frac1L\sum_{j<L}(1-q_u(z_j))
 \le\frac2L+\frac{u}{3z_0}.
                                                               \tag{8}
\]

Here $1-(1+x)^{-u}\le ux$ for $x\ge0$, and the chain increases.
Letting $L$ and $H$ increase proves the positive approximate-invariant
claim. These vectors move with $L,H$; they are not one fixed root's
occupation law.

For the interior norm, fix a positive odd $n$ prime to three and let
$z_a=(2^an-1)/3$ run over its actual positive odd predecessors. Then

\[
 \frac{\|K_u\delta_{z_a}\|_r}{\|\delta_{z_a}\|_r}
       =q_u(z_a)r^{n-z_a}\longrightarrow\infty.
                                                               \tag{9}
\]

The same example works outside a fixed finite killed set by choosing
$n$ and then $z_a$ outside it. $\square$

Thus the summable coefficient norm is bounded but has no strict
operator gap, while damping the spatial coefficients destroys
boundedness. Neither supplies (6). This does not refute an estimate on
the particular orbit $K_u^mh_u$, a different norm, or a fixed-root
bound with arbitrary constants.

There is also a concrete extra obligation in (4). If a positive orbit
has distinct odd values and a subsequence $m_j\to\infty$ with
$U^{m_j}(z)=o(m_j)$, the distinct-value bound in L933(a) gives, for
that one source at those times,

\[
 t^m r^{U^m(z)}z^{-u}\prod_{i<m}q_u(U^i(z))
 \ge z^{-u}e^{-u/3}(2m+1)^{-u/6}t^m r^{o(m)}.
                                                               \tag{10}
\]

For $t>1$ the right side grows along the subsequence. Such an orbit
would prevent (4) from converging. Its existence is not asserted.
More generally, finiteness at $(t,r)$ forces every distinct forward
orbit to satisfy $\liminf_m U^m(z)/m\ge\ln t/|\ln r|$: otherwise
the same lower bound grows on a subsequence. The point is that a
common analytic continuation in both variables also requires a
linear escape estimate for distinct orbits, whereas L526 concerns
cycles.

**Post-mortem.** The broken step is a uniform analytic contraction
on all positive coefficient sequences. Actual integer chains, rather
than rational or Haar surrogates, refute that step. Replacing the
summable norm by an interior analytic norm fails through the exact
large-exponent predecessors (9). Restricting to the initial vector
$h_u$ avoids those counterexamples, but the needed correlation estimate
for its full orbit has not been constructed. A cycle-only spectral
classification avoids the additional escape obligation of (10), and
is the next attempt.

## Can sign-sensitive phases exclude the finite spectral atoms?

A finite positive integer cycle supplies a finitely supported invariant
probability measure for $U$. Conversely, a finitely supported invariant
probability measure on positive odd integers is supported on cycles: on its
finite support, each vertex with positive mass has an incoming vertex,
and invariance forces all mass onto the directed cycles. Thus saying
that all such measures are supported on $\{1\}$ is equivalent to
L526. This replacement has no slack; the proposed new operation is a
phase-sensitive moment estimate, not another decay norm.

Let $x_0,\ldots,x_{K-1}>0$ be any cycle of the affine branches
$x_{j+1}=(3x_j+1)/2^{a_j}$, where $a_j$ are positive integers and
$x_K=x_0$. This statement also permits positive rational cycle points;
the test below examines where integrality would have to enter. Put

\[
 \alpha=\log_2 3,\quad A=\sum_j a_j,\quad
 \delta=\frac{A\ln2-K\ln3}{K}
        =\frac1K\sum_j\ln\left(1+\frac1{3x_j}\right)>0,
 \quad t_k=\frac{2\pi k}{\ln2},\quad
 M_k=\frac1K\sum_jx_j^{it_k}.
                                                               \tag{11}
\]

**Proposition 2.** For every nonzero integer $k$,

\[
 (1-3^{it_k})M_k
   =\frac{3^{it_k}}K\sum_jx_j^{it_k}
         \left[\left(1+\frac1{3x_j}\right)^{it_k}-1\right],
 \qquad
 |M_k|\le\min\left(1,
       \frac{\pi|k|\delta}{\ln2\,|\sin(\pi k\alpha)|}\right).
                                                               \tag{12}
\]

*Proof.* In the cyclic average, replacing $x_j$ by $x_{j+1}$ leaves
$M_k$ unchanged. Also $2^{-it_ka_j}=1$ exactly. Subtracting the two
averages gives the identity, and $|e^{itb}-1|\le|t|b$ for $b\ge0$
gives the bound. $\square$

For a cycle with minimum $n$, one has
$\delta\le\ln(1+1/(3n))$. Thus (12) gives small low-frequency
moments when the real cycle lies high above zero. The positive sign of
the affine offset is visible, and the whole branch word is retained
until the dyadic phases cancel. The tempting inference is that this
near-invariance under irrational rotation forces a continuous measure,
and therefore prohibits a finite cycle.

**The inference fails at the cycle's own resonance.** At $k=K$,
$K\alpha=A-K\delta/\ln2$, so the second bound in (12) becomes

\[
 \frac{\pi K\delta/\ln2}{|\sin(\pi K\delta/\ln2)|}\ge1.
                                                               \tag{13}
\]

It provides no control at precisely that frequency. Finite atomic
measures can have arbitrarily small moments at a fixed number of low
frequencies and a large resonant moment later.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|retained
positive rational cycle]] gives a literal countermodel to this
phase-only inference. Its balanced word has $K=971$, $A=1539$; all its
values lie strictly between $238670$ and $477001$, and its
$\delta<1/600000$. It satisfies every identity in (11)-(12), while

\[
 |M_{971}|>\frac{9999}{10000}.
                                                               \tag{14}
\]

The evidence certifies (14) without floating-point trigonometry. Write
the rational cycle as $x_i=v_i/D$ and let $v_0=\max_i v_i$. Rational
logarithm enclosures prove that every
$971\log_2(v_0/v_i)$ is within $1/500$ of an integer. After rotating
all phases by the phase of $v_0$, their real parts exceed
$1-2\pi^2/500^2>1-20/500^2>9999/10000$. The enclosures use the
positive series
$\ln(a/b)=2\sum_{j\ge0}((a-b)/(a+b))^{2j+1}/(2j+1)$ for
$1\le a/b\le2$, with its complete geometric tail. The defining word
and exact cycle numerators are rebuilt by the retained checker.

**Post-mortem.** The small positive perturbation of the logarithmic
rotation does not destroy its finite atoms. At the period resonance,
the perturbation is exactly large enough to permit them. The rational
cycle does not refute integer cycle exclusion; it refutes an argument
that uses only these moments, positivity and the lower bound on the
cycle entries. Retaining more fixed frequencies cannot fix that
argument. An integer-specific constraint on the joint dyadic scale
and phase is still needed. No such constraint is supplied by (12).

## Put the literal integer address back: the height of a closing word

The proposed repair is to show that a positive integer cannot be too
well approximated, three-adically, by the rational periodic points
carrying slow inverse words. This is a question about actual word
coefficients, not arbitrary points of the three-adic measure.

Let $w=(a_0,\ldots,a_{m-1})$ be a literal inverse word from a fixed
positive odd integer $n$ to $y$. Write $A=\sum_j a_j$ and

\[
 C(w)=\sum_{i=0}^{m-1}3^i2^{A-a_0-\cdots-a_i},\qquad
 D(w)=2^A-3^m,\qquad r(w)=\frac{C(w)}{D(w)}.
                                                               \tag{15}
\]

The rational number $r(w)$ is the unique fixed point of that affine
word. It is positive when $D(w)>0$. Multiplying out the word gives

\[
 nD(w)-C(w)=3^m(y-n),\qquad
 v_3(n-r(w))=m+v_3(y-n)\quad(y\ne n).
                                                               \tag{16}
\]

Here $D(w)$ is prime to three. If $y=n$, the residual is zero and
$r(w)=n$; no finite valuation bound may be applied in that case.

**Proposition 3.** Suppose $y\ne n$, reduce $r(w)=p/q$ with $q>0$,
and put $H=\max(|p|,q)$. Then

\[
 3^{m+v_3(y-n)}\le |nq-p|\le(n+1)H.
                                                               \tag{17}
\]

If $D(w)>0$, then also $H<n2^A$. Consequently, in a sequence of
nonreturning words at one fixed root with $D(w)>0$ and
$A-m\log_2 3=o(m)$, the closing-point height satisfies
$\ln H=m\ln3+o(m)$. The approximation precision $m$ is at the
ordinary rational-height scale, rather than beyond it.

*Proof.* Cancelling $\gcd(C,D)$ in (16) cancels no factor of three.
The nonzero integer $nq-p$ is divisible by the power of three on the
left of (17), and the upper bound is the triangle inequality. For
$D>0$, the endpoint formula gives
$0<C=2^An-3^my<2^An$ and $0<D<2^A$, so reduction can only lower
$H$. The logarithmic conclusion follows from these two bounds. $\square$

Thus the elementary repulsion of rational points from a fixed integer
pays the whole available precision. Applying a stronger theorem that
only concerns approximations to irrational targets would change the
hypothesis: this target is the rational integer $n$. Repeating a fixed
short word can keep $r(w)$ at bounded height and so bound the number of
repetitions unless it returns exactly; the sketch already retains that
useful argument. A changing word of length comparable to $m$ pays the
height in (17) again.

The endpoint constraints alone genuinely permit the dangerous scale.
Fix $n=200003$, set $e_m=\lceil\sqrt m\rceil$ and
$A_m=\lceil m\log_2 3\rceil+e_m+2$, and define

\[
 D_m=2^{A_m}-3^m,\qquad C_m=nD_m-2\cdot3^m.
                                                               \tag{18}
\]

Then $0<C_m<nD_m$, both $C_m,D_m$ are odd,
$\gcd(C_m,D_m)=1$, and $v_3(n-C_m/D_m)=m$.
The formal endpoint is always $y=n+2$, and the excess is sublinear.
All these statements follow directly from (18), including coprimality
because $D_m$ is odd and prime to three. This is explicitly a family
in the scalar relaxation, not a family of actual inverse words. At
$m=1$ its numerator already differs from the only possible one-step
numerator $C(w)=1$. A proof must keep the literal sum (15) to exclude
such scalar data; replacing it by its height and congruence discards
the deciding information.

**Post-mortem.** The repair breaks at a precise attempted gain: a
slow word was expected to give approximation finer than its rational
height allows. Equation (17) shows that the word itself has enough
height to pay that precision. The family (18) separately shows that
the final congruence, parity, positivity and endpoint do not restore
literal word incidence. This does not refute a theorem about the
special coefficients $C(w)$, nor the fixed-root rate. It leaves that
arithmetic correlation unproved. A retry must use the structure of
the changing words in (15), beyond generic rational approximation.

## A complete finite check on the one-step cylinder proposal

The measure page's eventual ratio proposal is stronger than its
exponential-rate target: an exponential bound allows upward steps.
Even the assertion that zero digits enforce contraction at every
subsequent digit is false. Use the three-adic extension of $T_u$ from
the measure page, so that even roots and zero in the finite window
are defined too. For $u=3/2$ let
$B_m=\sum_{n=0}^8T_u^m1(n)=\lambda_u^m\mu_u(Z_{2,m})$. Then

\[
 B_5>\frac{11}{10}B_4.
                                                               \tag{19}
\]

The evidence encloses the complete profiles through depth five with
integer intervals. It retains exponents through $40$ and rounds each
weight $(3/2^a)^{3/2}$ outward using an integer square root at scale
$2^{96}$. For each root, the omitted weight at depth $m$ is at most

\[
 \lambda_u^m\bigl(1-(1-2^{-40u})^m\bigr)
 \le m3^m2^{-60},
                                                               \tag{20}
\]

because the sum over all unrestricted words bounds the omitted
admissible words and $\lambda_{3/2}<3$. The upper bound for $B_4$
pays this tail at all nine roots; the lower bound for $B_5$ uses only
retained positive terms. The rational comparison (19) has a large
margin. This is a finite counterexample to immediate contraction,
not to eventual contraction, arbitrary root constants, a rate off
$F$, or the commissioned strict asymptotic bound.

The same interval calculation also checks the proposed uniform class
bounds in the measure page's interval recursion. At $u=3/2$, depth
six and $Y=162$, put

\[
 s_k=\frac{\sum_{0\le y<162,\ 2^k\mid3y+1}T_{3/2}^61(y)}
                 {\sum_{0\le y<162}T_{3/2}^61(y)}.
 \qquad \sum_{k\ge1}\sqrt{3/2^k}\,s_k>\frac{11}{10}.
                                                               \tag{21}
\]

Here $k\le8$ contains every nonempty class. The denominator is
bounded above with its full exponent tail, the numerators below by
the retained positive terms, and each square root below by an integer
square-root enclosure. Thus every uniform collection of class bounds
$c_k\ge s_k$ has $\Gamma>11/10$ at this tilt; it cannot supply the
proposed $\Gamma<1$. This does not rule out a prefactor, time blocks,
or root-dependent constants.

## Standing and next deciding input

All three attempts serve the same complete cycle link. The analytic
push is exactly the integer-cylinder law, but its two proposed norms
do not give an adequate time radius. Finite-atom rigidity would close
L526 without the stronger rate, but the sign-sensitive moment
supplier loses the integer lattice and admits a large positive
rational cycle. Restoring the lattice through generic closing-point
repulsion pays the entire word height and gives no rate.

No quantitative link moved. The norm suppliers and phase-only
inference fail; the height calculation leaves a special-word estimate
open. These are not failures of the whole phase-sensitive or inverse
family. The
surviving problem is an estimate for the particular full integer law
in (3), or an integer-only exclusion of its finite cycle atoms. The
former must control the orbit of $h_u$ rather than every positive
sequence; the latter must control the changing literal coefficients
in (15), rather than only logarithmic moments and rational heights.
Neither missing estimate is constructed here. Enlarging the finite
profiles, adding fixed moment frequencies or changing the interior
analytic radius does not address the failure points proved above.
