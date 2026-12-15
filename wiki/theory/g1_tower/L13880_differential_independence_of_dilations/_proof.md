---
name: theory/g1_tower/L13880_differential_independence_of_dilations/_proof
desc: |
  A relation would bound the number of dates in a band.
  Isolate groups of coefficients and deduce a recurrence
  in a field of sequences. A second limit contradicts the
  recurrence. Two integer grids supply the orbit separation.
tags: []
sources: []
created: 2026-12-15T06:02:01Z
updated: 2026-12-15T06:20:11Z
---

# theory/g1_tower/L13880_differential_independence_of_dilations/_proof

[[theory/g1_tower/L13880_differential_independence_of_dilations/_index|..]]

***

Use the [[theory/g1_tower/L13880_differential_independence_of_dilations/_index|series and hypotheses of the statement]]. Logarithms are natural unless indicated otherwise.

The argument first bounds the number of dates in a fixed band under a
putative relation. This makes it possible to isolate groups of terms in
its linear expansion. Divisibility by powers of three fixes their relative
positions. The resulting equations in the groups give a recurrence.
Two limits will be taken in order. The first keeps the row of the
recurrence fixed as $L$ grows. The second uses the resulting exact
equations as the row grows.

## 1. A least degree relation

Write $F_k=F(X^k)$ and $\Theta=X\,d/dX$. Any relation uses only
finitely many derivatives. Include the lower orders and use the
invertible triangular change to Euler derivatives $\Theta^r F_k$.
After clearing denominators a complex relation implies an integer
one. Indeed the finitely many formal monomials, including their powers
of $X$, have a coefficient matrix over $\mathbb Q$. Finitely many
rows span the row space. A nontrivial complex kernel gives a nontrivial
rational kernel on those rows, hence on all rows.

Choose a nonzero relation $P\in\mathbb Z[X,(Y_{k,r})]$ of least
total degree $D\ge1$ in the series variables, where $Y_{k,r}$ stands
for $\Theta^r F_k$. Keep just the variables occurring in $P$. Write
$I$ for the set of their dilations, $K=\max I$, $a_*=\deg_X P$, and
$$
 \begin{aligned}
 Q_{k,r}&=P_{Y_{k,r}}(X,(\Theta^s F_l)_{l,s}),\\
 P_k(z,X)&=\sum_r(kz)^r Q_{k,r},\\
 b_k&=\min_r\operatorname{ord}_X Q_{k,r},\qquad
 A_k(z)=[X^{b_k}]P_k(z,X).
 \end{aligned}
$$
Every evaluated partial is nonzero by characteristic zero and
minimality. Each $A_k$ is a nonzero integer polynomial since the
orders give distinct powers of $z$.

Let $P^{<i}$ denote $P$ evaluated with all inputs truncated to
indices $j<i$, keeping the constant $C$ in $F$. Expansion at the
full inputs gives coefficientwise
$$
        P^{<i}+\sum_{k\in I}\sum_{j\ge i}
                  3^j X^{k t_j}P_k(t_j,X)
                    \equiv0\pmod {3^{2i}}.                    \tag{2}
$$
The constant term in the tails is the relation itself. Terms with
at least two tails vanish to the indicated precision by the binomial
formula.

## 2. A bound in each band

We show that for every fixed $0<c<C'$ and all large real $S$,
$$
           \#\{i:cS\le t_i\le C'S\}=O_{c,C'}(\log S).          \tag{3}
$$
Write $b=b_K$, $d=\deg A_K$, $y_i=\log(1+t_i)$ and
$s_i=v_3(A_K(t_i))$ for large $i$. Here $v_p$ is the additive prime
valuation with $v_p(p)=1$. We have $s_i=O(1+y_i)=o(i)$.
In (2) at degree $Kt_i+b$, dilation $K$ contributes exactly
$3^i A_K(t_i)$ in the linear sum. Later dates require coefficients
below $b$. Work modulo $3^{i+s_i+1}$. Some individual product
from $P^{<i}$ or a smaller dilation's linear term must survive.
Expanding the partials gives
$$
       Kt_i+b=a+\sum_\nu k_\nu t_{j_\nu},\qquad
       \sum_\nu j_\nu\le i+s_i,\qquad 0\le a\le a_*.           \tag{4}
$$
There are at most $D$ occurrences. A choice of $C$ contributes no
index. Every occurrence at dilation $K$ has $j_\nu<i$. Indeed in a
smaller dilation's linear term the distinguished index is at least $i$,
so all other indices are at most $s_i<i$.

Take large integers $H>2J$. Start at $n>H$ and apply (4) recursively
only to children with $k_\nu=K$ and $j_\nu>H$. These indices strictly
decrease. Keep children with $k_\nu<K$ and $j_\nu>H$ as terminals
in a list $\mathcal L$, with multiplicity. All remaining children
are omitted. If $M$ nodes were expanded, summing (4) gives
$$
      t_n\le (1+a_*+Dt_H)M+
                   \sum_{(k,j)\in\mathcal L}(k/K)t_j.          \tag{5}
$$
Every terminal index is at most $n+C_3(1+y_n)$ for a fixed $C_3$,
by (4) at its parent.

