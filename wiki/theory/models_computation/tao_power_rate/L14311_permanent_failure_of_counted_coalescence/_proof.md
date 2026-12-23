---
name: theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof
desc: |
  Estimate the surviving mass on fair low bits and retain
  a large count gap at the cut. Two bounded visits rule out
  later agreement. Separated scales give the component law.
tags: []
sources: []
created: 2026-12-23T00:50:37Z
updated: 2026-12-23T00:50:37Z
---

# theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]].
Constants may depend on the fixed $a,I$. We first compute a
finite-time tail with fair bits. To pass to permanent failure
we compare tests of the whole future on integer intervals.

## 1. Fair bits and the absolute count difference

Use two paths indexed by $1,2$, with initial sites $v,u$ and
adjusted counts
$$
        p_1(j)=a+J_j(v),\qquad p_2(j)=J_j(u).
$$
Write $X_1(j),X_2(j)$ for their sites and $D_j=p_1(j)-p_2(j)$.
Replacing $u$ by $u+2^j h$ preserves both parity words through
$j$ steps. Before date $j$ the differences are even, multiplying
at each step by $1/2$ or $3/2$. At date $j$ the changes in sites
are $3^{p_i(j)}h$. Thus the equality of sites at a count tie
does not depend on the lift. Since both equalities persist,
$\tau>j$ is determined by the low $j$ bits.

Let $A$ index the larger adjusted count, taking $A=1$ at a tie,
and put $B=3-A$. With $g_j=|D_j|$ write
$$
 I_j=X_A(j)-3^{g_j}X_B(j),\qquad
 \Gamma_j=\sqrt{|I_j|/(1+3^{g_j})}.
$$
The intercept is integral and unchanged by the lift above.
Conditional on the first $j$ fair bits, the next $l$ bits of
$X_B(j)$ are uniform since its slope in the remaining quotient
is odd. Thus on $\tau>j$ the remaining failure probability for
$l$ steps is exactly the one in L14135 for parameters $g_j,I_j$.
The two updated counts share an irrelevant additive constant.

Each next parity is individually fair given the exposed bits.
Therefore $D_j$ is a martingale with increments in $\{-1,0,1\}$
and is zero from $\tau$ onward. Write $p_m=\Pr_{\rm fair}(\tau>m)$.
By L14135, $p_m\ll(1+m)^{-1/2}$. Orthogonality of the increments
and the Cauchy-Schwarz inequality give
$$
 \mathbb E D_m^2\le a^2+\sum_{j<m}p_j\ll\sqrt{1+m},\qquad
 \mathbb E|D_m|\le\sqrt{p_m\mathbb E D_m^2}\ll1.                \tag{4}
$$
Away from zero the conditional mean increment of $|D_j|$ is
zero since a step cannot cross zero. At zero it is the probability
of leaving the tie. This gives the convergent series in (1).
It is positive if $a>0$. If $a=0$ and $I\ne0$, while the parities
agree the site difference is multiplied by $1/2$ or $3/2$.
It becomes odd at date $\nu_2(I)$ and the next step breaks the tie.

We also use $\sup_j\mathbb E\Gamma_j<\infty$. To see this, write
$X_i(j)=3^{p_i(j)}2^{-j}u+U_i(j)$, with $U_1(0)=I$, $U_2(0)=0$.
For parity $e$ the offset updates to $(3^e U_i(j)+e)/2$.
The conditional expectation of its square root in absolute value
is bounded by
$$
 \frac{1+\sqrt3}{2\sqrt2}\sqrt{|U_i(j)|}+\frac1{\sqrt2}.
$$
The coefficient is less than one, and $\Gamma_j$ is at most
$\sqrt{|U_1(j)|}+\sqrt{|U_2(j)|}$.

## 2. The leading constant on fair bits

Fix $0<\eta<1/2$ and cut at $j=\lfloor\eta m\rfloor$.
Removing $\Gamma_j>m^3$ costs $O(m^{-3})$. On survivors with
$g_j\le H\sqrt m$ for fixed $H$, the normalized log intercept
$\ln(2+\Gamma_j^2)$ is $O(\log m)$ after this removal.
The moving-offset limit of L14135 gives conditional probability
$$
           \operatorname{erf}(g_j/\sqrt{m-j})+o(1)
$$
of surviving the remaining $m-j$ steps. Uniformity follows by
taking a convergent subsequence of $g_j/\sqrt{m-j}$ in any
purported exceptional sequence. The error multiplies
$p_j=O_\eta(m^{-1/2})$. By (4) the discarded range $g_j>H\sqrt m$
costs $O(\sqrt\eta/(H^2\sqrt m))$ for both the true probability
and the bounded error function, for large $m$ at fixed $\eta$.
The error function is zero on paths already fused. Sending $H$
to infinity after taking upper limits gives
$$
 p_m=\mathbb E\operatorname{erf}(g_j/\sqrt{m-j})
                +o_\eta(m^{-1/2}).
