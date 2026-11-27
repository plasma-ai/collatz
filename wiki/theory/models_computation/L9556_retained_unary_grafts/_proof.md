---
name: theory/models_computation/L9556_retained_unary_grafts/_proof
desc: "Complete unary destinations admit arbitrarily costly retained grafts, even after every incoming old component is counted."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# theory/models_computation/L9556_retained_unary_grafts/_proof

***

Use the height interface of
[[theory/models_computation/L9548_escaping_image_depth/_index|L9548]] and
the root-to-leaf decomposition of
[[theory/models_computation/L9555_dyadic_forest_gluing/_index|L9555]].
The normalized inverse map on $(1/3,1)$ is $f(x)=2x$ below $1/2$
and $f(x)=2x/3$ above it. In the coordinate $\log_3(3x)$ it is
rotation by $\log_3 2$. The angle is irrational because powers of two
and three cannot agree. The elementary density of irrational rotations
follows by taking arbitrarily small nonzero increments from the pigeonhole
principle, then successive multiples of these increments.

Choose an initial phase in $(8/9,1)$ avoiding all branch boundaries, and
a time $d\ge n$ with final phase in $(1/2,2/3)$. Such times occur
arbitrarily late. The last inverse letter is $O$, and strict inequalities
give a nonempty open phase cell. There are no consecutive $E$ letters.
This uses the same normalized rotation as L9549, with a different terminal
residue constraint.

Compose the native inverse word with its corrections:

$$v_i=(P_iR-C_i)/Q_i,\qquad
E:(P,Q,C)\mapsto(2P,Q,2C),\quad
O:(P,Q,C)\mapsto(2P,3Q,2C+Q).$$

Here $P_i=2^i$ and $Q_i$ is the corresponding power of three. Set
$Q=Q_d$, $M_0=3^{n+1}$, and impose

$$P_dR-C_d\equiv Q(M_0-1)/2\pmod{QM_0},\qquad R\equiv3\pmod4.$$

These specify one root class modulo $4QM_0$, since $P_d$ is invertible
modulo the odd number $QM_0$. The final congruence implies every preceding
division guard: reducing it modulo an earlier denominator and cancelling
the later power of two gives that earlier guard. It also gives
$u=v_d\equiv(M_0-1)/2\pmod{M_0}$.

Take a closed subcell of positive length inside the open phase cell.
For all sufficiently large dyadic $Y$, the signed corrections are smaller
than all its strict margins. Its scaled interval contains at least $cY$
representatives of the one root class, for some fixed $c>0$.
For each such representative the actual native vertices lie in $[Y/3,Y)$;
$E$ positions lie below $Y/2$, $O$ positions above it, and
$Y/2<u<2Y/3$.

At an $E$ position the next $O$ guard gives $4v_i\equiv1\pmod3$,
so $v_i\equiv1\pmod3$ and no competing odd predecessor exists.
At an $O$ position the even predecessor lies outside $Y$. The terminal
$u$ is $1$ modulo three and above $Y/2$, so it has no old predecessor.
Every possible old predecessor is accounted for: this is the entire old
component, and $h_Y(R)=d$.

Put $r=(4u-1)/3$. It is an integer with $r\equiv1\pmod4$ and
$2Y/3<r<8Y/9$. Its two-step excursion is $r,2u,u$.
The terminal residue gives $3^n\mid r+1$. Writing
$A=(r+1)/3^n$, the values

$$x_i=3^i2^{n-i}A-1,\qquad 0\le i\le n,$$

are positive odd integers below $Y$ and follow the shortcut map to $r$.
Thus $a=h_Y(r)\ge n$. The old root $R>8Y/9$, $R\equiv3\pmod4$
leaves $2Y$ in two odd steps. Hence this complete concatenation escapes,
and its vertices cannot repeat. The excess is
$a+2+d-\max(a,d)=\min(a,d)+2\ge n+2$.

Now include every old component feeding the larger component $C$.
At a nonterminal $O$ position of the unary target, the only added upper
predecessor is $2v_i$. It is $1$ modulo three and has neither predecessor
below $2Y$, so is an upper leaf. At an $E$ position all predecessors
already lie below $Y$. At the terminal $u$, the added predecessor $2u$
has the unique lower predecessor $r$. Above $R$, the final larger root
$s=T(R)$ has only the predecessor $R$. Therefore every old component
other than the unary target enters through $r$.

Let $M$ be the largest old height among lower vertices of $C$. If an
incoming old component attains $M$, its root has at least $d+4$ steps
to the final exit, so $H_C\ge M+d+4$. If only the target attains $M$,
then $M=d$ and the displayed incoming source gives $H_C\ge n+d+4$.
Either case gives $H_C-(M+1)\ge n+3$.

Distinct selected $R$ give distinct larger roots $s=(3R+1)/2$, so the
at least $cY$ selections belong to distinct larger components. All choices
retain one actual dyadic interval. Enlarging it further to
$Y\ge2^{n+d+4}$ makes the displayed source path no longer than
$\log_2Y$; this construction does not contradict a logarithmic global
depth bound and makes no bound on all other incoming paths.