Assign weight $i-J$ to expanded nodes and $j-2J$ to terminals.
At an expanded node with $p$ expanded children and $q$ terminals,
the weight drop is at least $(p+2q-1)J-s_i$. When $p+2q\le1$ the
drop is at least one directly by strict decrease or absence of
retained children. In all cases it is at least $1-(s_i-J+1)_+$,
where $v_+=\max(v,0)$. Hence
$$
       M+\sum_{\mathcal L}(j-2J)
          \le n-J+\sum_{\text{expanded nodes }i}(s_i-J+1)_+.   \tag{6}
$$

For $d=0$ the last sum vanishes for large $J$. For $d>0$ we bound
it by $O(t_n3^{-J/d})$ uniformly in the cutoffs. Give an expanded
node mass $t_i-b/K$, positive for large $H$. With one expanded child
the mass drops by at least one. With $p\ge2$ expanded children the
mass drop times $K$ is
$$
       a+\sum_{\nu\ {\rm not\ expanded}}k_\nu t_{j_\nu}
                          +(p-2)b\ge0.
$$
Thus any set of pairwise incomparable descendants has total mass at
most that of its ancestor.

Let $v$ be the valuation of the leading coefficient of $A_K$.
For $h\ge J>v$ all integers $t$ with $3^h\mid A_K(t)$ lie in at
most $d$ residue classes modulo $3^m$, $m=\lceil(h-v)/d\rceil$.
Otherwise interpolate the leading coefficient at $d+1$ points
in distinct classes. In the interpolation formula each denominator
is a product of $d$ differences of valuation at most $m-1$, so
every summand has valuation at least $h-d(m-1)>v$.

For one such class retain only nodes in that class with $s_i\ge h$
and join each to its nearest retained ancestor, if any. In this
forest the root masses sum to at most $t_n$. Children are
incomparable in the original tree. A node with one child loses at
least $3^m$ in mass since their dates are distinct and congruent.
Each leaf has mass $\gg3^{h/d}$ since
$3^h\le |A_K(t_i)|\ll(1+t_i)^d$. The sum of leaf masses and of
the drops at nodes with one child is at most $t_n$ by telescoping.
There are no more branching nodes than leaves. Thus the number of
retained occurrences is $O(t_n3^{-h/d})$. Sum over the classes and
then $h\ge J$ to prove the bound in (6).

Put $R=t_n/n$ and choose
$$
       J=\lceil(2d+2)\log_3 R\rceil,\qquad H=\lceil J^{3/2}\rceil.
$$
By (1), $R\to\infty$, $H=o(n)$ and
$1+a_*+Dt_H=\exp(O(J^{3/4}))=o(R)$. The last sum in (6) is
$o(n)$. Since $J/H\to0$, (5) and (6) give
$$
 M+\sum_{\mathcal L} j\le(1+o(1))n,\qquad
 \sum_{\mathcal L}(k/K)t_j\ge(1-o(1))t_n .
$$
There must be a smaller active dilation. Let $K_*$ be the largest
such dilation. By weighted averaging some terminal satisfies
$$
       \frac{t_j}{j}\ge (K/K_*-o(1))\frac{t_n}{n},\qquad
       j\le n+C_3(1+y_n).
$$

