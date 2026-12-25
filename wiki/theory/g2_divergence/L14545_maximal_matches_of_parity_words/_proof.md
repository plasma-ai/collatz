---
name: theory/g2_divergence/L14545_maximal_matches_of_parity_words/_proof
desc: |
  A short pair forces equal ratios of slope differences to
  state differences. Group products by normalized time to
  control cancellation at infinity and two. Correcting the
  states by the common ratio gives a periodic continuation.
tags: []
sources: []
created: 2026-12-24T05:48:08Z
updated: 2026-12-24T05:48:08Z
---

# theory/g2_divergence/L14545_maximal_matches_of_parity_words/_proof

***

Use the notation of
[[theory/g2_divergence/L14545_maximal_matches_of_parity_words/_index|L14545]].
Write $\log$ for the natural logarithm, $v_p(p)=1$ and
$|p|_p=p^{-1}$. The states are distinct since a return would
give a periodic tail. Put
$$
       A_t=3^{s_t}2^{-t},\qquad
       2x_{t+1}=3^{e_t}x_t+e_t .
$$
The error in the logarithmic increment relative to that of
$A_t$ is $\log(1+e_t/(3^{e_t}x_t))\to0$. Thus
$\log x_t=t\log\lambda+o(t)$ and $\lambda\ge1$.

## 1. A match and its endpoints

For a match $(a,b,n)$ set $E=b+n$ and
$w=s_{a+n}-s_a=s_E-s_b$. Identical steps give
$$
 \begin{aligned}
 K&=x_E-x_{a+n}=3^w2^{-n}(x_b-x_a),\\
 X&=A_E-A_{a+n}=3^w2^{-n}(A_b-A_a).
 \end{aligned}
$$
In particular $2^n\mid x_b-x_a\ne0$. This rules out a match
with $b=O(n)$ as $n\to\infty$ when $\lambda=1$, since both
states are then $\exp(o(n))$. For the rest take $\lambda>1$.
Every match extends to a maximal match at its lag. Extension
to the left stops at the latest at date zero and indefinitely
extending to the right would violate the divisibility above.

We have $3^w\mid K$, $K\ne0$ and $|X|_3\le3^{-w}$.
Also $v_2(X)=-E$ since $E>a+n$. Thus $R=X/K$ is nonzero.
For a maximal match $K$ is odd so
$$
                       v_2(R)=-E .                           \tag{4}
$$
The ratio is unchanged on extending a match, since the
differences at the two copies acquire the same factor at
each step.

Suppose several maximal matches have the same ratio. By (4)
they have a common $E$. Put $Y_t=x_t-A_t/R$ for $0\le t\le E$.
These rationals have odd denominators, since
$v_2(A_t/R)=E-t$. For $t<E$ their parities are $e_t$ by
reduction modulo two and
$$
                   2Y_{t+1}=3^{e_t}Y_t+e_t .
$$
This rule extends deterministically on rationals with odd
denominator. Each match gives $Y_b=Y_a$ by the two difference
formulas. Its states from $a$ through $E$ therefore lie on
a periodic orbit with period $b-a$.

Extend each such periodic sequence in both directions. They
agree from $E$ forward by determinism, hence everywhere by
shifting any date forward by a common multiple of the two
periods being compared. If one left endpoint $a'$ were later
than another, the earlier sequence would give identical
parities at $a'-1$ and $b'-1$ for the later match. Both
dates are strictly before $E$. This contradicts maximality.
Thus $a$ is common. The least positive return time $q$ of
$Y_a$ divides every lag by division with remainder, and gives
a parity period on $[a,E)$.

## 2. The determinant of two matches

For two maximal matches write $N=n_1+n_2$, $L=\max(E_1,E_2)$.
Suppose along a sequence with $N\to\infty$ that
$L\le(\rho-\delta)N$ for fixed $\delta>0$. We prove that
$$
                      F=K_2X_1-K_1X_2
$$
vanishes eventually. Otherwise restrict to $F\ne0$.

All times are $O(N)$. We have $s_t=\alpha t+o(N)$ uniformly
for $0\le t\le L$ by separating finitely many initial dates
before applying convergence of $s_t/t$. In particular
$W=w_1+w_2=\alpha N+o(N)$. With $C=x_L/A_L$,
$$
 \begin{aligned}
 C&=x_0+\sum_{j<L}\frac{e_j}{2A_{j+1}},\\
 x_t&=C A_t-\sum_{t\le j<L}\frac{e_j A_t}{2A_{j+1}}
       =C A_t+O(\exp(o(N))).
 \end{aligned}                                                \tag{5}
