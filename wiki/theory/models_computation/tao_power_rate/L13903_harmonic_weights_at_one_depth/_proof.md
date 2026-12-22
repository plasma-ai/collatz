---
name: theory/models_computation/tao_power_rate/L13903_harmonic_weights_at_one_depth/_proof
desc: |
  Retain the number of odd map steps in a ternary digit
  comparison. Use it to write the change in harmonic
  weights as a summable family of signed masses. Count
  their first arrivals and evaluate the total on each
  invariant set by moving a cutoff through the three branches.
tags: []
sources: []
created: 2026-12-15T21:30:36Z
updated: 2026-12-15T21:30:36Z
---

# theory/models_computation/tao_power_rate/L13903_harmonic_weights_at_one_depth/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13903_harmonic_weights_at_one_depth/_index|the statement]].
We first identify the invariant sets. We then obtain a
periodic approximation to the reciprocal weights which
keeps the three counts. Its errors are summable after
one step of the map. This gives both the total mass on
a basin and the variation estimate at first arrival.

## 1. Odd returns and invariant sets

On branch one, $3x+1=4(3Qx+1)$ and $Qx<x$. On branches
two and three, $3x+1$ has exactly two and one factors
of two, respectively. Thus any run of branch one ends
and the next step gives the ordinary odd return $Sx$
from the beginning of the run. This includes a run of
length zero. The return from one is one.

Consequently $Q$ and $S$ have the same basin of one.
A $Q$-invariant indicator is constant from $x$ through
$Sx$. Conversely an $S$-invariant indicator takes the
same value at $x$ and $Qx$, using $S(Qx)=Sx$ on branch
one. Extending by the odd part now identifies these
indicators with the $T$-invariant indicators, since $S$
takes an odd site to the next odd site under $T$.

Let $E$ be the extension of $C$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the natural density of $E$ is $\pi(E)$ for a probability
$\pi$ positive at each odd $z$ prime to three for which
$2^{k/128}T^kz$ has its minimum at $k=0$. If $C$ is
nonempty, take $w=Sx$ with $x\in C$. Then $w$ and
all subsequent shortcut sites are prime to three.
Take $z=T^k w$ at a minimum of $2^{k/128}T^kw$, which
exists since this quantity tends to infinity. The site
is odd since an even site gives an immediate decrease.
Restricting to the subsequent path shows that $z$ has
its own minimum at time zero. Thus $z\in E$ and
$\pi(E)>0$.

The even members of $E$ through $X$ are the doubles of
its members through $X/2$. Subtraction gives $p_C=\pi(E)$.
In particular the fraction for the basin of one is $\rho$,
and $\rho=1$ is equivalent to an empty complement by
applying positivity to that complement. We will use
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814, (3)]]
on $E$. In any fixed odd class modulo $2^{d+1}3^e$
with integers $d,e\ge0$, the fraction belonging to $C$
through $X$ tends to $p_C$ as $X\to\infty$.

## 2. One ternary digit with two totals retained

Take independent gaps $g_i$ with probabilities $2^{-g}$
at integers $g\ge1$. Write
$$
  L_j=\sum_{i=1}^j g_i,\qquad
  H_j=\sum_{i=1}^j\lceil g_i/2\rceil,\qquad
  Y_j=\sum_{i=1}^j 3^{i-1}2^{-L_i}.
$$
For ternary digits divide by powers of two by inversion
modulo powers of three. Count the units digit as the
first. We claim that in the joint law of
$$
                 (L_j,H_j,Y_j\bmod 3^{j+1})                    \tag{7}
$$
replacing just digit $j+1$ by a fresh uniform digit
costs $O_D(j^{-D})$ in $\ell^1$ for every $D>0$.
The estimate averages over the two totals with their
original weights.

For a probability vector $p$ on three digits put
$J(p)=3\sum_{a=0}^2(p_a-1/3)^2$. Write $J_h(n)$ for
the expectation of $J$ of the conditional distribution
of digit $h$ of $Y_n$ given
$(L_n,H_n,Y_n\bmod 3^{h-1})$. We have $0\le J\le2$.
For a primitive cube root $\omega$,
$J(p)=2|\sum_a p_a\omega^a|^2$ by expansion, so for
convolution modulo three $J(p*q)=J(p)J(q)/2$.
Digit permutations preserve $J$. Dropping conditioning
can only reduce its expectation by convexity.

