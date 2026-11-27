---
name: theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_proof
desc: "Exact realizer lifts, harmonic finite parts, residue feedback, and the higher-pole estimate, with the conditional fixed-source consumer."
tags: []
sources: []
created: 2026-10-27T21:48:57Z
updated: 2026-10-31T20:58:55Z
---

# theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_proof

***

This is an author-recorded proof of the
[[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|transport statement]],
not a proof of its open root bound. Throughout, $T$ is shortcut $3x+1$,
extended to $T(0)=0$, $s=1/4$, $v=1+s$, and

$$
a=(3/2)^s,\quad b=2^{-s},\quad \kappa=(a+b)/2<1,
\quad\beta=b/2=2^{-v},\quad\gamma=3a/2=(3/2)^v.
$$

The inequality $\kappa<1$ follows, for example, from the strict concavity of
$z^s$: the average of $(3/2)^s$ and $(1/2)^s$ is less than $1^s$.
Write $x_n(m)=T^n(m)$, $\lambda_n(m)=3^{o_n(m)}/2^n$, and
$f_n(m)=\lambda_n(m)^s$.

## Realizers and positive sources

At an odd step the affine addition is $1/2$. Induction therefore gives

$$
S_n(m)=\sum_{\substack{u<n\\x_u(m)\text{ odd}}}\frac1{3\lambda_u(m)},
\qquad \theta_n(m)=m+S_n(m),\qquad x_n(m)=\lambda_n(m)\theta_n(m).
$$

For $m>0$ this also gives

$$
\theta_n(m)=m\prod_{\substack{u<n\\x_u(m)\text{ odd}}}
 \left(1+\frac1{3x_u(m)}\right),\qquad
h_n(m)=\frac{f_n(m)}{\theta_n(m)}=\frac{\lambda_n(m)^v}{x_n(m)}.
$$

At zero, $\theta_n(0)=0$ and $f_n(0)=b^n$; $h_n(0)$ is never defined.
All sums defining $h$, $B$ and $D$ omit that source.