$$
For $z\ge0$, $|\operatorname{erf}(z)-2z/\sqrt\pi|\ll z^2$
by integration near zero and the trivial bound above one.
The replacement costs $O(\sqrt m\,\mathbb E D_j^2/(m-j))=
O(\sqrt\eta)$ after multiplying by $\sqrt m$. Thus
$$
 \limsup_{m\to\infty}
 \left|\sqrt m\,p_m-\frac{2L_{a,I}}{\sqrt{\pi(1-\eta)}}\right|
          \ll\sqrt\eta .
$$
Let $\eta\downarrow0$ to obtain (1).

## 3. The final cut on an integer octave

Write $\mathcal I_w=[2^w,2^{w+1})$ for real $w\to\infty$.
Take $u$ uniform on its integers, let $b=\lfloor w\rfloor$ and put
$$
 n=\left\lfloor\frac{b-b^{0.90}}{\gamma}\right\rfloor,\qquad
 r=\lfloor b^{0.84}\rfloor .
$$
Generate $n$ fair steps from the initial pair. Let $G$ require
$|p_i(j)-p_i(0)-j/2|\le b^{0.54}$ on both paths and
$\Gamma_j\le b^{10}$ for all $0\le j\le n$. The marginal parities
are independent fair bits on each path. The binomial tail bound,
the expectation bound on $\Gamma_j$ and a union bound give
$\Pr_{\rm fair}(G^c)\ll b\exp(-c b^{0.08})+b^{-9}$ for some $c>0$.

We use **Running a pair to the cutoff**, `pair_law_cutoff`
in `paper/parts/p02_two_starts/pair_law.tex`. Its initial
conditions $|w-b|\le C\sqrt b$, $0\le a\le2b^{0.51}$,
$|I|\le K^2(1+3^a)$ hold for fixed large enough $C,K$.
On $G$ retain the counts and orientation at $n$, put
$$
 W=w-n+\theta\min_i p_i(n)=b^{0.90}+O(b^{0.54}),\qquad g=g_n,
$$
and choose $Y$ uniform among the integers of $\mathcal I_W$.
Restart with sites $Y$ on path $B$ and $3^gY+I_n$ on path $A$,
both positive for large $b$. The lemma gives for every test
$0\le H\le1$ of the sites, adjusted counts and future from
date $n+r$ onward
$$
 \mathbb E_{\rm original}H
    =\mathbb E_{\rm fair}\big[\mathbf1_G
          \mathbb E_Y H_{\rm restarted}\big]+O(b^{-0.68}).     \tag{5}
$$
This concerns unconditional means. We can test permanent failure
by checking for agreement at all dates from $n+r$ onward.
Any earlier agreement persists. We can also multiply this test
by component indicators since $C(Tx)=C(x)$.

On $\tau\le n$ in the generated experiment, $g=I_n=0$ and
the restarted test for permanent failure vanishes. We claim
that the generated histories in
$$
          E=G\cap\{b^{0.48}\le g_n\le b^{0.53}\}