At a sufficiently late strict record of $t_n/n$ among positive
indices, this forces $j>n$. Choose the next record as the first
maximum of that ratio through $\lfloor n+C_3(1+y_n)\rfloor$ and
iterate. Successive selected dates grow by at least a fixed factor
$\beta$ with $1<\beta<K/K_*$. For a large index $i$ take the last
selected record at or before $i$. Going back a fixed number of
records with $\beta^m>C'/c$ puts the earliest date below $ct_i/C'$.
The index span from that record through $i$ is $O_{c,C'}(1+y_i)$
by the bounds on successive record indices. Applying this at the
largest index in a nonempty band proves (3).

## 3. Isolated coefficients and limiting locations

We record how much of (2) is needed near a large degree $x$.
Take the first $J$ with $t_J\ge x/(2KD)$. By (1),
$J\gg(\log x)^2$. The degree of $P^{<J}$ is at most $a_*+x/2$.
For any fixed $C_4>0$, put $W_0=\lceil C_4\log x\rceil$.
In degrees $x+o(x)$ the linear sum in (2) vanishes modulo
$3^{J+W_0}$. Modulo $3^{W_0}$ the $Q_{k,r}$ have degree at most
$a_*+DKt_{W_0}=\exp(O_{C_4}(\sqrt{\log x}))$, since only inputs
with index below $W_0$ are needed. Thus a contributing $kt_j$ must
be at most this distance below the tested degree. Its index lies
in $[J,J+O(\log x)]$ by (3).

Call $kt_i+b_k$ an event. For a sufficiently large fixed $C_5$,
if a large event $x$ has no event in
$[x-\exp(C_5\sqrt{\log x}),x)$, then
$$
                \sum_{kt_i+b_k=x}3^i A_k(t_i)=0.              \tag{7}
$$
Choose $C_4$ first to make the absolute value of this integer
strictly less than $3^{J+W_0}$ by (3) and polynomial growth.
Choose $C_5$ next so that $\exp(C_5\sqrt{\log x})$ exceeds
$a_*+DKt_{W_0}$. Earlier events cannot contribute to this
precision. Later events require coefficients below $b_k$.
This proves (7).

For $S=3^L$ let $\mathcal C$ be the set of positive $\gamma$ for
which along a sequence $L\to\infty$ there are sets of dates $t$
of cardinality tending to infinity, separated by $\sqrt S$, with
$t/S\to\gamma$ uniformly. A fixed positive factor in the separation
threshold makes no difference, by keeping every $m$-th date for
a suitable fixed $m$.

Fix $l\in I$. From each $lt+b_l$ go back to the nearest strictly
earlier event whenever it lies in the excluded interval of (7).
By (3) there are $O(L)$ events in the band from half the initial
value to that value. Hence the walk stays in the band and ends at
an event satisfying (7), at cost $\exp(O(\sqrt L))$ in degree.
These final events remain separated up to a fixed factor.

In any fixed band only boundedly many event values have two
participating indices with difference at most a fixed $M$.
For each pair of dilations the larger date exceeds the smaller by
a factor at least $1+\delta$ for some $\delta>0$ when $S$ is
large. Partition the band of smaller dates into boundedly many
intervals of ratio less than $1+\delta$. Only the final $M$ dates
of each can serve. Thus we can select final events with all
pairwise index differences tending to infinity.

Let $d_k=\deg A_k$ and let $a_k$ be its leading coefficient.
Pass to a fixed list of participating dilations and divide (7)
by the largest $3^{i+Ld_k}$ in that list. Along a subsequence
each exponent difference from this maximum is fixed or tends
to minus infinity. The surviving set $I'$ is nonempty and gives
$$
            \sum_{k\in I'}3^{n_k}a_k(l\gamma/k)^{d_k}=0,
                  \qquad n_k\in\mathbb Z.                     \tag{8}
$$
Indeed the event divided by $S$ tends to $l\gamma$. Surviving
degrees are distinct, since equal degrees would give bounded
index difference. Hence every $\gamma\in\mathcal C$ is algebraic
and $\mathcal C$ is countable.

Write $\mathcal C_+$ for the same set of limits with the additional
requirement of at least $\eta' L$ separated dates for some fixed
$\eta'>0$ along the sequence. It is nonempty. On the separated sets
in the hypothesis take the uniform probability measures of $t/S$.
They have a weakly convergent subsequence on the compact band. Each
point in the support of the limit belongs to $\mathcal C$, by
taking successively smaller open neighborhoods and sufficiently
late shells. Indeed each such neighborhood has positive lower
limiting probability. The support is countable, so there is an
atom. For neighborhoods of that atom the lower limiting probability
is at least its mass. This gives a point of $\mathcal C_+$.

Let $\nu$ record the valuations at the primes other than three
dividing the active dilations. For fixed $\alpha\in\mathcal C_+$
the vectors $\nu(r)$ with $r>0$ rational and $r\alpha\in\mathcal C_+$
form a finite set. To see this, remove an initial power of the
variable in (8), clear fixed denominators and multiply by a power
of three. At each of those primes the valuations of the resulting
integer polynomial's leading and constant coefficients are bounded
independently of the location, since the degrees are distinct.
The primitive minimal polynomial divides it over the integers.
Its two extreme coefficients therefore give bounded valuations
of the field norm of the location. The norm of $r\alpha$ equals
$r^{[\mathbb Q(\alpha):\mathbb Q]}$ times that of $\alpha$,
proving the assertion.

Choose a real linear functional $\ell$ separating the distinct
$\nu(k)$ for $k\in I$. Choose $\gamma=r\alpha\in\mathcal C_+$
maximizing $\ell(\nu(r))$ on the finite set of vectors above.
The active dilations maximizing $\ell(\nu(k))$ have equal
valuations away from three, so they are
$$
            k_d=g3^d,\quad d\in\mathcal D\subset[0,B]\cap\mathbb Z,
                  \qquad 0,B\in\mathcal D .
$$
Here $g$ is the least of them. Write $K'=g3^B$.

## 4. Isolating groups at powers of three

Use a family of at least $\eta'L$ separated starting dates $T$
with $T/S\to\gamma$ uniformly. Put $W=\exp(L^{2/3})$.
For each fixed integer $m$, discard starts for which
$|kt_i-g3^mT|\le W^4$ at any dilation outside the maximizing class.
This costs $o(L)$ starts. Otherwise some one dilation $k$ accounts
for a positive fraction along a subsequence. The dates $t_i$
remain separated up to a fixed factor since $W^4=o(\sqrt S)$,
and give $(g3^m/k)\gamma\in\mathcal C_+$. This increases the
chosen maximum by $\ell(\nu(g))-\ell(\nu(k))>0$.

We can select one start $T$ per shell along a subsequence with
the following properties for every fixed choice of parameters
eventually. At integer level $a$ consider the dates satisfying
$|3^{-a}t_i-T|\le W^3$.

1. There are at most $N_a$ such dates, independently of the shell.
2. For $a<b$, all indices at $b$ exceed every index at $a$ by at
   least $\delta_{a,b}L$ with $\delta_{a,b}>0$ fixed.
3. For every rational $q$,
   $\log_3(T-q)-v_3(T-q)\to\infty$.

Assign the count and gap conditions separate budgets $\epsilon_j L$
with $\sum_j\epsilon_j<\eta'/2$. At one level the neighborhoods for
different starts are disjoint and contain $O_a(L)$ dates altogether
by (3). A sufficiently large $N_a$ suffices. For any fixed pair of
levels all lower neighborhoods precede all higher ones for large
$L$, by uniform convergence. Discard starts meeting any of the last
$\lceil\epsilon_j L/2\rceil$ dates in the union of lower neighborhoods,
or all its dates if fewer. This stays within budget and gives the gap
for retained starts. For the third condition each fixed upper bound
on the difference permits only boundedly many $T$ in the band.
Clearing a fixed denominator leaves a positive integer whose part
prime to three is bounded, and the band has bounded ratio. Impose
finite lists of the conditions, including the outside exclusions,
then grow the lists and the bounds in the third condition along
a subsequence.

Choose a common $H$ between $W$ and $W^2$ so that for each fixed
level $a$ eventually no normalized distance $|3^{-a}t_i-T|$
lies in $[H/2,2H]$. For any finite list the excluded intervals
in $\log H$ have bounded total length by the first condition.
The available length grows, so the list can again increase slowly.
Call the dates with normalized distance below $H$ the group at $a$.
Pass to a subsequence so the counts stabilize at every fixed level.
Call a level occupied if its count is positive. Level zero is occupied.
At an occupied level write the dates in order as
$$
       u_a+q_{a,j},\qquad i_a+j\text{ their indices},\qquad
                       0=q_{a,0}<q_{a,1}<\cdots .
$$
Here $u_a$ and $i_a$ vary with the shell. Thin further so that each
offset is constant or tends to infinity.

## 5. Fixing the offsets

For fixed $m$ use the coefficient estimate of Section 3 at
$x=g3^mT$. In the range of degrees within $g3^mH/2+O(1)$ of $x$
the only possible terms of (2) to precision $3^{J+\lceil C_6L\rceil}$
come from dilation $k_d$ and its group at $a=m-d$. Here $C_6$ can
be any fixed positive constant. Each tail index is at least $J$,
so it suffices to reduce the partials modulo $3^{\lceil C_6L\rceil}$.
At that precision their degrees are at most
$\exp(O_{m,C_6}(\sqrt L))=o(H)$.
The empty interval of normalized distances excludes other dates of
the same dilation, and the outside exclusions apply to all other
dilations. The group indices lie in $[J,J+O_m(L)]$.

At $m=a+B$ the group at $a$ precedes every other participating
group in index by $\gg_a L$. At degree $K'u_a+b_{K'}$ its only
contribution is $3^{i_a}A_{K'}(u_a)$. Choosing $C_6$ sufficiently
large gives
$$
                     v_3(A_{K'}(u_a))\gg_a L .
$$
Some strictly higher level must be occupied. Otherwise the valuation
could be made larger than any fixed multiple of $L$, whereas the
nonzero integer $A_{K'}(u_a)$ has log size $O_a(L)$. Thus $B>0$
and there are infinitely many occupied levels.

By compactness in $\mathbb Z_3$ and diagonal selection, at each
occupied level $u_a$ tends to a root $\tau_a$ of $A_{K'}$.
Factoring off its multiplicity shows $v_3(u_a-\tau_a)\gg_a L$.
For each fixed occupied $a$ we have eventually
$$
                 u_a-3^a u_0=\tau_a-3^a\tau_0.                \tag{9}
$$
The left side has bounded denominator and magnitude $\exp(o(L))$.
It approximates the right side with valuation $\gg_a L$. Evaluate
an integer minimal polynomial of the right side at the left.
The bounded denominators cost at most a fixed additive loss in
valuation, including for $a<0$. The numerator has size $\exp(o(L))$,
so must vanish. Convergence selects the stated root. Two occupied
levels have the same $\tau_a$ since the root set is finite.
Subtracting their identities (9) gives $\tau_0\in\mathbb Q$,
hence every $\tau_a$ is rational. Put $U=u_0-\tau_0$.

For the initial group of constant offsets we obtain the exact
formal identity
$$
       \sum_{j:\ q_{a,j}\ {\rm constant}}
           3^j X^{K'q_{a,j}}P_{K'}(\tau_a+q_{a,j},X)=0.       \tag{10}
$$
Indeed take each fixed degree relative to $K'u_a$ in (2) at
$m=a+B$, divide by $3^{i_a}$ and take the $3$-adic limit.
Diverging offsets cannot contribute at that degree and the other
levels vanish. The precision after division tends to infinity.
The identity has rational coefficients.

For $z,z'\in\mathbb Z_3$ the series $P_{K'}(z,X)-P_{K'}(z',X)$
belongs to $(z-z')\mathbb Z_3\left[\left[X\right]\right]$. Thus replacing $\tau_a$ by
$u_a$ in (10) gives divisibility by $3^{\lfloor c_aL\rfloor}$ for
some $c_a>0$ uniformly in the degree. Suppose the first diverging
offset is $q=q_{a,j}$. Test at relative degree $K'q+b_{K'}$,
which is still in the group range. Later offsets cannot enter.
The factor $3^j$ costs bounded valuation and the other levels are
separated in index by $\gg_a L$. We obtain
$v_3(A_{K'}(\tau_a+q))\gg_a L$ by the same substitution.
This is impossible since $q\to\infty$ but $q=\exp(o(L))$, and
the rational value has bounded denominator and is eventually nonzero.

All offsets are therefore constant. They are bounded even as $a$
varies. In (10) replace each $Q_{K',r}$ by the symbolic partial
of $P$. This polynomial in the series variables vanishes upon
evaluation and has total degree below $D$. By minimality it is
identically zero. Fix a series-variable monomial occurring in at
least one of these partials. Let $b^+$ be the largest $X$ degree
of its coefficients over these partials and $c_r$ the coefficient
there for order $r$. At degree $K'q_{\max}+b^+$ for the last
offset, only that offset contributes. Thus
$$
             \sum_r c_r(K'(\tau_a+q_{\max}))^r=0.
$$
This is a fixed nonzero polynomial in $\tau_a+q_{\max}$. Since
the $\tau_a$ range over a finite set, so do the patterns
$\sigma_a=(\tau_a,(q_{a,j})_j)$. After a subsequence $T$ has fixed
position in the group at zero. Hence $U=T-q$ for a fixed rational
$q$, and the third selection condition gives
$$
                    \log_3 U-v_3(U)\longrightarrow\infty.     \tag{11}
$$

## 6. The recurrence at fixed rows

At fixed $m$ subtract the common shift $g3^m U$ in degree.
By (9), $u_a=3^a U+\tau_a$. The contribution of dilation $k_d$
at occupied level $a=m-d$, apart from $3^{i_a}$, is
$$
 \sum_j 3^j X^{k_d(\tau_a+q_{a,j})}
     \sum_r(g3^m U+k_d(\tau_a+q_{a,j}))^r Q_{k_d,r}(X).
                                                                    \tag{12}
$$
Use Laurent series with rational exponents of a fixed common
denominator. At each fixed relative degree the weighted sum over
$d$ is exactly zero for sufficiently large shells. The original
degree differs by a fixed amount from $g3^mT$. If nonintegral,
there are no contributions. Otherwise each contributing coefficient
uses fixed coefficients of the partials, and the integer sum has
absolute value at most $3^{J+O_m(L)}$ independently of the chosen
precision. Take $C_6$ larger to obtain equality.

As a polynomial in $3^m U$, (12) has degree
$r_d=\max\{r:Q_{k_d,r}\ne0\}$ independently of the pattern.
Its leading coefficient
$$
      g^{r_d}Q_{k_d,r_d}(X)X^{k_d\tau_a}
                           \sum_j 3^j X^{k_dq_{a,j}}
$$
is nonzero. Choose one rational linear combination of finitely
many coefficient positions preserving these degrees for all patterns
and dilations. Choose a witnessing position for each leading
coefficient and avoid finitely many proper hyperplanes of weights.
With $h_a=i_a-i_0$ we obtain for every fixed integer $m$, eventually,
$$
          \sum_{d\in\mathcal D} 3^{h_{m-d}}
                R_{d,\sigma_{m-d}}(3^m U)=0,                  \tag{13}
$$
omitting unoccupied levels. The polynomials are fixed, with rational
coefficients, degrees $r_d$ and leading coefficients
$c_{d,\sigma}\ne0$. Distinct occupied levels have divergent absolute
differences of $h$. A row with one term is impossible since $U\to\infty$.
At an occupied $a$, rows $a$ and $a+B$ therefore give occupied
neighbors on both sides within distance $B$. Every interval of
$B$ consecutive integers contains an occupied level.

## 7. Treating the weights as monomials

Consider sequences along the selected shells modulo eventual equality.
Thin again so every integer linear combination of the $h_a$ is
eventually constant or tends to positive or negative infinity.
This is possible by countability and integrality. Let $G$ be their
additive group modulo eventually constant sequences. It is torsion
free. Before quotienting by constants, on the rational span of
these sequences and constants take an
additive real functional $\varphi$ fixing constants, by extending a
basis. Write $\beta_a=\varphi(h_a)$ and $g_a=[h_a]\in G$ at
occupied levels.

In the group algebra $\mathbb C[G]$ the symbols $Z^g$ form a basis
and multiply by adding their exponents. Represent $Z^{[h]}$ by the
sequence $3^{h-\varphi(h)}$, independent of the representative. In a
nonzero finite linear combination one exponent eventually exceeds
all others by amounts tending to infinity. Thus the combination
is eventually nonzero, even on any further subsequence. This embeds
the fraction field $F_0$ of $\mathbb C[G]$ into the sequence ring.
In particular $3^{h_a}=3^{\beta_a}Z^{g_a}$ and all the $g_a$ are distinct.

The sequence ring can have zero divisors. To adjoin $U$, observe that
any nonempty row of (13) gives a nonzero polynomial over $F_0$ by
distinctness of the monomials. If it is constant we already have
a contradiction. Otherwise take a monic polynomial of least
degree among those vanishing on some infinite subsequence and
restrict to that subsequence. It is irreducible, since one factor
of a vanishing product must vanish on a further infinite subsequence.
Evaluation thus embeds the resulting field $F_0(U)$, and (13) holds
in that field for every integer $m$. There was no need for one shell
to satisfy all rows at once.

No positive power of $U$ is a constant times a monomial. Otherwise
ratios of the positive rational $U$ values at two sufficiently late
shells would have a fixed positive power in $3^\mathbb Z$. By unique
factorization the ratios themselves would lie in $3^\mathbb Z$,
contrary to (11).

## 8. A limit as the row grows

In a power basis of $F_0(U)$ over $F_0$, clear one common denominator
for the coordinates of all $U^j$, $0\le j\le\max r_d$. Call the
resulting vectors over $\mathbb C[G]$ $V_j$. Use the sum of absolute
coefficients as their norm. Monomial shifts preserve it. Since each
$V_j$ is nonzero, the vector for $R_{d,\sigma}(3^m U)$ in these
coordinates has norm comparable to $3^{mr_d}$ as $m\to+\infty$,
uniformly in the finite patterns. By (13) and the triangle inequality
each occupied term at $d$ in a sufficiently large row $m$ has a
different occupied term at $e$ with
$$
            \beta_{m-e}+m r_e\ge\beta_{m-d}+m r_d-O(1).       \tag{14}
$$

Set $\beta_a=-\infty$ at unoccupied levels. Write
$M_j=\max_{j\le a<j+B}\beta_a$. Every window contains an occupied
level. If $M_{j+1}>M_j$, apply (14) to the entering endpoint in
row $j+B$. If $M_{j+1}<M_j$, apply it to the departing endpoint
in that row. In either case the other term is in the other window.
Hence $|M_{j+1}-M_j|=O(j+1)$ and $|M_j|\le C_7(j+1)^2$ for
$j\ge0$, enlarging the constant for initial windows.

For large $N$ maximize $\beta_a-C_8(a-N)^2$ over $a\ge0$ with fixed
$C_8>100(1+C_7)$. A maximizer $n$ exists and lies between $N/2$
and $2N$ by the quadratic bounds, comparing to the window at $N$.
For every fixed integer $t$, eventually
$$
         \beta_{n+t}\le\beta_n+\lambda_n nt+C_8t^2,\qquad
                    \lambda_n=2C_8(n-N)/n .
$$
Take $d$ maximizing $r_d-\lambda_n d$. In row $n+d$ apply (14)
and this inequality with $t=d-e$. For some $e\ne d$,
$$
           0\le (r_d-\lambda_n d)-(r_e-\lambda_n e)=O(1/n).
$$
Pass to fixed $d,e$. Thus $\lambda_n=\lambda+O(1/n)$ for
$\lambda=(r_d-r_e)/(d-e)$. Put $H_*=\max_d(r_d-\lambda d)$
and let $\mathcal D_*$ be the maximizers, including $d,e$.

For each fixed $t$ the scalar $3^{\beta_{n+t}-\beta_n-\lambda nt}$ is
bounded. Pass to a diagonal subsequence so the scalars converge,
patterns or absence stabilize and each difference $g_{n+t}-g_n$
is constant or leaves every finite subset of $G$. Then
$$
       3^{\beta_{n+t}-\beta_n-\lambda nt}Z^{g_{n+t}-g_n}
                       \longrightarrow z_t
$$
coefficientwise in the group algebra, with absent terms taken as
zero. Here $z_0=1$. The nonzero $z_t$ are scalar multiples of
pairwise distinct monomials.

In row $m=n+s$ divide (13) by $3^{\beta_n+n(\lambda s+H_*)}Z^{g_n}$
and use the vectors $V_j$. Multiplication by a fixed finite
Laurent vector preserves these coefficientwise limits. In order
$j$ at dilation $d$ the scalar left after the shifted term above
and the polynomial coefficient is
$3^{s j+n(j-\lambda d-H_*)}$. All lower powers and all dilations
outside $\mathcal D_*$ vanish exponentially in $n$. Undoing the
common denominator after taking the limit gives, for every integer $s$,
$$
       \sum_{d\in\mathcal D_*}
          c_{d,\sigma(s-d)}3^{s r_d}U^{r_d} z_{s-d}=0.         \tag{15}
$$
Here $\sigma(t)$ is the stabilized pattern, with any nonzero
coefficient allowed at absent terms.

Write $p$ for the positive denominator of $\lambda$ in lowest terms.
All $d\in\mathcal D_*$ agree modulo $p$ since their $r_d-\lambda d$
agree. Use rows $s$ in this common residue class and put
$v_t=U^{-\lambda t}z_t$ for $t\in p\mathbb Z$. In (15) the exponent
$r_d+\lambda(s-d)$ is independent of $d$. Cancel this power of
$U$. The resulting recurrence has complex scalar coefficients,
nonzero at both ends. A window of
$(\max\mathcal D_*-\min\mathcal D_*)/p\ge1$ consecutive positions
on $p\mathbb Z$ spans all $v_t$ over $\mathbb C$, by solving in both
directions. Infinitely many are nonzero since $v_0=1$ and a last
nonzero term at $t$ would contradict row $t+\max\mathcal D_*$.
If $\lambda=0$, the distinct monomials already contradict finite
dimension.

## 9. The case of nonzero slope

For $\lambda\ne0$ we have infinitely many distinct integers $j$
for which $Z^{g(j)}U^j$ lie in a fixed finite dimensional complex
space. For any conjugate $U'$ over $F_0$, apply the corresponding
embedding in an algebraic closure to that space. The ratios
$(U'/U)^j$ are quotients of elements of two fixed finite dimensional
complex spaces.

It follows that $Y=U'/U$ is constant. Otherwise $Y$ is transcendental
over $\mathbb C$. Take a basis over $\mathbb C(Y)$ of the span of
both spaces and clear a common denominator of the coordinates of
their complex bases. All coordinates after this multiplication have
bounded polynomial degree in $Y$. Multiplication of a nonzero vector
by $Y^j$ cannot preserve the polynomial bound for unbounded $|j|$,
interchanging the vectors for negative $j$. Thus every conjugate is
a constant multiple of $U$. Taking the norm gives $U^h\in F_0$
for some $h>0$.

The $h$-th powers of the displayed elements still span a finite
dimensional complex space, since products of $h$ basis vectors suffice.
This span is inside $F_0$. Take a finitely generated subgroup
$\Lambda\subset G$ supporting the numerators and denominators of
a basis and of $U^h$. Each $Z^{h g(j)}$ then lies in the fraction
field of $\mathbb C[\Lambda]$. Comparing supports after multiplication
by a denominator gives $h g(j)\in\Lambda$.

Since $\Lambda$ is free abelian of finite rank, its group algebra
is a Laurent polynomial ring. At each irreducible nonunit the order
on nonzero elements of a fixed finite dimensional space of rational
functions is bounded above and below. Clear a common denominator,
including any negative powers, and bound the numerator degree.
But the order on $Z^{h g(j)}(U^h)^j$ equals $j$ times the order
on $U^h$. Every such order on $U^h$ is therefore zero. Unique
factorization makes $U^h$ a Laurent unit, a constant times a monomial.
This contradicts (11) as shown in Section 7 and proves the formal
assertion.

## Corollary for unbounded ratios

Keep the upper growth and separation hypotheses and suppose only
that $R_n=t_n/n$ is unbounded for positive $n$. Assume a relation.
Section 1 and (4) to (6) use the upper growth bound at every large
index. In particular $s_i=O(1+y_i)=o(i)$. The estimates involving
$R_n\to\infty$ in Section 2 are needed only at the root of each
expansion. Choose the roots among the strict records of $R_n$.
Along those records $R_n\to\infty$, so the same choices of $J,H$
give $H=o(n)$, $t_H=o(R_n)$ and a loss of $o(n)$ in (6).

As in Section 2, a smaller active dilation must exist. Fix
$1<\beta<K/K_*$. From each sufficiently large record $n$, the
first maximum through $\lfloor n+C_3(1+y_n)\rfloor$ is a later
strict record $n'$ with
$$
          R_{n'}\ge\beta R_n,\qquad n'\le n+O(\sqrt n).
$$
Iterate. For every intervening index $n\le i<n'$ the monotonicity
of the dates gives $R_i\ge (n/n')R_n$. The selected ratios grow
geometrically and $n/n'\to1$. Thus $R_i\to\infty$ along all
indices. Now (1) holds and the theorem just proved contradicts
the assumed relation.

## Application to positive shortcut orbits

We prove directly that for every fixed positive integer start and
all sufficiently large integers $S$ there are at least
$(\log_2 S)/40$ even input dates in $[S,101S)$ at pairwise distances
at least $\sqrt S$. All logarithms in this section have base two.
Put $z=3/2$ and $\kappa=\log_2 z$.

Suppose the assertion fails for arbitrarily large $S$. Choose a
maximal separated set of even dates $t$ in this interval, with size
$d<(\log_2 S)/40$. Every even date in the interval lies within
$\sqrt S$ of this set. Their total number $E$ is $O(d\sqrt S)$.

Set $Q=\lceil(\log_2 S)^2\rceil$. There is a positive multiple
$q$ of $Q$ with
$$
        Q\le q\le Q512^d,\qquad
        \left\|\frac{q(t-S)}{100S}\right\|\le\frac1{512}
$$
for each of the $d$ chosen dates, where the norm means distance to
an integer. Indeed place the vectors of fractional parts for the
$512^d+1$ multiples $0,Q,\ldots,512^d Q$ in boxes of side $1/512$
and subtract two in the same box. This also allows $d=0$.

Write $M=100S/q$. Since $q\le Q S^{9/40}$, we have $q\to\infty$,
$E=o(M)$ and $\log_2 q=o(M)$. Every even date in the interval,
measured from $S$, is within $M/64$ of a multiple of $M$. Indeed
the error is at most $M/512+\sqrt S$.

For integer $0\le t\le100S$ let $e_t$ count the even inputs from
$S$ through $S+t-1$ and define
$$
          Y_t=3^{e_t}(x_{S+t}+1),\qquad
          2Y_{t+1}=3Y_t+\Delta_t\quad(0\le t<100S).
$$
Here $\Delta_t=0$ for an odd input and $\Delta_t=3^{e_t+1}$
for an even one, by the shortcut formulas. In particular
$0\le\Delta_t\le3^{E+1}$. At every step
$x_{i+1}+1\le z(x_i+1)$, so
$$
       1\le Y_t\le 3^E z^{S+t}(x_0+1).                       \tag{16}
$$

Use the two integer grids
$$
 \begin{aligned}
     a_j&=\lfloor jM\rfloor-\lfloor M/32\rfloor,
                      &&1\le j\le J=\lfloor q/4\rfloor,\\
     b_l&=\lfloor lM\rfloor,
                      &&0\le l\le R=\lfloor 7q/10\rfloor .
 \end{aligned}
$$
All $a_j+b_l$ lie in $[0,100S]$. In each interval
$[a_j+b_l,a_j+b_{l+1})$ an error $\Delta_t\ne0$ can occur only
in the first $M/16+O(1)$ positions. The left endpoint is
$(j+l)M-M/32+O(1)$ and the right endpoint is
$(j+l+1)M-M/32+O(1)$. Thus only the neighborhood of $(j+l)M$
can meet it, and its last position is at most $3M/64+O(1)$
after the start.

Choose digits independently in $[0,\lfloor 2^{4M/5}\rfloor]$
and form their weighted sum with weights $Y_{a_j}$. The number
of digit strings has logarithm at least
$(1/5+o(1))qM$. By (16) the logarithm of the number of possible
integer sums divided by $qM$ is at most
$$
                \kappa(1/100+1/4)+o(1)<1/5 .
$$
Indeed the sum is at most
$J2^{4M/5}3^E z^{S+qM/4}(x_0+1)$ and $qM=100S$.
Subtract two distinct strings with equal sum to get integers $c_j$,
not all zero, with $|c_j|\le2^{4M/5}$ and
$\sum_j c_j Y_{a_j}=0$.

We claim that for every $0\le l\le R$,
$$
                     \sum_j c_jY_{a_j+b_l}=0.                 \tag{17}
$$
Suppose it holds at $l<R$ and put $m=b_{l+1}-b_l=M+O(1)$.
Iterating the recurrence for $Y$ gives
$$
  2^m\sum_j c_jY_{a_j+b_{l+1}}
     =\sum_{u=0}^{m-1}2^u3^{m-1-u}
                        \sum_j c_j\Delta_{a_j+b_l+u}.
$$
The integer sum on the left after removing $2^m$ is divisible by
$3^{m-1-\lceil M/16\rceil}$ for large $S$, by the strict margin
$3/64<1/16$ above. Its absolute value is at most
$$
       J2^{4M/5}3^{E+1}z^m
                  =2^{(4/5+\kappa)M+o(M)}
$$
by the geometric sum. This is smaller than the divisor since
$4/5+(\log_2 3)/16<1$. This proves (17) by induction.

Finally put $A=z^{-100S}Y_{100S}$. The errors are nonnegative,
so $A\ge Y_0\ge1$. Summing the recurrence backwards gives
$$
          0\le Az^t-Y_t=
               \frac12\sum_{u=t}^{100S-1}z^{t-u-1}\Delta_u
                          \le 3^{E+1}.
$$
Equation (17) at $R$ therefore implies
$$
          A z^{b_R}\left|\sum_j c_j z^{a_j}\right|
                         \le J2^{4M/5}3^{E+1}.                 \tag{18}
$$
The rational sum is nonzero. If it vanished, take the least $j$
with $c_j\ne0$. There must be a later nonzero coefficient.
Clear the denominator $2^{a_J}$ and divide by $3^{a_j}$. This
forces $3^{a_{j+1}-a_j}\mid c_j$, impossible since
$a_{j+1}-a_j\ge M-1$ and $|c_j|\le2^{4M/5}$.
The sum thus has absolute value at least $2^{-a_J}$. The logarithm
of the left side of (18) is at least
$$
              \big(7\kappa/10-1/4+o(1)\big)qM,
$$
with positive leading coefficient, whereas the logarithm of the
right side is $o(qM)$. This contradiction proves the separation
assertion.

For any sequence satisfying the separation hypothesis at all
sufficiently large $L$, choose an integer $p>0$ with
$3^p>c_2/c_1$. The bands for $L$ in one residue class modulo $p$
are disjoint. Summing their counts up to the last band with
$c_2 3^L<N$ gives $\#\{i:t_i<N\}\gg(\log N)^2$. Taking $N=t_i$
proves the second condition of (1). The orbit has the required
separation with $c_1=1$, $c_2=101$, $S=3^L$ and
$\eta=(\log_2 3)/40$.

Write $E(N)=\#\{i:t_i<N\}$. Since $E(t_n)=n$ and
$t_{E(N)}\ge N$, zero lower frequency of even inputs is equivalent
to unbounded $t_n/n$ for positive indices. The corollary applies.
The same identities show that $E(N)/N\to0$ is equivalent to
$t_n/n\to\infty$, the radius-one case by the coefficient root test.
