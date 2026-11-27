---
name: research/g0_cycles/shared_integer_values/cyclic_algebra/algebra
desc: Faithful cyclic algebra, additive remainders, matched-root factor division, and the exact scope of their failures.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# research/g0_cycles/shared_integer_values/cyclic_algebra/algebra

For odd multiplier $m$ and odd forcing $c$, use the same rational closed
rows $mx_j+c=2^{e_j}x_{j+1}$. Set

$$
D_m=2^E-m^K,\quad C_m=\sum_{j<K}m^{K-1-j}2^{S_j},\quad
A=\mathbb Z[1/2][z]/(z^K-2^E),\quad\beta=z-m,
$$

$$
P=\sum_{j<K}2^{S_j}z^{K-1-j},\qquad
Q=\sum_{j<K}x_j2^{S_j}z^{K-1-j}.
$$

[[theory/g0_cycles/L8668_full_cyclic_shared_algebra/_index|L8668 proves
$\beta Q=cP$, with all integer coordinates retained]]. A path has instead
$\beta Q=cP+2^E(x_0-x_K)$. The ordinary sixteen-edge path from 27 to 593
has $E=21$ and boundary $-1186988032$; its local equalities do not close.

When $\gcd(K,E)=1$, put $\alpha=2^{1/K}$, $d_j=jE-KS_j$,
$\Phi=\sum_j\alpha^{-d_j}$ and
$\Lambda=\sum_jx_j\alpha^{-d_j}$. Then $z=\alpha^E$ identifies the
full algebra with $\mathbb Z[1/2][\alpha]$, and
$(\alpha^E-m)\Lambda=c\Phi$. Coprimality is essential. For the primitive
word $(1,1,1,1,1,5)$, $K=6,E=10,D=295,C=665$, the unit rational values are
$(133,229,373,589,913,1399)/59$, whereas the coordinates of $\Lambda$ in
$1,\alpha,\ldots,\alpha^5$ are $(19/4,0,31/8,0,49/16,0)$.
The projected norm of $\alpha^{10}-3$ is 25, not 295. The full odd norm
of $P$ is 759375 and fails divisibility by 295.

Some identities explain why stronger-looking local tests do not yet add
strictness. For unit positive rows, put
$\eta=2^E/3^K-1$. Then

$$
x_j=x_0 2^{d_j/K}\epsilon_j,\qquad
|\log\epsilon_j|\le\log(1+\eta).
$$

Indeed, with $\ell_i=\log(1+1/(3x_i))$ and
$L=\sum_i\ell_i=\log(1+\eta)$,
$\log\epsilon_j=\sum_{i<j}\ell_i-jL/K\in[-L,L]$.
For $u_j=\alpha^{-d_j}$, $P_s=\sum_{j<s}u_j$, exact prefix transport is

$$
3x_su_s-3x_0-cP_s
=-(\alpha^E-3)\sum_{j=1}^{s}x_ju_j.
$$

Reduction modulo $\alpha^E-3$ requires the coefficients to belong to the
order; a noninvertible odd denominator cannot simply be ignored.
For capped coprime unit words the trace identities are

$$
\operatorname{Tr}_{\mathbb Q(\alpha)/\mathbb Q}
\frac{\Phi(\alpha)}{\alpha^E-3}=Kx_0,\qquad
\operatorname{Tr}_{\mathbb Q(\gamma)/\mathbb Q}
\frac{\Phi(\gamma)}{\gamma^K-2}=-E2^{e_0-1}x_1,
\quad\gamma=3^{1/E}.
$$

The first reads the constant coordinate. For the second, sum residues of
$2\Phi(t)/(t(t^K-2)(t^E-3))$. The residue at zero is $1/3$:
a term with $0<j<K$ would require
$(j-b)E=(S_j+a)K$ with $a,b\ge0$, impossible by coprimality.
The residue at infinity is zero. The two root sums then give
$x_0=-1/3-(2/(3E))\operatorname{Tr}(\Phi(\gamma)/(\gamma^K-2))$,
which yields the displayed formula by the first literal row. Simultaneous
integrality detects the same denominator, which must divide both $K$ and
$E$; it supplies no independent size estimate. These formulas are not
asserted for the noncoprime projection.

## Additive representatives and actual failures

For the target $m=3$, $D$ is prime to six. Let $n_6(y)$ be the positive
part of a nonzero norm after removing powers of two and three. Under
integer closure, every member of $I=(\beta,\Phi)$ with nonzero norm has
$D\mid n_6(y)$. Thus $0<n_6(y)<D$ is a certificate. This removal of
three is not used for native $5x+1$ controls.