$$
have probability $p_n+o(b^{-1/2})$. For the upper cutoff use
the two marginal binomial tails, which cost
$O(\exp(-c' b^{0.06}))$ for some $c'>0$. For the lower cutoff
put $l=\lfloor b^{0.99}\rfloor$. By (1)
$p_n-p_{n+l}=o(b^{-1/2})$. On $\tau>n$, $G$ and $g_n<b^{0.48}$,
L14135 bounds the probability of surviving $l$ further fair steps by
$$
 O\left(\frac{1+b^{0.48}+\sqrt{\log b}}{\sqrt l}\right)=o(1).
$$
Thus the probability of these histories is at most
$(p_n-p_{n+l})/(1-o(1))=o(b^{-1/2})$. This proves the claim.

## 4. Why the remaining pairs fail permanently

Fix any history in $E$. In the restart replace $3^gY+I_n$
by $3^gY+R$ with $R$ uniform on $0,\ldots,3^g-1$ independently
of $Y$. To justify this replacement let $l=\lfloor W/3\rfloor$.
For each $R$ the low $l$ bits of $3^gY+R$ are uniform up to
total variation $O(2^{l-W})$ since $3^g$ is odd. The shift
$I_n-R$ satisfies
$$
    \log_2(2+|I_n-R|)=O(b^{0.54})
$$
by $\Gamma_n\le b^{10}$ and the upper bound on $g$.
For a nonzero shift apply L14135 with initial count offset zero.
The two versions of path $A$ agree in site and count after $l$
steps except with probability
$$
                 O(2^{l-W}+b^{0.27}/\sqrt l)=o(1).
$$
For zero shift they agree identically. This comparison suffices
for both tests in (5), which can be read from any date at least
$n+\max(r,l)$. The error is uniform in the retained history.

We now have two sites with the joint law of
$$
             \lfloor2^W Z\rfloor,\qquad
             \lfloor2^W3^g Z\rfloor                             \tag{6}
$$
up to total variation $O(2^{-W})$, for $Z$ uniform by length
on $[1,2)$. In each full unit cell for $2^W Z$ the first integer
is fixed and the second fills a block of length $3^g$ uniformly.
Only the two boundary cells can differ.

We use the bounded visit estimate `pair_law_visit` in the proof
of **Continuation on the integers** in `pair_law.tex`. For each
fixed $0<\zeta<1/2$ a uniform integer $x$ in $\mathcal I_h$ at
any sufficiently large real height $h$ admits a visit with
$$
      T^t x\le H_\zeta,\qquad
      t=h/\gamma+O_\zeta(\sqrt h),\qquad
      J_t(x)=t/2+O_\zeta(\sqrt h)
$$
with probability at least $1-\zeta$. The two marginals in (6)
are uniform up to $O(2^{-W})$ on the integer octaves at heights
$W$ and $W+\theta g$. A union bound therefore gives both visits
with probability at least $1-2\zeta-o(1)$.

Let $t_A,t_B$ be their dates after restarting, $j_A,j_B$ the
odd counts since the restart and $z_A,z_B$ the bounded sites.
As both heights are $O(b^{0.90})$,
$$
 \begin{aligned}
 \Delta=t_A-t_B&=\theta g/\gamma+O_\zeta(b^{0.45}),\\
 g+j_A-j_B&=g+\Delta/2+O_\zeta(b^{0.45})
            =\Delta/\theta+O_\zeta(b^{0.45}).
 \end{aligned}                                                 \tag{7}
$$
In particular $\Delta\to\infty$ and $b^{0.45}=o(\Delta)$.
Suppose the two paths agree in site and adjusted count at any
common date. By persistence they also do so after both visits.

* If the common tail never repeats, the time difference to a
  common site from $z_A,z_B$ is fixed. Indeed from one meeting
  the path to any later shared site advances by the same number
  of steps on both sides, by absence of repetitions. This
  difference must equal $\Delta$ in the order $B$ minus $A$.
  Only finitely many pairs of bounded sites are available, so
  such differences are bounded.
* If the common tail reaches a cycle of odd fraction $p$, then
  $J_s(z_i)=ps+O_\zeta(1)$ for $i=A,B$ by deleting the finite
  initial paths and complete laps. At a late common date $t$
  after restarting, equality of counts gives
  $g+j_A-j_B=J_{t-t_B}(z_B)-J_{t-t_A}(z_A)=p\Delta+O_\zeta(1)$.
  For a positive lap of length $P$ with $K$ odd departures,
  $2^P=3^K\prod_{x\ {\rm odd}}(1+1/(3x))>3^K$. Thus $p<1/\theta$.
  Only finitely many cycles are reachable from the bounded sites,
  so these fractions stay a positive distance below $1/\theta$.

Both alternatives contradict (7) for all large $b$ at fixed
$\zeta$. This proves the lower probability $1-2\zeta-o(1)$ of
permanent failure on each retained history, also for the original
restart by the comparison above. Letting $\zeta$ decrease gives
$1-o(1)$ uniformly. Since the retained mass is
$p_n+o(b^{-1/2})$, (5) gives
$$
 \Pr_{\rm original}(\tau=\infty)
       =p_n+o(b^{-1/2})\sim2L_{a,I}\sqrt{\gamma/(\pi b)} .      \tag{8}
$$
The same argument permits dropping the permanent failure
indicator on $E$ in the generated expectation even after
multiplication by component indicators, at cost $o(b^{-1/2})$.

## 5. The two component labels

Here and in the progression argument assume the finite-place
rational Subspace Theorem. L13778 (a) gives a limiting probability
in total variation for the minimizing site of the tilted orbit.
Mapping that site to its component gives $\mu$, since it is on
the original path. Subtraction at the two endpoints gives the
same limiting law on each real octave as its height grows.

For any two fixed sets of components apply **Separated scales**,
`lem_separated_scales` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`, to (6).
In `shifts_and_residues_real` use the interval $[1,2]$, zero
translations, the empty target set and two indicators of the
specified sets of components, centered by their $\mu$-masses.
The lemma gives an $o(1)$ mean for their product because
$$
          g/\sqrt W\to\infty,\qquad g\le2W^{0.6}.
$$
Indeed $W\sim b^{0.90}$ and $b^{0.48}\le g\le b^{0.53}$.
The error is uniform for the histories in $E$, including either
ordering of the two paths. The two marginal means tend to the
corresponding masses, so the uncentered product has mean equal
to the product of these masses plus $o(1)$.

The errors here and in the replacement giving (6) multiply the
mass of $E$, which is $O(b^{-1/2})$. Thus for fixed components
$A_1,A_2$, using the original order $u,v$, we have
$$
 \Pr(\tau=\infty,\ C(u)=A_1,\ C(v)=A_2)
    = p_n\mu(A_1)\mu(A_2)+o(b^{-1/2}).                          \tag{9}
$$
Dividing by (8) gives pointwise convergence to a probability
on a countable product. It is convergence in total variation
since a finite set of pairs can carry arbitrarily close to all
the limiting mass.

## 6. Through a general endpoint and on progressions

Let $B_0=\log_2 X$. Use the intervals
$(X/2^{j+1},X/2^j]$ for $0\le j\le\lceil2\log_2 B_0\rceil$.
Rounding the endpoints to the other half-open convention changes
at most two integers per interval. The remaining proportion is
$O(B_0^{-2})$ and the excluded initial integers with $v\le0$
are bounded in number. All retained integer log heights are
$B_0-O(\log B_0)$, and the proofs of (8) and (9) are uniform
for real $w$ with $b=\lfloor w\rfloor$. Summing gives (2)
and (3) through $X$.

Fix $0<\epsilon<1$ and the allowed odd primes. For either the
unrestricted sample through $X$ or the one restricted to a given
class modulo $q\le X^{1-\epsilon}$, expose the first
$j=\lfloor\eta B_0\rfloor$ low bits with $0<\eta<\epsilon/4$.
Their law is uniform up to total variation $O(q2^j/X)$ because
$q$ is odd. This error is exponentially small in $B_0$.
The marginal fair bit laws also allow us to discard
$|p_i(j)-p_i(0)-j/2|>B_0^{0.7}$ at exponentially small cost in
$B_0^{0.4}$. On a class with $\tau\le j$ both failure tests are
zero. The surviving classes have fair mass
$p_j=O_\eta(B_0^{-1/2})$.

Fix a remaining class modulo $2^j$. Put $m=\min_i p_i(j)$
and $g=|D_j|=O(B_0^{0.7})$. In the unrestricted sample the
original $u$ ranges over an interval with spacing $2^j$.
The current site of smaller adjusted count, denoted by $y$,
therefore ranges with spacing $3^m$ by the lift calculation in
Section 1. The other site is $3^g y+I_j$. Let $\mathcal J$ be
the interval of all consecutive integers between the extreme
values of $y$ inclusive. Both forms are positive throughout
by monotonicity. The sample on the fixed binary class is
uniform on one residue modulo $3^m$ in $\mathcal J$. Imposing
the original progression gives one residue modulo $q3^m$ there,
since the quotient of $u$ by $2^j$ has one residue modulo $q$.
The interval $\mathcal J$ is common to both comparisons.

Write $W'=\log_2|\mathcal J|=B_0-j+\theta m+o(1)$. The error
is uniform since the unrestricted low class has
$X/2^j+O_{a,I}(1)$ members. Thus
$$
 W'-\log_2(q3^m)\ge(\epsilon-\eta)B_0-o(1),\qquad
 \log_2(3^g)=o(W').
$$
Both moduli have fixed odd prime support on adjoining three
and are at most $|\mathcal J|^\beta$ for some fixed $\beta<1$.
Use L14125 for the two positive forms $y,3^g y+I_j$ and each
of these moduli, comparing to the same unrestricted interval
$\mathcal J$. L14125 allows arbitrary integral shifts, including
$I_j$, uniformly for the common log-slope bound
$\theta g=O((W')^{0.7})$. Use $N=W'$, $\nu=\gamma$ and
margin parameter $1$ in that result. Take a common further delay at least
$\log_2(q3^m)/\gamma+W'$. The two joint laws of counts and
endpoints at that delay differ by $o(1)$ in total variation,
uniformly over the retained classes. The prefix counts are fixed
here. Persistence makes the permanent failure test a function
of these delayed data, and the components are also determined
by the endpoints.

The resulting error for either test is $o(1)p_j+o(B_0^{-1/2})
=o(B_0^{-1/2})$. This proves the relative asymptotic on each
progression. Division by the failure probability and the same
finite truncation of the component space prove (3) uniformly.