Prepending an independent gap $g$ gives
$Y_{n+1}=2^{-g}(1+3Y_n)$ in this construction. Given
$g$, the two new totals determine the old ones, the
first $h$ digits recover the first $h-1$ old digits
and digit $h+1$ is a permutation of old digit $h$.
For a split after $r$ gaps we have
$$
              Y_n=Y_r+3^r2^{-L_r}Y'_{n-r}
$$
with the prime denoting an independent word. Condition
on the two totals of each block and on the first
$h-1$ and $h-1-r$ digits of the two summands before
scaling. These data determine the original conditioning
and the carry. The new digit is a sum modulo three of
independent digits up to a unit multiplier and a known
translation. The data from the two blocks are themselves
independent. Thus
$$
 \begin{aligned}
   J_{h+1}(n+1)&\le J_h(n),\\
   J_h(n)&\le\tfrac12 J_h(r)J_{h-r}(n-r)
                           &&(1\le r<\min(h,n)).
 \end{aligned}                                                  \tag{8}
$$

Write $\mathsf H$ for entropy in natural units. With
$N=\lceil L_r\log_3 2\rceil$, the entropy bound in
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, proof of (a), Step 1, part 2]]
for these gaps is
$$
 \mathbb E[N]\ln3-\mathsf H(Y_r\bmod 3^N\mid L_r)
                                                  \ll\ln(2r).
$$
Conditioning also on $H_r$ raises the left side by
at most $\mathsf H(H_r\mid L_r)$, since the extra
information is bounded by the entropy of this label.
As $H_r\le L_r$, the cost is at most
$\mathbb E\ln(1+L_r)\le\ln(1+2r)$.

Apply the entropy chain rule to the $N$ ternary digits
given the totals. The deficit is a sum over $h$ of
expected digit deficits
restricted to $N\ge h$. Each digit deficit satisfies
$\ln3-\mathsf H(p)\ge J(p)/6$, by expanding $u\ln u$
about $1/3$ with second derivative at least one on
$(0,1]$ and using continuity at zero.

Take $r=10v$. The event $N<12v$ has probability at
most
$$
        \left(e^{12s\log_2 3}
                        (\mathbb E e^{-s g_1})^{10}\right)^v
$$
for any $s>0$ by the exponential moment bound. The
base is one at zero and has negative derivative there
since $12\log_2 3<20$. Fix a small positive $s$.
With $J\le2$ on the missing digits this gives
$$
                \sum_{11v<h\le12v}J_h(10v)\ll\ln(2v).
$$
Set $I_h=J_h(h-1)$ for $h\ge2$. By (8) this sequence
is nonincreasing, and for $v\ge2$,
$$
 I_{12v}\le\frac1v\sum_{11v<h\le12v}I_h
       \le\frac{I_v}{2v}\sum_{11v<h\le12v}J_h(10v)
       \ll\frac{\ln(2v)}v I_v.
$$
For fixed $k$ and large $h$ start at $\lfloor h/12^k\rfloor$
and iterate $k$ times. Monotonicity gives
$I_h\ll_k(\ln(2h)/h)^k$. The distance in (7) is the
mean conditional $\ell^1$ distance to the uniform
digit, at most $\sqrt{I_{j+1}}$ by Cauchy–Schwarz.
Choosing $k>2D$ proves the claim.

## 3. The three counts in the periodic approximation

Work modulo $3^a$, starting uniformly. Independently
at each step choose one of the three affine formulas
of $Q$ with probabilities $p=(1/4,1/4,1/2)$, ignoring
the binary conditions. Add $e_b$ to the count for
a choice of branch $b$. For $0\le i\le a$ let the
measure $K_i^*(y)$ on triples be $3^a$ times the
joint law at endpoint $y$ after $i$ steps. Write
$K_i(y)$ for its total mass. Then $K_0^*(y)=\delta_0$
and
$$
 \begin{aligned}
 K_{i+1}^*(y)
   &=\tfrac14\delta_{e_1}*K_i^*(4y+1)\\
   &\quad+\sum_{\substack{b=1,2\\2^b y\equiv1\bmod3}}
       3\cdot2^{-b}\delta_{e_{4-b}}*
                      K_i^*((2^b y-1)/3).                     \tag{9}
 \end{aligned}
