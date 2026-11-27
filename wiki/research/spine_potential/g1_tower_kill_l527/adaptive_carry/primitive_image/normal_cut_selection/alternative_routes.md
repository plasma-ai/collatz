---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/alternative_routes
desc: Quadratic-word realization, scalar tail-chain collapse, a two-limit counterexample, growing dyadic jet rank, and exact remaining arithmetic gaps.
tags: []
sources: []
created: 2026-10-27T01:24:55Z
updated: 2026-10-27T01:24:55Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/alternative_routes

***

These arguments test possible replacements for the missing primitive-height
estimate. They preserve complete elementary deductions and the exact scope
of the failures. They do not prove L527 or classify a strictly weaker
keystone. No new external theorem is presumed.

## Quadratic depth ladder

Let $d_i=c+i^2$, with integers $c,g\ge1$, and write
$c_i=\sum_{j<i}(d_j+g)$ for run starts. Put $B_i=3d_i-2c_i$.
Eventually $B_{i+1}-B_i=3(2i+1)-2(d_i+g)<0$ and $B_i\to-\infty$.
At offset $r$ of run $i$, the score is $B_i-5r$. The largest subsequent
anchor score is $B_{i+1}$; the intervening zero scores are smaller once
$3d_{i+1}>2g$. Thus the exact late pd condition is

$$5(d_i-r)\ge3d_{i+1}-2g.$$

The minimum pd depth tends to infinity and no late zero is pd. This
proves positional H1 for the full word, including ties. The homogeneous
multiplier has logarithm

$$ (\log_2 3-1)\sum_{j<i}d_j-gi
  =(\log_2 3-1)i^3/3+O(i^2),$$

so any hypothetical positive realization diverges. This constructs a
formal word, not a positive-integer realization. Fixed-term moving-window
bounds do not contradict it: any fixed number of later anchors is
$O(n^2)$ letters away, against hypothetical state log height of order
$n^3$. Multiplicatively growing selected depths require indices growing
by their square roots, and their intervening sum of squares violates
the bounded relative stretch in the recorded fixed-term geometric route.

Set $q=2/3$, $S(k)=k(k+1)(2k+1)/6$, $x=2^gq^c$, and

$$\Psi(x)=\sum_{k\ge0}x^kq^{S(k)},\qquad
\alpha_n=\sum_{k\ge0}2^{gk}q^{\sum_{j=1}^k d_{n+j}}.$$

These sums converge dyadically. The bank reset and inverse give

$$2^{g+d_{n+1}}m_{n+1}=3^{d_n}m_n+(2^g-1),\qquad
\alpha_n=-\frac{3^{d_n}m_n}{2^g-1},$$

$$\alpha_n=x^{-n}q^{-S(n)}
\left(\Psi(x)-\sum_{k<n}x^kq^{S(k)}\right).$$

The coefficient identity is
$S(n+k)-S(n)=S(k)+nk^2+n(n+1)k$. Consequently a whole suffix has a
positive-integer realization at an anchor if and only if, for some
$n\ge0$ and odd $m\ge1$,

$$\Psi(x)=\sum_{k<n}x^kq^{S(k)}
-\frac{x^nq^{S(n)}3^{c+n^2}m}{2^g-1}.\tag{Q}$$

For sufficiency, the right side identifies the inverse parity seed
$2^{d_n}m-1$. Every finite initial parity residue is fixed by the inverse
construction; forward iteration of that positive integer therefore
realizes the entire suffix. Necessity is the bank identity. A start
inside a run can be moved to the next anchor. Exclusion of (Q) is open
here. Irrationality of the dyadic value is sufficient but is not proved,
nor needed as an assumption for stating the restricted exclusion problem.
No claim about the outside literature's first open exponent is made.

## Successive tails do not create independent Padé equations

Write $e_k=2^{gk}q^{ck+S(n+k)-S(n)}$ and
$F_j(z)=\sum_{k\ge0}(e_{k+j}/e_j)z^k$. Then