Put $d_{\max}=\max_jd_j$, $\Omega=\alpha^{d_{\max}}\Phi$,
$F=(\alpha-1)\Omega$, and $s=E-K$. Reduce each
$\alpha^aF$, $0\le a<K$, modulo $X^K-2$, and divide the resulting
polynomial by $2X^s-3$. Its dyadic remainder
$R_a=\alpha^aF-\beta H_a$ is a genuine additive member. It sometimes
improves the norm, but uniform improvement is false: for
$(1,1,1,2,2,1,2,3)$, $K=8,E=13,D=1631$, every such remainder has
norm core at least 3449. The profile is $(0,1,1,1,1,0,1,1)$ and
$\gcd(C,D)=1$. A failed small-norm construction is not a failure of
direct divisibility exclusion of that particular rational word.

The dual construction in $\gamma^E=3$ takes all $E$ remainders modulo
$X^K-2$. Changed degrees use
$(u,v)=(1,0),(0,1),(-1,1),(2,-1),(-3,2),(5,-3),(-8,5)$,
$n=uK+vE>0$ after a simultaneous sign change, and
$t^n=2^u3^v$ over $\mathbb Z[1/6]$. A complementary unimodular row
recovers the other relation; together they recover $t^K=2,t^E=3$.
These are legitimate alternative norm consumers. They add no certificates
in the four minimum-five comparison cells in
[[research/g0_cycles/shared_integer_values/cyclic_algebra/calibration|the finite calibration]].

Dividing a mixed difference does not automatically preserve the ideal.
In $S=\mathbb Z[1/6][\alpha,\gamma]$, set
$H=(\Phi(\alpha)-\Phi(\gamma))/(\alpha-\gamma)$.
Its image under $\alpha=\gamma=t$ modulo $D$ is $\Phi'(t)$, not
$\Phi(t)$. The actual $3x-1$ cycle through 17 gives
$c\Phi(t)=0$ but $c\Phi'(t)=81\pmod {139}$, with $t=88,c=-1$.
The $3x+5$ cycle through 187 gives derivative residue
$1901805\pmod {5077565}$. Keeping the full difference retains a factor
$\beta$ in its relative norm; dividing removes the needed membership.
An additional arithmetic hypothesis, not the same closure equation,
would be needed to use the quotient.

The ideal minimum is not automatically its gcd. The exact interface
[[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|L1122]] gives
$I=(\beta,G)$ and $n_{\rm odd}(N(y))=G[I:yA]$, where $G=\gcd(D,C)$.
[[theory/g0_cycles/L1123_repeated_word_norm_masking/_index|L1123's repeated-word
counterexample]] has $G<D$ but ideal minimum $D$, for $(1,2,2)^5$.
It does not refute a restricted primitive coprime supplier.

## Division at the matched root

The word $(1,1,1,3,2,1,2,2)$ has $K=8,E=13,C=12881,D=1631=7\cdot233$,
minimum greater than five, and

$$
F=3-\alpha+\alpha^5-\alpha^6=(\alpha^3-1)Q,
$$

$$
Q=-1+\alpha+2\alpha^2-\alpha^3+\alpha^4+\alpha^5+\alpha^7,
\qquad \beta+2\alpha^5(\alpha^3-1)=1.
$$

Hence $Q=2\alpha^5F+\beta Q\in I$ and $|N(Q)|=233<D$.
Although $7$ divides both $N(\alpha^3-1)$ and $D$, this factor is a
unit at the matched closure root. Norm coprimality would discard a valid
certificate. The same unit-modulo-$\beta$ principle is already used in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|the
additive-representative approach]]; the question here is uniform coverage
of its precisely restricted selector, stated in
[[theory/g0_cycles/L8675_matched_binomial_supplier/_index|L8675]].

The stronger selector without minimum five fails at
$(1,2,1,1,2,2,1,1,1,2,2,1,2,2,3,1,1,2,1,4)$:
$D=5103150191$, $G=1$, $n_6(F)=1600914349568801$, and
$\min x=12837524597/5103150191<5$. No permitted binomial divides $F$.
Products of length at most three of the explicit units $\alpha^d-1$
for proper $d\mid K$, $\alpha^d+1$ when $K/d$ is even, and their
inverses yield 539 normalized states. Only the original word reconstructs
with positive power-of-two coordinates and positive letters. This is a
bounded failed repair, not a result about the full unit group.