$$
Indeed the first map is invertible. The other maps
have three inverse images in the allowed class and
none elsewhere. The three agree modulo $3^{a-1}$.
Inductively $K_i^*$ has period $3^i$, so when $i<a$
the three densities agree. This proves (9) and the
next period, with no dependence on $a$ once it is
large enough. The scalar $K_i$ has mean one over its
period since the joint law has mass one. The first
term alone and the fact that at most one $b$ is
allowed give
$$
                         4^{-i}\le K_i\le(7/4)^i .             \tag{10}
$$

For $i\ge1$ set
$$
  \Delta_i(y)=K_i^*(y)-M*K_{i-1}^*(y),\qquad
  \epsilon_i=3^{-i}\sum_{y\bmod3^i}\|\Delta_i(y)\|_1 .
$$
We show
$$
                 \epsilon_i\ll_D i^{-D}\qquad(D>0).            \tag{11}
$$
Take $a=i$. After the first choice the endpoint has
uniform lifts of its digit modulo three even given its
mark. This follows from the inverse counts above.
Keep the mark. Compare using this endpoint and taking
a new independent uniform endpoint for the remaining
$i-1$ steps. Add the retained first mark to the total
counts, then forget it as a separate mark. The distance
between the two joint laws of endpoint and total counts
is $\epsilon_i$, since the second choice gives density
$M*K_{i-1}^*$. It suffices to compare any fixed initial
digit with a uniform digit, both with uniform lifts,
during these remaining steps.

Group each run of $\ell\ge0$ first branches with
the next branch of exponent $b=1,2$ if present.
Since a first branch divides $3x+1$ by four in the
identity of Section 1, the group acts by
$x\mapsto(3x+1)/2^g$ with $g=2\ell+b$. Its probability
is $2^{-g}$ and it takes $\lceil g/2\rceil$ steps.
Let $j$ be the number of complete groups and $u$ the
length of the final run of first branches. Read the
complete gaps backwards. For this $j,u$ the words
have the independent gap law of Section 2 weighted by
$$
                      [H_j=i-1-u]4^{-u}.
$$
Here brackets denote indicators and all gap sums at
$j=0$ are zero. There is no division by the probability
of the constraint.
Before the terminal run the endpoint from $x$ is
$$
                      Y_j+3^j2^{-L_j}x
$$
by composing the groups. The counts for all $i-1$
steps are
$$
           (i-1-j,\ j-(2H_j-L_j),\ 2H_j-L_j).
$$
Indeed each odd gap contributes one to $2H_j-L_j$
and ends in branch three.

Conditional on the gap word and the initial digit,
the endpoint above has uniform higher digits beyond
$j+1$, by the uniform lifts of $x$. The initial digit
adds $2^{-L_j}x\bmod 3$ to digit $j+1$ of $Y_j$,
leaving the first $j$ digits unchanged. Average over
gap words, retaining the two totals and the first
$j+1$ digits of $Y_j$. Replacing the last retained
digit of $Y_j$ by a uniform one makes the two
laws agree, keeping the totals and hence all counts.
For $j\ge1$ the error for each law is $O_D(j^{-D})$
by (7). The weight is bounded by one and depends
only on a retained total for given $j,u$. The final
run acts by an affine bijection and preserves the
comparison.

The number $j$ counts choices other than branch one,
so it is binomial with parameters $i-1,3/4$. The mass
with $j<i/3$ is at most
$2^{i/3}\mathbb E[2^{-j}]=2^{i/3}(5/8)^{i-1}$.
On the rest sum the errors over at most $i^2$ pairs
$j,u$ and use (7) with a larger exponent. This proves
(11), allowing a larger constant for bounded $i$.

## 4. Summable errors and their mass on an invariant set

Return to positive odd sites. In (9) the displayed
arguments are precisely the ordinary inverse sites
of $y$. Indeed $4y+1$ belongs to branch one. An
integral $(2^b y-1)/3$ is positive and odd, and
$3x+1=2^b y$ puts it in branch $4-b$. This also shows
that each site has finitely many inverse images at
each finite depth.

Let $P_*$ push masses by $Q$ adding the count of the
branch used. For measures $f(x)$ on triples,
$$
        (P_* f)(y)=\sum_{Qx=y}\delta_{N_1(x)}* f(x).