$$F_0(z)=\sum_{k<j}e_kz^k+e_jz^jF_j(z).$$

A common degree-$N$ denominator cancels coefficient $k>N$ of $QF_j$
exactly when $\sum_i Q_i e_{k+j-i}=0$. For $r$ successive tails and
balanced intervals $N<k\le2N-r+1$, the distinct indices $k+j$ are
exactly $N+1,\ldots,2N$ whenever the interval is nonempty. These are
the scalar diagonal Padé equations; extra rows duplicate them. At
anchors $6,8,10,12$, degrees $1$ through $4$, and two or three tails,
the 20 nonempty systems have that rank and denominator. The other 12
cases supply no positive balanced interval.

Unrelated arguments escape the tail identity, but one integer realization
then supplies no extra rationality relation for them. Such a repair
requires new arithmetic input. As a different first test, varying the
numerator degree over $L\in\{0,N,\max(1,\lfloor N/2\rfloor),2N,3N\}$
for $N\in\{1,2,3,4,6,8\}$ gives 145 distinct exact forms at anchors
$4,6,8,10,12$. The best original valuation/height-bit pairs are
$(233,211),(233,211),(649,637),(1012,1026),(1491,1560)$.
All listed roots are negative; the last three come from $(N,L)=(2,1)$
and divide full pullback content $3^{d_n}$. The first two describe one
original direction in different charts. This finite improvement does
not bound all growing orders; [combinations](projected_pairs.md) give
another improvement and the [full norm tests](finite_cases.md) pay the
coefficient cost itself.

A local bank bound also cannot be pulled back by deleting the affine
toll. If $m_n=(3^{S_n}m_0+E_n)/2^{T_n}$ and
$G_n=S_n\log_2 3-T_n$, then
$\log_2m_n\ge\mathrm{margin}-d_n\log_2 3$ gives only

$$m_0\ge2^{\mathrm{margin}-d_n\log_2 3-G_n}-E_n/3^{S_n}.$$

For $d_0=d_1=g=m_0=m_1=1$, the reset is
$m_1=3m_0/4+1/4$. Its lower bound $m_1\ge1$ does not imply
$m_0\ge4/3$. Any asymptotic toll removal needs a proved estimate.

## The two completions need the same rational number

The real sum $\alpha_\infty$ above is positive, whereas a positive
integer realization would make $\alpha_2=-3^Dm/(2^g-1)<0$ in the
dyadic completion. For a rational pair $U,V$,

$$U\alpha_2+V=(U\alpha_\infty+V)+U(\alpha_2-\alpha_\infty).$$

Small real approximation error does not control the second term. A
product formula cannot identify the two different limits. An explicit
counterexample uses $a_k=2^{k+1}/(1+2^{k+1})$: the sum of the positive
rational terms $a_{k+1}-a_k$ is $1/3$ over the reals and $-2/3$ over
the dyadics. The form $3X-1$ vanishes at the real sum and is $-3$ at
the dyadic sum. Multiplying these two norms gives zero for a nonzero
dyadic evaluation.

The quadratic $[2/2]$ tests at anchors $8,10$ reproduce this distinction:
their dyadic valuations are $569,797$, while the real-error logarithms
are approximately $107.78,132.90$. A tiny mixed product therefore
coexists with failure of the original height margin. Exact rational
real-error enclosures use 24 terms and the decreasing-ratio tail bound.
A simultaneous method would have to control one common rational
quantity or pay the missing difference; this does not prohibit every
method using two completions.

## Dyadic branching survives, bounded jet compression does not

For $\epsilon_k=(-1)^{\operatorname{popcount}(k)}$, let
$G(R,z)=\sum_{k\ge0}\epsilon_kR^{k(k+1)/2}z^k$, with rational
$0<R<1$. Even/odd splitting gives

$$G(R,z)=G(R^4,z^2/R)-RzG(R^4,Rz^2).$$

