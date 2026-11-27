---
name: theory/g0_cycles/L13115_admitted_partial_firing_realization/_proof
desc: "A positive potential margin makes a prescribed firing script executable; conductor congruences admit a sufficiently large constant load."
tags: []
sources: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T07:50:00Z
---

# theory/g0_cycles/L13115_admitted_partial_firing_realization/_proof

***

Write $(Mu)_i=p_i u_{i+1}-g u_i$. Its cyclic inverse has entries

$$
(M^{-1}B)_i=\frac1D\sum_{j=0}^{K-1}
g^{K-1-j}2^{\sum_{r=0}^{j-1}e_{i+r}}B_{i+j}.
$$

They are positive. The shift $v_i=u_{i+1}$ identifies $Lv=Mu$.
The maximum stable potential in original coordinates is

$$M^{-1}(p-\mathbf1)=\mathbf1+(g-1)x,$$

because $M\mathbf1=p-g\mathbf1$ and $Mx=\mathbf1$.

## An executable-script lemma

Let $C,n$ be nonnegative integer vectors and $C'=C-Ln\ge0$. Suppose

$$L^{-1}C'>L^{-1}(p-\mathbf1)$$

componentwise. Then the prescribed counts $n$ can be executed legally.

Starting at $C$, greedily fire any eligible site with positive remaining
count. Let $r$ be the remaining counts and $B$ the current charge.
Then $C'=B-Lr$. If the procedure is stuck while $r$ has nonempty proper
support, choose $i$ with $r_i>0$ and $r_{i-1}=0$. Because the site is
blocked, $B_i<p_i$, giving

$$C'_i=B_i-p_i r_i<0,$$

a contradiction. If $r$ has full support, being stuck makes all of $B$
stable. But

$$L^{-1}B=L^{-1}C'+r>L^{-1}(p-\mathbf1),$$

contrary to $0\le B\le p-\mathbf1$ and positivity of the inverse.
Each firing decreases the integer total of remaining counts, so the
procedure terminates at the prescribed charge. It may equivalently fire
an eligible site in a bulk of
$\min(r_i,\lfloor B_i/p_i\rfloor)$ unit firings. This rule remains legal
also for a one-site graph, where the returned chips only help eligibility.

## Admission of a constant load

Let $X=cx$ be the integral source in the statement. The inverse formula
shows $c\mid D$. Thus $c$ is odd and coprime to $g$. The source rows
show that the common divisor of $c$ with $X_i$ is independent of $i$;
minimality of $c$ then gives $\gcd(X_i,c)=1$ at every phase.

Given the admitted target $y$ and heights $H$, put

$$\sigma_i=2^{H_i}-1,\qquad u_i=2^{H_i}y_i-x_i.$$

The relation between $e,f,H$ gives $Mu=\sigma$. Hence $u\ge0$ by
the positive inverse, and $cu$ is integral by the target's admission.
Choose the unique residue $q_0\pmod c$ satisfying

$$q_0 X_0\equiv cu_0\pmod c.$$

This makes $(q_0x-u)_0$ integral. All other phases are integral too:
$M(q_0x-u)=q_0\mathbf1-\sigma$ is integral, so propagating from one
integral phase introduces only powers of two into denominators, whereas
the definition also bounds each denominator by the odd number $c$.

Raise every height by the same integer $t\ge0$. This preserves the
literal target and gives

$$u^{(t)}=2^t(u+x)-x,\qquad
\sigma^{(t)}=2^t(\sigma+\mathbf1)-\mathbf1.$$

Since $u+x>0$, choose $t$ with

$$u^{(t)}>\mathbf1+(g-1)x.$$

Now choose a nonnegative integer $q$ in the class

$$q\equiv2^t(q_0+1)-1\pmod c$$

large enough that $qx-u^{(t)}\ge0$. This vector is integral by the
same denominator argument. In $L$ coordinates set

$$n_i=qx_{i+1}-u^{(t)}_{i+1}.$$

Then $n$ is nonnegative integral,
$q\mathbf1-Ln=\sigma^{(t)}\ge0$, and the executable-script lemma
applies by the choice of $t$. This proves the asserted realization.

Any pair of words of the same length and total has such an integer height
profile: integrate $H_{i+1}-H_i=f_i-e_i$ around the cycle and add a
constant to make its minimum nonnegative. All choices of that constant
are absorbed into the common lift.

## Scope and controls

The class of $\mathbf1$ in $\mathbb Z^K/L\mathbb Z^K$ has order exactly
$c$, since $L^{-1}(q\mathbf1)$ is integral exactly when $c\mid q$.
Varying the constant load therefore reaches only the subgroup generated
by this class. For an ordinary source $c=1$, there is no extra residue
class or weakened admission condition.

The script depends on the already-supplied target $y$. The theorem does
not find a strict target, specify a successful target-free firing order,
or prove cycle exclusion. Its multiplier-five specialization preserves
the admitted $17\to13$ minimum repair. Positive $3x-1$ cycles and
negative $3x+1$ cycles are outside its positive unit-forcing hypotheses.