$$
It commutes with convolution by a fixed measure on
triples. Write $h(y)=1/y$ and set
$$
 \begin{aligned}
   B_0^*(y)&=h(y)\delta_0,\\
   B_i^*(y)&=[y>3^{i-1}]h(y)\Delta_i(y) &&(i\ge1),\\
   \sigma_i^*&=P_*B_i^*-B_{i+1}^*-[i=0]M*B_0^* &&(i\ge0).
 \end{aligned}                                                  \tag{12}
$$
Denote their total masses at each site by $B_i(y)$
and $\sigma_i(y)$. We claim for every $D>0$,
$$
   \sup_{X\ge1}\sum_{X\le y<2X}\|B_i^*(y)\|_1
         +\sum_y\|\sigma_i^*(y)\|_1\ll_D(1+i)^{-D}.             \tag{13}
$$

For $B_i^*$ with $i\ge1$, a nonzero contribution needs
$3^i<6X$. Successive odd sites run through all residues
in one period of $3^i$ sites. Covering the interval by
whole periods costs $O((X+3^i)\epsilon_i/X)$ by (11).
For $i=0$ the reciprocal sum on the interval is bounded.

Take $i\ge1$. At $y\le3^i$ the term $B_{i+1}^*(y)$
vanishes. Every contributing inverse site lies in
$(3^{i-1},4\cdot3^i+1]$, covered by a bounded number
of the intervals just used. At $y>3^i$ all inverse
sites exceed $3^{i-1}$. The reciprocals at the inverse
sites satisfy
$$
   \frac1{4y+1}=\frac1{4y}+O(y^{-2}),\qquad
   \frac3{2^b y-1}=\frac{3\cdot2^{-b}}y+O(y^{-2}).
$$
The main terms in $P_* B_i^*$ therefore give exactly
$B_{i+1}^*$, since (9) applies to $\Delta_i$ by
linearity and commutation with convolution by $M$.
The remaining norm at $y$ is $O((7/4)^i/y^2)$ by
(10), since each positive measure has norm equal to
its mass. Summation gives $O((7/12)^i)$. For $i=0$
and $y>1$ the main terms give $h(y)K_1^*(y)$, canceled
by $B_1^*+M*B_0^*$ there. The remaining bound is
$O(y^{-2})$ and the site one contributes finitely.
This proves (13).

On forgetting the counts,
$$
 U(y)=\sum_{i\ge0}B_i(y)=h(y)K_{\lceil\log_3 y\rceil}(y),
 \qquad PU-U=\sum_{i\ge0}\sigma_i .                            \tag{14}
$$
The first identity telescopes at the strict cutoff in
(12). The second follows by summing (12) at each site,
where the sums are finite, and its right side converges
absolutely in $\ell^1$ by (13). By (10), $U$ is positive
and tends to zero.

For invariant $C$, sum $PU-U$ on $C$ through $X$.
Reindexing the first term gives the finite sum
$$
             \sum_{x\in C} U(x)([Qx\le X]-[x\le X]).
$$
In order of branches, the contributing intervals with
their signs are
$$
 \begin{array}{c|c}
 {+} & X<x\le4X+1\\
 {+} & X<x\le(4X-1)/3\\
 {-} & (2X-1)/3<x\le X .
 \end{array}
$$
For fixed $J$ and sufficiently large $X$, replace $U(x)$
by $K_J(x)/x$ there. The difference is the sum of the
$B_i(x)$ with $i>J$, so (13) bounds the total error by
$O_D(\sum_{i>J}i^{-D})$ for $D>1$.

For each branch, split into classes modulo $8\cdot3^J$.
Section 1 gives density $p_C/(8\cdot3^J)$ among all
integers for $C$ in each odd class. Each odd class
modulo eight meets each ternary class once per period
since the moduli are coprime. Thus the
partial sums of $[x\in C]K_J(x)$ restricted to each
branch through $X$ are $p_C X/8+o(X)$ for each of
the first two and $p_C X/4+o(X)$ for the third.
For partial sums $dX+o(X)$, summation by parts against
$1/x$ on $(\alpha X,\beta X]$ gives
$d\ln(\beta/\alpha)+o(1)$ for fixed $0<\alpha<\beta$.
Bounded changes to the endpoints cost $o(1)$ here
with $J$ fixed. Send $X$ to infinity and then $J$ to
infinity. The mass on $C$ is
$$
       p_C\left(\frac{\ln4}8+\frac{\ln(4/3)}8
                   -\frac{\ln(3/2)}4\right)=\frac{3c}4p_C .