At $B=2^b$ branches the base is $R^{B^2}$ and the arguments are
$z^B R^{Bj+B(1-B)/2}$ for $0\le j<B$. Set

$$F_j(w)=\sum_{k\ge0}\epsilon_k
R^{B^2k(k+1)/2+Bjk}w^k.$$

For every finite $J$, the $B(J+1)$ functions
$(w\,d/dw)^aF_j$, $0\le a\le J$, are independent over $\mathbb Q(w)$
modulo rational functions. To prove this, clear denominators of a putative
relation. After dividing its $n$th coefficient by
$R^{B^2n(n+1)/2}$, a shift $w^h$ of component $j$ contributes
$\epsilon_{n-h}$ times a polynomial in $n$, a nonzero rational
constant, and $R^{B(j-Bh)n}$. Distinct $(j,h)$ have distinct $j-Bh$.
The least exponent with nonzero polynomial dominates the others
exponentially, while $|\epsilon_{n-h}|=1$. It cannot cancel for all
large $n$. The derivative orders form a polynomial basis, so a
nontrivial proposed relation has at least one such polynomial.

The finite test checks 896 splitting coefficients and full ranks at
$B=2,4,8$, $J=0,1,2$, polynomial degree one, modulo $1000003$ at
$R=2/3$. The infinite assertion rests on the preceding coefficient
argument. It rules out bounded linear component/jet compression, not
the displayed branching identity, nonlinear identities or value
arithmetic. A branching repair still owes a paid growing approximation
and elimination estimate.

## Rational root guards and moving-term calibration

For a positive rational source $r/s$ in lowest terms, $s$ odd, multiplying
the trajectory by $s$ yields the integer map $T_s(u)=(3u+s)/2$ for odd
$u$ and $u/2$ otherwise. The parity-residue bijection is unchanged.
For $k$ steps, $a$ odd inputs and $1\le u\le2^k$,

$$T_s^k(u)\le3^a+s((3/2)^a-1)<(s+1)3^a.$$

The elementary census and shell calculation used by the author-recorded
L6000 input therefore give, on a distinct positive trajectory,
$\#\{r_t\le2^k\}\le(s+3)2^{39k/40}$ and
$\sum_t1/r_t\le K_s=(s+3)K/4$. This is an adaptation of that input,
with its standing unchanged. Multiplication gives
$r_t/(rA_t)\le\exp(sK_s/3)$, so the rational-source carry ceiling is

$$sZ_n\le(s+1)r\exp(sK_s/3).$$

For an integral image, $s\ell_Y$ is an integer with unchanged dyadic
valuation; every nonzero gain is bounded by this constant. This upper
bound does not automatically extend an integer-only lower supplier to
rational sources. For example $(1100)^\infty$ fixes $5/7$, with cycle
$5/7,11/7,20/7,10/7$. Its polynomial $7M-5$ has no positive integer
root but vanishes at the compatible positive rational source. The guards
differ. This cycle is not H1 and is not a counterexample to rational H1
exclusion.

The [moving-window Sigma inequality](../automatic_interpolation/moving_windows.md)
still lacks its term-count-uniform arithmetic loss. For the quadratic
word and $k=\lfloor\theta n\rfloor$, consecutive runs give
$N=F+gk$ and
$F=((1+\theta)^3-1)n^3/3+O(n^2)$. Writing $w=\log_2 3$, the
leading comparison under a hypothetical positive realization is

$$(1-\varepsilon w)((1+\theta)^3-1)
\le(1+\varepsilon)(w-1).$$

As $\varepsilon\to0$, its threshold is $\theta=w^{1/3}-1$. The
useful chain has order $n$ anchors and order $n^3$ letters; fixed-term
constants cannot be exchanged with this growing-term limit. This is
neither a proof nor a refutation of Sigma on an actual orbit.

The [evidence](evidence/_index.md) rechecks the exact reductions and
finite first tests. The remaining live whole-target estimate is (NS),
not a consequence of any of these failed shortcuts.
