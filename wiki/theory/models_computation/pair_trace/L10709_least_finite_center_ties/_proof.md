---
name: theory/models_computation/pair_trace/L10709_least_finite_center_ties/_proof
desc: "Minimality of the finite real center gives congruences, backward maximality and an exact finite critical mask."
tags: []
sources: []
created: 2026-10-29T01:50:00Z
updated: 2026-10-29T01:50:00Z
---

# theory/models_computation/pair_trace/L10709_least_finite_center_ties/_proof

Use the positive shortcut map. A repeating orbit is bounded. A nonrepeating
positive integer orbit eventually leaves every finite set, so an unbounded
orbit tends to infinity. The reciprocal bound L6000 and the argument of
L10706 give its finite center $Z(j)$ and $\lambda_n(j)\to\infty$.
A bounded orbit is eventually periodic; over a period its positive carry
forces the coefficient to be strictly less than one. Its $\lambda_n$ tends
to zero and its $\theta_n$ tends to infinity. Thus finite-center sources are
exactly the divergent sources under the stated premise.

The centers are nondecreasing, since an odd input adds $1/(3\lambda_n)$
to $\theta_n$, and an even input leaves it unchanged. Hence $Z(j)\ge j$.
Fix any finite center $Z(q)$. A smaller center can come only from an integer
$j\le Z(q)$, so the minimum $Z_*$ is attained and its tie set $T_*$ is
finite and nonempty.

Reanchoring to an actual orbit endpoint gives

$$
Z(x_k(j))=\lambda_k(j)Z(j).                                   \tag{1}
$$

For a tie $j$, minimality and $Z_*>0$ imply $\lambda_k(j)\ge1$.
For $k>0$, equality is impossible because $3^{o_k}=2^k$ is impossible.
Consequently $j$ is odd: an even first input would give $\lambda_1=1/2$.
Its next input is odd too, since an odd-even prefix gives $\lambda_2=3/4$.
Thus $j\equiv3\pmod4$. If $j\equiv2\pmod3$, the positive odd preimage
$p=(2j-1)/3$ would have $Z(p)=(2/3)Z_*<Z_*$, a contradiction.
It follows that $j\equiv3$ or $7\pmod{12}$.

More generally, if $T^r(q)=x_k(j)$, then (1) gives
$\lambda_r(q)Z(q)=\lambda_k(j)Z_*$. This endpoint has a divergent tail,
so $Z(q)$ is finite and at least $Z_*$. Division proves
$\lambda_r(q)\le\lambda_k(j)$. This is a comparison with actual preimages;
it gives no independent upper bound on $\lambda_k(j)$.

Every positive canonical source $s\equiv2\pmod3$ has the positive odd
preimage $p=(2s-1)/3$, with $Z(s)=(3/2)Z(p)$ whenever either center is
finite. Conversely each tie $j$ is odd, so $T(j)$ is canonical with center
$(3/2)Z_*$. The odd branch is injective. This proves the least canonical
center and tie-set assertions.

At fixed cut $z_*$ only the finitely many canonical integers $s\le z_*$
can belong to the mask. Each member of $S_*$ survives forever. Every other
candidate has limiting center greater than $z_*$, or infinite, and exits
after a finite time. Taking the maximum of these finitely many exit times
shows that the complete mask is exactly $S_*$ after some $n_0$.
The identical finite-support argument shows eventual emptiness at every
fixed $z<z_*$.

For a tie, apply L10707 at the endpoint $x_n(s)$. Its center is
$\lambda_n(s)z_*$ by (1), so

$$
e_n=\lambda_nz_*-x_n=\sup_K\phi_K(x_n).
$$

The sequence $\phi_K(x_n)$ is strictly increasing. Hence every finite term
is strictly below $e_n$, and no finite endpoint-window bank activates.
Each positive orbit has infinitely many even inputs: an infinite odd tail
would require arbitrarily high powers of two to divide one fixed $x+1$.
If there were only finitely many even-odd-odd patterns, after some even input
every odd run would have length at most one. This would give
$o_n\le n/2+O(1)$ and
$\lambda_n\le O(1)(\sqrt3/2)^n\to0$, a contradiction.
At each even-odd-odd starting point, the first two subsequent odd injections
in the endpoint's center sum contribute $2/3+4/9=10/9$.
There are further odd inputs, so $e_n>10/9$.

Finally L10706 gives
$A_{n+1}=\kappa A_n+d(O_n-E_n)-aX_n$. For $n\ge n_0$ there are no exits,
so the discounted current satisfies the exact identity

$$
\sum_{n=n_0}^{H-1}\kappa^{H-1-n}d(O_n-E_n)
=A_H-\kappa^{H-n_0}A_{n_0}.                                  \tag{2}
$$

In the particular fixed-cut partition into paid and unpaid atoms, every
surviving atom is unpaid, so paid transitions and activation deposits also
vanish. If $UU_n=A_{n+1}-A_n$ denotes its undiscounted unpaid increment,
then $d(O_n-E_n)=UU_n+(1-\kappa)A_n$. Dropping the second term is not (2).

No singleton conclusion has been used or proved. A functional of the
surviving population may still use relations among its ties, their full
histories, and the values of all finite windows. At a moving query
$z_n=\theta_n(s)$ based on a tie, the eventual mask is a subset of $S_*$,
but its own slack is zero and its $K=0$ bank equals its weight. The moving
query debit therefore remains; the fixed-cut disappearance of paid terms
does not apply to that different identity.

Positivity of the ordinary integers supplies finite support, actual odd
preimages and the strict positive carry. The minus cycle $5,7,10$ has a
decreasing center, so this argument does not apply to it. For $5x+1$ the
three-map reciprocal premise and fair factor are not supplied; in particular
its fair factor exceeds one. Neither control yields an exclusion from this
conditional statement.