$$
This proves (1).

## 5. First arrivals

Iterating (12) gives
$$
 \begin{aligned}
 P_*^n B_0^*={}&\sum_{i=0}^n M^{*(n-i)}*B_i^*\\
           &+\sum_{i+j<n} M^{*(n-1-i-j)}*P_*^j\sigma_i^* .
 \end{aligned}                                                  \tag{15}
$$
Here all indices are nonnegative and $M^{*0}=\delta_0$.
The identity is immediate at zero. Applying $P_*$ to
the first sum and using (12) gives the next first
sum and the terms $j=0$ of the next second sum. The
old second sum supplies $j\ge1$.

For a fixed cycle $\Gamma$ write $t_\Gamma(x)$ for
its first entrance time, infinite on a miss, and
$C$ for its basin. Forget the counts in (15) and
sum over $\Gamma$. The left side is the cumulative
weight through depth $n$ since a visit persists.
Each term of the second sum has mass
$\sum_{t_\Gamma(x)\le j}\sigma_i(x)$ on $\Gamma$.
Taking the difference with depth $n-1$ gives, for
$n\ge1$,
$$
 W_n(C)=\sum_{y\in\Gamma} B_n(y)
       +\sum_{i<n}\ \sum_{t_\Gamma(x)\le n-1-i}\sigma_i(x).
$$
The first term is eventually zero on the finite
cycle. Each pair $i,x$ with $x\in C$ enters the
second term once and remains. Its total contribution
to variation is at most $|\sigma_i(x)|$, summable
by (13). The initial depth is finite. Passing to the
limit gives the mass of (14) on $C$, proving (2).
At one the limit is $A>0$ by Section 1. The same
section proves the equivalence for $A=3c/4$.

For the count law at one let
$A_n=(P_*^n B_0^*)(1)$, and take all negative indices
as zero. The first sum of (15) at one is $M^{*n}$,
so for $n\ge1$,
$$
      A_n-M*A_{n-1}
           =\sum_{i+j=n-1}(P_*^j\sigma_i^*)(1).
$$
At depth zero the left side is $\delta_0$. The
loop at one uses branch two, so
$V_n=A_n-\delta_{e_2}*A_{n-1}$. Removing the loop
commutes with subtraction of the previous term
convolved with $M$. Thus $D_0=V_0=\delta_0$ and for
$n\ge1$,
$$
 \begin{aligned}
 D_n&=V_n-M*V_{n-1}\\
    &=-[n=1]\delta_{e_2}
       +\sum_{i+j=n-1}\ \sum_{t(x)=j}
                    \sigma_i^*(x)*\delta_{N_j(x)} .             \tag{16}
 \end{aligned}
$$
Indeed for $j\ge1$ the paths already present at one
at $j-1$ are exactly those canceled by the loop.
At $j=0$ the site one is a first arrival, and at
$n=1$ the depth zero term of the preceding difference
supplies the displayed correction. As a check,
$Q^{-1}(1)=\{1,5\}$, giving
$D_1=\delta_{e_1}/5-M$ directly and also from (12)
and (16).

Each $i,x$ in (16) contributes at only one depth.
Translation of counts preserves norm, so (13) gives
$\sum_{n\ge0}\|D_n\|_1<\infty$. If $d_n$ is the
total mass of $D_n$, then $\sum_{j=0}^n d_j=W_n$,
hence $\sum_{j\ge0}d_j=A$.

Unroll (16) to get
$V_n=\sum_{j=0}^n M^{*(n-j)}*D_j$. For a fixed triple
$v$ with $\sum_b v_b=j$, the ratio of the mass of
$M^{*(n-j)}*\delta_v$ to that of $M^{*n}$ at $w$ of
total $n$ is
$$
                   \frac{\prod_b(w_b)_{v_b}}
                        {(n)_j\prod_b p_b^{v_b}},
$$
where $(a)_k=a(a-1)\cdots(a-k+1)$, with $(a)_0=1$.
This follows from the multinomial coefficients and
is zero if any $w_b<v_b$. It is bounded for fixed
$v$ as $n\to\infty$. Under $M^{*n}$, $w_b/n$ has
mean $p_b$ and variance $p_b(1-p_b)/n$, so the
ratio tends to one in probability. By boundedness
the mean absolute difference from one tends to zero.
This is convergence in $\ell^1$ of the difference
of the two measures.