$$
Indeed $A_j=\lambda^j\exp(o(j))$ so $C$ stays bounded above
and away from zero. In the second sum the ratios are
$\lambda^{t-j-1}\exp(o(N))$ uniformly.

Write $D=\max_i|K_i|$ and $d=\min_i|K_i|$. Substitution of
$X_i=(K_i+O(\exp(o(N))))/C$ cancels the leading products.
The estimates at three in §1 apply to both terms of $F$.
Since $\rho\log\lambda=\alpha\log3$, for some fixed $c>0$
and all large $N$ we have
$$
 \begin{aligned}
 |F|&\le D\exp(o(N)),\qquad |F|_3\le3^{-W},\\
 D&\le\lambda^L\exp(o(N))\le3^W\exp(-cN).
 \end{aligned}                                                \tag{6}
$$

## 3. Grouping by time

Label the four times $E_i,a_i+n_i$ by $t_h$, $1\le h\le4$.
Pass to a subsequence where each $t_h/N$ converges. For
$u\in\mathbb Z^4$ write
$$
 M_u=\prod_{h=1}^4 A_{t_h}^{u_h},\qquad
 \tau(u)=\lim\frac1N\sum_{h=1}^4 u_h t_h .
$$
Pass to a further diagonal subsequence so each fixed rational
linear combination of finitely many monomials is eventually
zero or eventually nonzero. There are only countably many
combinations. For each in turn retain an infinite subsequence
of zeros or of nonzeros and then take the diagonal. Identify
sequences agreeing eventually.

For any fixed sum within a single time group $\tau$, divide
by one monomial in the group. Each quotient monomial has
the form $2^{o(N)}3^{o(N)}$ with signed integer exponents,
by the uniform estimate on $s_t$. Clearing the finitely many
denominators, including those of the coefficients, gives
numerator and denominator of size at most $\exp(o(N))$.
If the sum survives, its quotient and reciprocal thus have
both real and two-adic absolute values at most $\exp(o(N))$.
Restoring the monomial, a surviving group $U$ satisfies
$$
 \begin{aligned}
 \log|U|&=\tau N\log\lambda+o(N),\\
 \log|U|_2&=\tau N\log2+o(N).
 \end{aligned}                                                \tag{7}
$$
The largest surviving time dominates a finite sum in both
norms, since $\lambda>1$. Hence the groups form a direct sum
over the rationals. Products of nonzero elements are nonzero
by eventual nonvanishing.

Set $\tau_i=\lim E_i/N$. The largest surviving time in $X_i$
is $\tau_i$. Even if both of its monomials have that time,
their difference is nonzero by §1. Thus
$$
             |X_i|=\lambda^{\tau_i N}\exp(o(N)),\qquad
             |K_i|=\lambda^{\tau_i N}\exp(o(N)).
$$
For $K_i$ use (5) if $\tau_i>0$. At $\tau_i=0$ use the
upper bound on the states and $|K_i|\ge1$.

## 4. Fixed forms

Let $V_J$ be the rational span of monomials with
$\max_h|u_h|\le J$. Choose a monomial basis separately in
each time group. Its total size satisfies
$1\le s_J=\dim V_J\le(2J+1)^4$. Fix $J$ with
$$
             (s_{J+1}-s_J)\log3<c s_J/2 .
$$
Failure for every $J$ would imply exponential growth. Basis
expansions for the finite lists below use fixed rational
coefficients and hold on a common tail.

Take coordinates $K_i M$ for $i=1,2$ and all basis monomials
$M$ of $V_{J+1}$. Use coordinate forms at two and three.
At infinity replace $s_J$ coordinate forms in the $K_2$
columns by forms evaluating to $MF$, one per basis monomial
$M$ of $V_J$. These forms expand $M X_1$ in the $K_2$ columns
and $-M X_2$ in the $K_1$ columns, both in $V_{J+1}$.

