---
name: theory/models_computation/cyclic_firings/L5772_native_cube_successor/_proof
desc: An elementary recurrence count, reverse stabilization, and least action prove the native bijection and exact successor.
tags: []
sources: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---
# theory/models_computation/cyclic_firings/L5772_native_cube_successor/_proof

***

Write \(x=L^{-1}\mathbf1>0\), and choose \(d\ge1\) with \(dx\) integral.
All stabilizations and least-action comparisons use
[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770]].
Let \(R\) be the periodic states of \(\tau\).

## One periodic representative per lattice class

Every integer class has a nonnegative representative: add a large multiple
of \(d\mathbf1=L(dx)\). Stabilizing gives a stable representative. Iterating
\(\tau^d\) stays in its class and, on a finite set, reaches a periodic
state. Such a state is also periodic for \(\tau\).

If periodic \(c'=c+Lz\) share a class, choose a sufficiently large common
multiple \(k\) of their periods so that \(kx\pm z\ge0\). Their returning
odometers are \(kx\), by balance and invertibility. From \(c'+k\mathbf1\),
the script \(kx+z\) ends at \(c\); least action gives \(kx\le kx+z\).
The reverse comparison gives \(kx\le kx-z\). Thus \(z=0\).

The quotient has exactly \(D=\prod Q_i-m^r\) classes. An elementary
presentation proof avoids any general network theorem. The determinant
of \(L\) is \(D\); its adjugate shows that \(D\) annihilates the quotient.
Since \(\gcd(m,D)=1\), multiplication by \(m\) is invertible there.
The column relations \(Q_i[e_i]=m[e_{i+1}]\) show that \([e_0]\) generates
the quotient and has order dividing \(D\). Conversely, set \(w_0=1\)
modulo \(D\) and \(w_{i+1}=m^{-1}Q_iw_i\). The cyclic consistency follows
from \(\prod Q_i=m^r\) modulo \(D\). These weights annihilate every
column of \(L\) and give a surjection to \(\mathbb Z/D\) sending
\([e_0]\) to 1. This includes the trivial quotient \(D=1\).

Therefore \(|R|=D\) and \(|T|=\prod Q_i-D=m^r\). The restriction of
\(\tau\) to \(R\) is translation by \([\mathbf1]\) on this quotient.
In particular its cycles have length equal to the order of that class,
namely the least \(d\) for which \(dx\) is integral.

## The native-input bijection

For \(t\in C_m=\{0,\ldots,m-1\}^r\), write
\(\Phi(t)=t-Lh(t)\). Reverse a complete legal execution from \(t\)
to \(c=\Phi(t)\). A reverse firing of original type \(i\) consumes \(m\)
at site \(i+1\) and emits \(Q_i\) at site \(i\). Reversing the actual
sequence is legal and ends at \(t\), which is stable in this reverse
network because \(t_i<m\).

Two native inputs with the same image would thus give two reverse
stabilizations of the same state. Least action proves equality of their
odometers and endpoints, giving injectivity.

A recurrent \(c\) cannot occur in the image. A forward returning word
from \(c+k\mathbf1\) to \(c\) reverses to a legal word from \(c\) to
\(c+k\mathbf1\). Monotonicity allows indefinite repetition in the reverse
network. A complete reverse upper script would bound every such word
by least action, a contradiction. Hence the image lies in \(T\).
The equal finite cardinalities prove surjectivity.

It follows also that a stable state is transient exactly when its reverse
network halts. The forward direction follows from the inverse native
word; the reverse direction follows from the preceding recurrent-state
obstruction.

## Complements and the order

The native complement induces
\(G(\Phi(t))=\Phi((m-1)\mathbf1-t)\). It is an involution and its unique
fixed point is \(\Phi(((m-1)/2)\mathbf1)\). For \(m=3\) this point is
\(\mathbf1\), which is already stable.

Let \(c-c'=Lz\) for stable states in the same class. If \(z_i>0\), then

\[
 Q_i z_i-mz_{i-1}=c_i-c'_i\le Q_i-1
\]

forces \(z_{i-1}>0\), hence positivity at every site. Applying the same
argument to \(-z\) handles a negative coordinate. Thus every nonzero
integer difference script has one strict sign, giving the total order.

For \(d=F(c)=b-c\in T\), let \(t\) be its unique native input and
\(h=h(t)\). Let \(h'=h((m-1)\mathbf1-t)\). Direct balance gives

\[
 G(d)=c-L(\mathbf1+h+h').
\]

Thus \(H(c)=G(F(c))\) is a strictly lower stable representative.

## No representative is skipped

Suppose \(c'=c-Lw\) is any lower stable representative. Then
\(w\ge\mathbf1\). Put \(v=w-\mathbf1\) and \(d=F(c)\). Since
\(L\mathbf1=Q-m\mathbf1\),

\[
 d+Lv=(m-1)\mathbf1-c'\le(m-1)\mathbf1.
\]

This is a reverse stabilizing upper script. Its proposed endpoint may
have negative coordinates; the first-overfiring comparison uses only
the upper threshold bound, so every legal reverse firing count is
bounded by \(v\). A maximal legal reverse sequence is finite and
therefore ends stably, with odometer \(h\le v\) and actual native
terminal vector \(t=d+Lh\in C_m\).

Starting from \((m-1)\mathbf1-t\), the nonnegative forward script \(v-h\)
ends at \(c'\), so its legal odometer \(h'\le v-h\). Consequently

\[
 \mathbf1+h+h'\le w.
\]

The constructed successor cannot skip a lower stable representative.
Conversely, the existence of any lower representative has just proved
that \(F(c)\) is reverse-halting and hence transient. Thus failure of
\(F(c)\in T\) characterizes the bottom of the fiber.

The positive potential \(\ell^t c\), \(\ell^tL=\mathbf1^t\), drops by
at least \(r\) on every successor step; alternatively the stable box is
finite. The operation therefore visits the whole fiber.

Finally, its highest state is the unique recurrent representative.
If recurrent \(c\) had a higher \(c'=c+Lz\), \(z\ge\mathbf1\), a large
return script \(kx-z\ge0\) from \(c+k\mathbf1\) would end stably at
\(c'\). Least action would give \(kx\le kx-z\), a contradiction.

## Verification standing

All deductions are author-recorded. The native parametrization and
successor use the exact finite lattice and actual complete executions;
they assert nothing about a density or an arbitrary 2-adic trajectory.
They hold for the positive multiplier-five controls. Their generality is
a scope qualification, not an exclusion theorem.