Each $D_j$ is supported on triples of total $j$.
For finitely many $j$ apply this argument to each
triple, replacing $M^{*(n-j)}*D_j$ by $d_j M^{*n}$.
The error from all $j>J$, including those beyond
$n$, is at most $2\sum_{j>J}\|D_j\|_1$. Let $J$
increase after passing to the limit in $n$. This
finishes (3).

## 6. Ordinary locations

For $n>0$ a first arrival at one has last departure
five. The inverse $y\mapsto4y+1$ of branch one
iterated from one gives a start at every depth,
so $W_n>0$ for all $n$. Let the terminal run of
branch one have length $u\ge1$. It starts at
$(4^{u+1}-1)/3$, whose ordinary odd return to one
has gap $2u+2$. Every preceding complete group of
Section 3 takes its start $z$ to its next ordinary
odd site by $(3z+1)/2^g$. The exponent is exact
since the resulting site is odd. No earlier such
return reaches one by the first arrival condition.

For a complete group its contribution to $r(v)$
is $2^g/3$. In the terminal run the ordinary factor
$2^{2u+2}/3$ is $4/3$ times the contribution $4^u$.
Multiplying the odd return identities through the
first one gives the equality in (4). The odd
departures are all greater than one and distinct,
since a repetition would preclude a later first
arrival. By
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
the product of $1+1/(3z)$ over these departures,
excluding the endpoint, is less than $29/20$.
It exceeds one since it includes $x$. This gives
the strict bounds in (4), using $(4/3)(20/29)=80/87$.

Under $M^{*n}$, $\ln r$ is a sum of independent
increments of mean
$$
       \mu=\tfrac14\ln4+\tfrac14\ln(4/3)
                    +\tfrac12\ln(2/3)=3c/2
$$
and variance $s^2=\operatorname{Var}_M(\ln r)>0$
per increment. For completeness, center these
increments and replace them one at a time by
independent centered Gaussians of the same variance.
Test their sum divided by $\sqrt n$ against a smooth
bounded function with bounded first three derivatives.
Conditioning on the other increments and expanding
to second order, the constant, linear and quadratic
terms agree in expectation. The error per replacement
is $O(n^{-3/2})$ by the finite third absolute moments.
The full Gaussian sum after scaling has law
$\mathcal N(0,s^2)$ by completing the square in the
density convolution. The total error tends to zero.
Smooth upper and lower approximations to each half-line
indicator, differing only in an arbitrarily small
interval about the endpoint, give convergence in law
since this Gaussian has no atoms.

By (2) and (3) the count distribution $V_n/W_n$ differs
from $M^{*n}$ by $o(1)$ in $\ell^1$. The same limit
therefore holds for $(\ln r(v)-\mu n)/\sqrt n$ at
depth $n$. By (4) replacing $\ln r(v)$ by $\ln x$
changes this variable by $O(1/\sqrt n)$ uniformly.
Continuity of the limiting distribution gives (5).

## 7. Three variables

The degree $n$ part $F_n$ has nonnegative coefficients
of sum $W_n$. These sums are bounded by (2), so the
series for $F$ converges absolutely in the open unit
polydisk. Write $G_n(z)=\sum_v D_n(v)z^v$. With
$F_{-1}=0$, (16) gives
$$
              G_n=F_n-m F_{n-1},\qquad
              (1-m)F=\sum_{n\ge0}G_n .
$$
The coefficient absolute sum is $\sum_n\|D_n\|_1$,
finite by Section 5. At $(1,1,1)$ the series for the
product thus takes the value $\sum_n d_n=A$. If
$m(z)=1$ in the closed unit polydisk then every
$\operatorname{Re}z_b=1$ by positivity of all three
weights, so all coordinates equal one.

At unit phases not all equal we have $|m(z)|<1$ by
strictness in the triangle inequality. Iterating the
polynomial identity and summing absolute values gives
$$
      \sum_{n\ge0}|F_n(z)|
          \le\frac{\sum_{j\ge0}\|D_j\|_1}{1-|m(z)|}.
$$
This proves (6). When all phases agree the absolute
value of each $F_n$ is $W_n\to A>0$, so the restriction
on phases is necessary.