For rows indexed by time $\tau$, the part of $M X_1$ at
time $\tau+\tau_1$ multiplies $M$ by the top group of $X_1$.
This multiplication is injective by §3. In the columns at
that time choose a nonsingular square minor using all these
rows. Different row groups select disjoint columns, and all
other time groups in $M X_1$ have smaller time. Thus on the
selected columns the full matrix is block triangular with
invertible diagonal. Replacing exactly their coordinate forms
preserves independence. Pair the rows within each diagonal
block bijectively with its selected columns. The ratio of
absolute values for each replacement is at most
$$
 \frac{D\exp(o(N))\lambda^{\tau N}}
      {|K_2|\lambda^{(\tau+\tau_1)N}}
                  =\frac{\exp(o(N))}{d}.
$$

Each monomial has product of absolute values one over the
three places. The coordinate product per monomial for both
indices is at most $|K_1 K_2|/3^W$. With the replacements the
product of all form values in the respective norms is at most
$$
 \begin{aligned}
 &\exp(o(N))\left(\frac D{3^W}\right)^{s_J}
    \left(\frac{|K_1 K_2|}{3^W}\right)^{s_{J+1}-s_J}\\
 &\qquad\le\exp(-cNs_J/2+o(N)),
 \end{aligned}
$$
by (6), $|K_1 K_2|/3^W\le3^W$ and $W\le N$.

Clear denominators by multiplying the whole vector by a
common product of powers of two and three. This preserves
the displayed product. The nonzero integer vector has
maximum norm at most $\exp(O(N))$ since $J$ is fixed and
all times are $O(N)$. Thus the product is bounded above by
a fixed negative power of that norm. The dimension
$2s_{J+1}\ge2$ and the independent forms at each place are
fixed. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
puts the vectors in finitely many proper rational subspaces.

## 5. The exceptional relation

On an infinite subsequence a fixed nontrivial rational
relation holds. Undoing the scaling it reads
$K_1 U+K_2 V=0$ with $U,V\in V_{J+1}$. Both are eventually
nonzero since the basis is independent, the relation is
nontrivial and neither $K_i$ vanishes.

Relabel if needed and pass to a subsequence with $D=|K_2|$.
Then
$$
                \frac F{K_2}=\frac{U X_1+V X_2}{U}.
$$
Both numerator and denominator on the right are nonzero
finite sums of monomials. By (6) the real absolute value of
the quotient is at most $\exp(o(N))$. By (7) the largest
surviving time in the numerator cannot exceed that in the
denominator. Applying (7) at two gives
$|F/K_2|_2\le\exp(o(N))$, hence $|F|_2\le\exp(o(N))$ by
integrality of $K_2$. But $F$ has denominator a power of
two, so for $F\ne0$,
$$
       1\le |F|\,|F|_2\,|F|_3
          \le D\,3^{-W}\exp(o(N))\to0 .
$$
This contradiction proves eventual equality of the ratios.
By §1 the maximal intervals must then agree, proving (1).

## 6. Early starts

Take any two matches of length $n$ as in (2) and extend
each maximally. Write $u\le v$ for the resulting lengths.
The later start in each pair can only decrease, so
$$
       \max_i E_i\le\gamma n+v
          \le\max\{1,(\gamma+1)/2\}(u+v).
$$
Indeed for $\gamma\ge1$ use $n\le u\le v$, and for
$\gamma<1$ use $\gamma n\le u$. The coefficient is strictly
below $\rho$. If different ratios occurred at arbitrarily
large $n$, the resulting sequence would contradict §5.
Thus all these matches share a ratio for all large $n$.
Section 1 gives the common endpoints and a period dividing
all lags, also when there is just one match. Conversely the
period gives every pair on the right of (2), since all
compared dates lie in the interval.

For (3), $\lambda=1$ was settled in §1. Otherwise
$\lambda\le3/2$ gives $\rho>5/2$ by $(3/2)^3<4$, so (2)
applies with $\gamma=4$. In the nonempty case the later
starts are precisely the integers from $a+q$ through
$\min(E-n,4n)$. Put $H=\min(E,5n)$ and $m=H-a-q$.
Then $m\ge n$ and the period gives
$2^m\mid x_{a+q}-x_a\ne0$. The growth estimate uniformly
through date $5n$ gives
$$
          \beta m\le a+q+o(n),\qquad
          \rho m\le H+o(n)\le5n+o(n).
$$
There are $m-n+1<n$ later starts for all large $n$. All
remaining starts give distinct words, proving (3).
