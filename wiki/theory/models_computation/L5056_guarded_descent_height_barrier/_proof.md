---
name: theory/models_computation/L5056_guarded_descent_height_barrier/_proof
desc: The budget (c+2/3)/a limits inverse divisions inside a height window and yields sharp peaks on explicit CRT families.
tags: []
sources: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5056_guarded_descent_height_barrier/_proof

***

Let a finite path from $n$ to $m<n$ have maximum $M$. Cancel inverse
steps immediately followed by forward steps. This removes vertices and
leaves a forward prefix of length $i$ followed by inverse letters.
If $M<Y$, the prefix cannot reach the first odd-run peak, so $i<h$.
Its endpoint has affine expression $a_0n+c_0$, with

$$a_0=(3/2)^i,\qquad c_0=a_0-1.$$

Track the expression $an+c$ through the inverse suffix. By
[[theory/models_computation/L5053_guarded_descent_valuation_barrier/_index|L5053's
valuation lemma]], at every prefix containing $d\leq k+i$ letters
$U$ or $V$ one has $c\geq0$ and $a\geq c+1$. Thus descent requires
the suffix to cross $d=k+i$. These conclusions use exact divisibility
at the individual integer $n$, not just a formal affine word.

Put $\theta=(c+2/3)/a$. Direct substitution gives

$$\theta_P=\theta,\qquad
\theta_U=\theta_V=\theta-\frac{1}{6a}.$$

Before the threshold, $an+c\leq M$ and $c\geq0$ imply
$a\leq M/n$, while $\theta>0$. Its initial value is
$1-(1/3)(2/3)^i<1$. If $d=k+i>0$, evaluate at the prefix with exactly
$d$ divisions. Each of these divisions occurred with $a\leq M/n$,
and therefore

$$0<\theta_d\leq\theta_0-\frac{dn}{6M}<1-\frac{dn}{6M}.$$

It follows that $M>dn/6\geq kn/6$. For $k=0$ the desired alternative
is trivial. Splitting according to $M\geq Y$ or $M<Y$ proves
$M\geq\min(Y,kn/6)$. No bound on the number of $P$ letters or the
total inverse length was used.

Since $n\geq2^h-1$,

$$\frac Yn=\left(\frac32\right)^h+
\frac{(3/2)^h-1}{n}\leq\frac{3^h-1}{2^h-1}=:R_h.$$

Thus $k\geq\lceil6R_h\rceil$ forces $M\geq Y$. For any $h$, choose
an integer $K\geq\lceil6R_h\rceil$ and use CRT to impose

$$3^K\mid n,\qquad
n\equiv2^h q_A-1\pmod{2^{h+2}},\qquad
q_A=\begin{cases}1&h\text{ odd},\\3&h\text{ even}.\end{cases}$$

Positive solutions exist, have $v_2(n+1)=h$, and satisfy
$Y\equiv2\pmod4$. The
[[theory/models_computation/L5054_odd_run_reflection/_index|reflection]]
has maximum exactly $Y$. The lower bound shows that this is the minimum
over all descent paths. Its ratio to $n$ exceeds $(3/2)^h$.

For the diagonal CRT family, $h,k\geq H$, and
$Y/n>(3/2)^h\geq H/6$, so the same lower bound gives $M\geq Hn/6$.
There is also a useful small-height strengthening when $H\geq5$.
Below $4n$, the component of $n$ consists only of possible vertices in

$$\{n,S(n),S^2(n),S^3(n),U(n),U^2(n),U^3(n),U^4(n)\}.$$

Indeed the first three forward successors are odd, have residue 2 modulo
3, and their $V$ predecessor retraces. Their $P$ predecessors exceed
$4n$, and the fourth forward successor exceeds $4n$. The first four
$U$ successors are divisible by 3 and 4, their forward edges retrace,
their $P$ successors exceed $4n$, and the fifth $U$ successor exceeds
$4n$. At $n$ there is no $V$ predecessor. This checks closure under
every edge below the cutoff. All listed vertices are at least $n$,
proving $M\geq4n$.

This is an obstruction to inexpensive certificates, not a convergence
proof. The literal plus-map affine constants determine the budget; the
nonzero native control basins are not subject to a universal descent
assertion anywhere in the argument.