The parity word of length $n$ is determined by $m$ modulo $Q=2^n$ and gives
one residue per word: successive inversion modulo powers of two is possible
because the odd multiplier is a unit. This residue coding is
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's Theorem 1.2 with Corollary 1.3]],
also [[../library/everett_1977_iteration/_index|Everett's 1977 Theorem 1]],
derived directly here; attribution only, nothing is consumed from either paper.
Hence $f_n,S_n$ are $Q$-periodic and

$$
h_n(r+kQ)=\frac{f_n(r)}{\theta_n(r)+kQ},\qquad
\sum_{0\le r<Q}f_n(r)=(a+b)^n=Q\kappa^n.                 \tag{1}
$$

For $r=0$ only $k\ge1$ is allowed. These are identities for ordinary positive
integers; the parameter $k$ changes the integer but not its first $n$ parities.

There is a useful canonical bound. To prepend one odd step to a canonical
tail $0\le r<2^{n-1}$, choose the unique $\ell\in\{0,1,2\}$ for which

$$
m=\frac{2r-1+2^n\ell}{3}
$$

is an integer. It is the unique odd representative in $[0,2^n)$. Its realizer
is $(2\theta_{n-1}(r)+2^n\ell)/3$ and its weight is $af_{n-1}(r)$.
For an even prepend they are $2\theta_{n-1}(r)$ and $bf_{n-1}(r)$.
Thus the normalized realizer $\alpha=\theta/2^n$ changes by
$\alpha\mapsto(\alpha+\ell)/3$ on the odd branch and stays unchanged
on the even branch. Starting at zero proves

$$
0<\theta_n(r)<2^n\qquad(1\le r<2^n).                    \tag{2}
$$

The tail $r=0$ has $\ell>0$ on the odd branch and must be retained.

## Finite and infinite residue defects

Let $B_n=\sum_{1\le m<2^n}h_n(m)$,
$R_n^{\mathrm{fin}}=\sum_{1\le m<2^n,\ m\equiv2\ (3)}h_n(m)$, and
$\Delta_n=R_n^{\mathrm{fin}}-B_n/3$. The canonical odd lift has $\ell=0$
exactly when $r\equiv2\pmod3$. The preceding identities give

$$
B_n=\kappa B_{n-1}+\gamma\Delta_{n-1}+J_n^{\mathrm{bdry}},
\quad
J_n^{\mathrm{bdry}}=3a\sum_{\ell(r)>0}
\frac{f_{n-1}(r)}{2\theta_{n-1}(r)+2^n\ell(r)}.
$$

In particular, with $C=3a/(a+b)$,

$$
0\le J_n^{\mathrm{bdry}}\le C\kappa^n.                   \tag{3}
$$

For odd $q=3^j$ define, in increasing source order,

$$
D_n(r,q)=\sum_{m\ge1}
 \left(\mathbf1_{m\equiv r\ (q)}-\frac1q\right)h_n(m),
\qquad d_n=D_n(2,3).
$$

On each canonical class in (1), the mask is periodic of period $q$ with
mean zero, since $Q$ is coprime to $q$. Its reciprocal denominator decreases
to zero, so summation by parts proves convergence. There are only $Q$ such
classes, which also proves convergence in the stipulated natural ordering.
For $q=3$ every partial sum of the mask starting at any index has absolute
value at most $2/3$. Applying summation by parts to the lifts $k\ge K$ gives

$$
\left|d_n-\sum_{1\le m<K2^n}
 (\mathbf1_{m\equiv2\ (3)}-1/3)h_n(m)\right|
 \le\frac{2\kappa^n}{3K}\quad(K\ge1).                    \tag{4}
$$

In particular $|d_n-\Delta_n|\le2\kappa^n/3$. This includes the positive
lifts of the zero residue. It exchanges no limit in $n$ with the infinite
source sum.

## The harmonic finite part

For $0<u\le1$ define

$$
U(u)=\sum_{k\ge1}\frac{u}{k(k+u)},\qquad
L(u)=\frac1u-U(u)
 =\sum_{k\ge0}\left(\frac1{k+u}-\frac1{k+1}\right).
$$

Since $u/[k(k+u)]\le1/[k(k+1)]$, we have $0\le U(u)\le1$.
Using (1)--(2), set

$$
V_n=\frac1Q\sum_{1\le r<Q}f_n(r)L(\theta_n(r)/Q).
$$

Termwise subtraction proves

$$
0\le B_n-V_n\le\kappa^n.                                \tag{5}
$$

Let $\gamma_E=\lim_{M\to\infty}(\sum_{k=1}^M1/k-\log M)$.
The limit exists by the integral comparison for the harmonic series.
Equation (1) and the defining series of $L$ show that

$$
H_n=\lim_{M\to\infty}\left(\sum_{m\le M}h_n(m)-\kappa^n\log M\right)
$$

exists and satisfies

$$
V_n=H_n+\kappa^n(n\log2-\gamma_E),\qquad H_0=\gamma_E.    \tag{6}
$$

The zero residue contributes $f_n(0)/Q$ times a harmonic sum starting at
$k=1$, and hence no $L$ term. This accounts for its endpoint exactly.

The elementary branch identities are

$$
h_{n+1}(2m)=\beta h_n(m),\qquad
h_{n+1}(2m+1)=\gamma h_n(3m+2).                            \tag{7}
$$

Splitting the partial sum at $M$ by parity, the even branch is cut at
$M/2+O(1)$ and the odd image branch at $3M/2+O(1)$. Its residue-two sum
is one third of the full sum plus $d_n+o(1)$. Thus

$$
H_{n+1}=\kappa H_n+
 \kappa^n\left[\frac a2\log(3/2)-\frac b2\log2\right]+\gamma d_n.
$$

The endpoint errors vanish for fixed $n$, by (1). Substituting (6) and
solving from $V_0=0$ yields

$$
P_n=\sum_{u<n}\kappa^{n-1-u}d_u,\qquad
V_n=\gamma P_n+\frac{a\log3}{2}n\kappa^{n-1}.             \tag{8}
$$

The second term is zero at $n=0$.

## Signed residue hierarchy and negative feedback

Represent states by $0\le r<q$, $q=3^j$, $j\ge1$, and put

$$
E(r,q)=(2^{-1}r\bmod q,q),\qquad
O(r,q)=(2^{-1}(3r+1)\bmod3q,3q),\qquad
KF=\beta F\circ E+\gamma F\circ O.
$$

On the even branch (7), the centered residue mask becomes the mask of $E$.
On the odd image branch it is the mask of $O$ minus $1/q$ times the
residue-two mask modulo three. The constants $1/(3q)$ cancel. Each sum
converges in its own natural order by (4)'s argument; its centered tail
vanishes as the cutoff tends to infinity. Therefore

$$
D_{n+1}(r,q)=KD_n(r,q)-\frac\gamma q d_n.                 \tag{9}
$$

Grouping the harmonic series at $n=0$ gives

$$
D_0(r,q)=\frac{L(r^*/q)-\log q}{q},\qquad
r^*=\begin{cases}r&r>0,\\q&r=0.\end{cases}               \tag{10}
$$

For example, subtract one $q$th of the full harmonic sum at cutoff $M$
from the progression sum and use $\log(M/q)=\log M-\log q$.
Since $K(1/q)=\kappa/q$, iteration of (9) gives

$$
D_n(r,q)=K^nD_0(r,q)-\frac\gamma q P_n.
$$

At the root $(2,3)$, put $w_n=(K^nD_0)(2,3)$. Then

$$
d_n=w_n-\frac\gamma3P_n,\qquad
P_{n+1}=\beta P_n+w_n,                                  \tag{11}
$$

because $\kappa-\gamma/3=\beta$. Omitting this feedback would change the
supplier being studied.

## Regular part and the original-integer pole

The descendants of a nonzero state have nonzero residue: $E$ preserves
nonzeroness and $O$ is $2$ modulo three. On these states write

$$
J(r,q)=1/r,\qquad R(r,q)=\frac{\log q+U(r/q)}q,
\qquad D_0=J-R.
$$

Both functions are nonnegative. Directly,

$$
K\frac{\log q}{q}=\kappa\frac{\log q}{q}
                  +\frac\gamma3\frac{\log3}{q}.
$$

Together with $0\le U\le1$, positivity of $K$ proves

$$
0\le K^nR(r,q)\le
\frac{(\log q+1)\kappa^n+n(\gamma/3)\kappa^{n-1}\log3}{q}. \tag{12}
$$

This tends to zero. It does not control $K^nJ$.

Each length-$n$ parity word has exactly one ordinary representative
$1\le m<3Q$ with $m\equiv2\pmod3$, by its unique dyadic residue and
the Chinese remainder theorem. Write $m=r+kQ$ with $0\le r<Q$ and
$0\le k\le2$. Equation (2), including the zero-residue convention,
gives $0<\theta_n(m)<3Q$. Consequently
$0<x_n(m)<3^{o_n(m)+1}$.
Following its actual parities in the modular tree reaches exactly
$(x_n(m),3^{o_n(m)+1})$: the modular branch residue agrees with the
ordinary transition, and the terminal bound ensures it is canonical.
Equivalently, the canonical bound applies at each prefix to the unique
representative of that prefix. Both representatives are $2$ modulo three,
so their difference is a multiple of $3\cdot2^u$ at a prefix of length
$u$. Their images differ by a multiple of $3^{o_u+1}$, the corresponding
ternary modulus. The tree weight is $\lambda_n(m)^v$.
It follows that

$$
Z_n:=(K^nJ)(2,3)=
 \sum_{\substack{1\le m<3\cdot2^n\\m\equiv2\ (3)}}h_n(m).\tag{13}
$$

For each canonical residue (13) selects one lift with $k\in\{0,1,2\}$.
The $k=0$ terms are $R_n^{\mathrm{fin}}$; every other denominator in (1)
is at least $Q$. Therefore

$$
0\le Z_n-R_n^{\mathrm{fin}}\le\kappa^n,
\qquad B_{n+1}=\beta B_n+\gamma Z_n.                     \tag{14}
$$

The last equality is also the direct positive-source split (7).
The pole is thus an actual source trace, not a freely replaceable complete
residue mean.

## A higher-pole supersolution

Put $J_v(r,q)=r^{-v}$ for $1\le r<q$. Writing the two canonical children
explicitly gives

$$
KJ_v(r,q)=
\begin{cases}
r^{-v}+(r+q+1/3)^{-v},&r\text{ even},\\
(r+1/3)^{-v}+(r+q)^{-v},&r\text{ odd}.
\end{cases}
$$

Thus $KJ_v\le J_v+q^{-v}$. Also $K(q^{-v})=2^{1-v}q^{-v}=bq^{-v}$.
The exact inequality $1/2<(6/7)^4$ gives $b<6/7$, so

$$
W(r,q)=r^{-5/4}+7q^{-5/4},\qquad KW\le W,
\qquad K^nJ_v(2,3)\le2^{-5/4}+7\cdot3^{-5/4}.            \tag{15}
$$

This bounds a different pole from (13). Positivity and weighted Hölder give
only

$$
K^nJ\le (K^nJ_v)^{1/v}(K^n1)^{1-1/v}
       \le W^{1/v}(\beta+\gamma)^{n/5},                  \tag{16}
$$

which grows. No upgrade to a bounded $Z_n$ is claimed.

## Conditional fixed-source consequence

Assume the distinct-prefix carry bound in
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]].
On a divergent positive orbit all states are distinct, and that bound gives

$$
0\le\log(\theta_n(m)/m)\le
C_0=\frac8{3(1-2^{-1/40})}.
$$

Thus $\theta_n(m)$ has a finite positive limit,
$\lambda_n(m)=x_n(m)/\theta_n(m)\to\infty$, and $h_n(m)\to\infty$.
The same fixed $m$ belongs to $[1,2^n)$ for every sufficiently large $n$.
Hence any finite $\liminf B_n$ excludes such an orbit.

If $\sup_n w_n<\infty$, (11) with $0<\beta<1$ gives a uniform upper
bound on $P_n$. Equations (5) and (8) then bound $B_n$ and exclude
divergence. This proves the conditional implication on the claim card.
The stronger conjecture $w_n\le0$ for every $n$ would yield
$B_n=O((n+1)\kappa^n)$, but is not proved.

A finite $\liminf Z_n$ would also suffice by (13): a divergent positive
orbit has an odd step, whose positive output is $2$ modulo three, and that
fixed suffix would have $h_n\to\infty$ in (13). This does not infer a
uniform $B_n$ bound from merely a bounded subsequence of arbitrary $Z_n$.
The converse from L529 to these global source-envelope bounds is unknown.
