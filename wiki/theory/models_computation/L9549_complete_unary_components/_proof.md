---
name: theory/models_computation/L9549_complete_unary_components/_proof
desc: "Every prescribed finite height occurs as a whole unary escaping component at a dyadic cut, including native signed controls."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T08:50:00Z
---

# theory/models_computation/L9549_complete_unary_components/_proof

Write $E(t)=2t$ and $O(t)=2t/a$, and consider

$$f(t)=\begin{cases}2t,&t<1/2,\\2t/a,&t\ge1/2\end{cases}
\qquad(1/a\le t<1).$$

In the coordinate $u=\log_a(at)$ this is rotation by
$\theta=\log_a2$. This number is irrational because $a$ is odd and
at least three. Choose $t_0>2/a$ with $f^n(t_0)>1/2$, avoiding the
finitely many branch boundaries. Such a choice has an open interval:
the initial arc has length $1-\theta$, and the inverse image of the
terminal arc has length $\theta$. Their interiors could be disjoint
only if they were exact complements. Matching their endpoints would
give $(n+1)\theta\in\mathbb Z$, which is impossible.

Choose an open phase cell within this intersection, and let its $n$
inverse letters be $E,O$. Their actual native composition has rows

$$v_i=(P_i v_0-C_i)/Q_i,\quad P_i=2^i,\quad Q_i=a^{\#O\text{ before }i},$$

with exact updates

$$E:(P,Q,C)\mapsto(2P,Q,2C),\qquad
O:(P,Q,C)\mapsto(2P,aQ,2C+cQ).$$

Impose $P_nv_0\equiv C_n\pmod{aQ_n}$. Since $P_n$ is invertible
modulo $aQ_n$, this is one residue class. It makes every preceding
division by $a$ integral: reducing the final congruence modulo an
earlier denominator and cancelling the intervening power of two gives
that earlier guard. It also makes $v_n\equiv0\pmod a$.
Impose $v_0$ odd as well, giving one compatible class modulo $2aQ_n$.

Take a closed subinterval of positive length inside the chosen open
phase cell. For sufficiently large dyadic $Y$, this smaller interval
multiplied by $Y$ contains a representative of this class. The finitely
many fixed signed corrections $C_i/Q_i$ cannot cross any strict
phase boundary once $Y$ is sufficiently large. Thus all actual $v_i$
are in $[Y/a,Y)$, $v_0>2Y/a$ and $v_n>Y/2$. Enlarge $Y$ if
necessary so that even for $c=-1$ the odd root has
$(av_0+c)/2\ge Y$.

At an $O$ position, $v_i\ge Y/2$, so the even predecessor is outside
the interval and the integral odd predecessor is the only one. At an
$E$ position, the even predecessor exists. Suppose the next $O$ occurs
after $j\ge1$ consecutive $E$ steps. Its guard forces
$2^{j+1}v_i\equiv c\pmod a$. A competing odd predecessor at $v_i$
would force $2v_i\equiv c\pmod a$, and hence $a\mid2^j-1$.
The phase word has $j\le\lfloor\log_2a\rfloor$, so
$0<2^j-1<a$, a contradiction. If instead the word ends after those
$E$ steps, $v_n\equiv0\pmod a$ makes all their previous values
zero modulo $a$, again excluding the odd predecessor.

Finally $v_n>Y/2$ excludes an even predecessor, and $v_n\equiv0\pmod a$
excludes an odd one. The odd root exits in one step. Every possible
native predecessor has now been checked, so this is the whole escaping
component. Its vertices cannot repeat because a repeated vertex would
be on a cycle and could not exit. It has exactly $n+1$ vertices and
root height $n$. When $a=3$, $t_0>2/3$ makes the first letter $O$;
its guard ensures the root is a unit modulo three.

Since $n+1<2^{n/K}$ for all sufficiently large $n$ and each fixed
$K>0$, the proposed uniform exponential volume floor fails.

## Scope and controls

The construction selects a large ordinary CRT representative and retains
its actual dyadic height. It proves no chain longer than every constant
multiple of $\log Y$, no failure of maximal-image pressure, and no
characteristic hard-factor floor. These are native inverse words, not
the mechanical factors of the hard-factor sketch. The construction works
for $3x-1$ and $5x+1$ too, while their cycles remain elsewhere in the graph.
