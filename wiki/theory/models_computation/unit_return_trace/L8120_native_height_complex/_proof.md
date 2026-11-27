---
name: theory/models_computation/unit_return_trace/L8120_native_height_complex/_proof
title: "Literal unit addition on the native height complex — proof"
desc: "An integral native-fiber chain map has a lattice-derived monomial trace and an explicit vanishing finite-height trace."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Literal unit addition on the native height complex — proof

***

## Firing conventions and least action

Indices are cyclic modulo \(r\ge1\). Let \(m\ge3\) be odd, let the integer thresholds satisfy \(Q_i\ge2\), \(\gcd(m,\prod_iQ_i)=1\), and put

\[
 (Lv)_i=Q_iv_i-mv_{i-1},\quad D=\prod_iQ_i-m^r>0,\quad
 b=Q-\mathbf1,\quad x=L^{-1}\mathbf1,\quad
 S=\prod_i\{0,\ldots,Q_i-1\}.
\]

A legal firing of site \(i\) consumes \(Q_i\) chips there and emits \(m\) at site \(i+1\). A source is an ordinary nonnegative integer vector. Its stabilization and odometer are denoted \(\operatorname{stab}(s)\) and \(u(s)\). Write \(\tau(c)=\operatorname{stab}(c+\mathbf1)\).

The inverse of \(L\) is strictly positive: expand the geometric series for the cyclic matrix with entries \(m/Q_i\); its \(r\)-th power is \(m^r/\prod Q_i<1\) times the identity. Consequently \(\ell=L^{-t}\mathbf1>0\). Each firing decreases \(\ell^t s\) by one, proving termination.

Least action is integral and elementary. If a nonnegative integer script \(z\) ends coordinatewise below the thresholds, no legal sequence can first exceed it at a site: just before that firing, the site's own count is \(z_i\), its incoming count is at most \(z_{i-1}\), and its chips are at most the proposed stable endpoint, a contradiction. The proposed endpoint need not be nonnegative. Comparing two complete legal scripts in both directions proves confluence. Adding chips cannot reduce the odometer; stabilizing in stages adds odometers.

If \(dx\) is integral, the script \(dx\) from \(b+d\mathbf1\) ends at \(b\). Its actual odometer \(u\le dx\). If its stable endpoint is \(f\), then \(L(dx-u)=f-b\le0\), so positivity of the inverse gives \(dx-u\le0\). Thus \(u=dx\) and the return is legal. Conversely any return from that source to \(b\) forces the odometer \(dx\). The least return input is therefore the least common multiple of the denominators of the rational coordinates of \(x\).

## Stable fibers and native inputs

The following elementary stable-fiber construction is included so that no unavailable reference is a premise.
Let \(d\) clear \(x\), let \(R_{\mathrm{rec}}\) be the periodic states of \(\tau\), and put \(T_{\mathrm{tr}}=S\setminus R_{\mathrm{rec}}\). In this subsection abbreviate them by \(R,T\), and put \(F(c)=b-c\).

### One periodic representative per lattice class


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

### The native-input bijection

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

### Complements and the order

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

### No representative is skipped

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


## Weighted integral chain complex

Let \(\Phi(t)=\operatorname{stab}(t)\), \(h(t)\) its odometer, for native
\(t\in\{0,\ldots,m-1\}^r\). The preceding argument gives consecutive stable-fiber
edges

\[
 U_t=b-\Phi(t),\quad V_t=\Phi((m-1)\mathbf1-t),\quad
 w_t=\mathbf1+h(t)+h((m-1)\mathbf1-t),\quad U_t-V_t=Lw_t.
\]

Every fiber is a path, with one recurrent top and one bottom. There are
\(|S|\) vertices, \(m^r\) edges and \(D\) components. Each step is a positive
integer vector. It is a stable-state relation, not an assertion that a
stable source can fire unaided.

Over \(R=\mathbb Z[t_0,\ldots,t_{r-1}]\), put

\[
 N_1=\bigoplus_t Re_t,\quad N_0=\bigoplus_{c\in S}R[c],\qquad
 \partial e_t=[U_t]-t^{w_t}[V_t].
\]

Eliminating the upper vertex on each path is monic and integral. Thus
\(\partial\) is injective and \(H_0(N)\) is free on one bottom generator
per lattice class. No integer or determinant is inverted. Exponents retain
whole firing counts and all their residues modulo \(2^j\).

Define the literal unit map on vertices by

\[
 T_0[c]=t^{u(c+\mathbf1)}[\tau c].
\]

For an edge \(U-V=Lw\), write \(u_U=u(U+\mathbf1)\), \(u_V=u(V+\mathbf1)\).
The script \(w+u_V\) is a stable upper script from \(U+\mathbf1\), so
least action gives \(u_U\le w+u_V\). Therefore
\(\tau U-\tau V=L(w-u_U+u_V)\), with a nonnegative script: the images are
in the same order in the next fiber. If their unique path has edges
\(e_0,\ldots,e_{a-1}\) and steps \(w_0,\ldots,w_{a-1}\), set

\[
 T_1e=t^{u_U}\sum_{j=0}^{a-1}t^{w_0+\cdots+w_{j-1}}e_j.
\]

The empty path gives zero. All exponents are nonnegative. Telescoping gives
\(\partial T_1e=t^{u_U}[\tau U]-t^{w+u_V}[\tau V]=T_0\partial e\).
This proves boundary commutation with no implicit carrier or phase reset.

### Independent trace

On \(H_0\), the map translates class by \([\mathbf1]\). If that class is
nonzero there are no diagonal entries. If it is zero, each bottom generator
maps to itself with exponent exactly \(x\), by balance. Hence

\[
 \operatorname{tr}(T\mid H_0)=D\,t^x\,\mathbf1_{\{x\in\mathbb Z^r\}}.
\]

This derives the trace from the quotient lattice and monic elimination,
not from an assumed enumeration of fixed stable states. Trace additivity
holds for the split finite free \(R\)-complex.

The edge trace is zero. Off a unit return the fiber changes. At a unit
return least action gives \(u(c+\mathbf1)\le x\), so \(\tau c\) is higher
than \(c\), strictly higher for every transient state. Every lower endpoint
of an edge is transient. The image path cannot include the original edge.
## Whole-height boundary

For an integer \(H\ge0\) take

\[
 R_H=R/(t_0^{H+1},\ldots,t_{r-1}^{H+1}).
\]

Basis exponents are \(v\in[0,H]^r\cap\mathbb Z^r\). Discarded monomials
form a subcomplex since differentials and the unit map add nonnegative
exponents. This is a relative quotient; it does not assume that the upper
boundary stays inside the unquotiented box.

The integer ranks of \(N_0,N_1,H_0\) are
\(|S|(H+1)^r,m^r(H+1)^r,D(H+1)^r\). Split exactness survives the quotient.
At a unit return, the homology map shifts \(v\) to \(v+x\), or to zero on
exit. Its ordinary integer trace is zero at every finite \(H\), because
\(x>0\). A rational unit input changes class; after \(d\) inputs the shift
is \(dx>0\), again with ordinary trace zero.

Set \(a_i=\min(x_i,H+1)\), \(b_i'=\max(H+1-x_i,0)\). The exit contribution
through exactly the nonempty set of faces \(J\) is

\[
 D\prod_{i\in J}a_i\prod_{i\notin J}b_i'.
\]

The sum is \(D((H+1)^r-\prod_i b_i')\). For a cleared return replace \(x\)
by \(dx\). Entering and exiting boundaries of the truncated shift/backshift
commutator have equal rank, so their signed traces cancel.

At \(H=\max x_i\), the totals are 1 for the terminal, 1,767,249 and 254,175
for the production-five cycles, and 61,247,959,230,471,062,193,619 for
threshold 10. Every face subset, including intersections, is retained in
the generated `native_complex.json`. These are integer odometer heights, distinct from
the FIFO DAG's longest-path height.

**Limitation.** equating formal trace \(Dt^x\) with finite-height ordinary
trace would contradict every real control. The boundary is known and
nonzero, not an omitted zero term.

## Verification standing

Author-recorded mathematics. All exact finite checks are rerunnable from the retained evidence. They are not independent review; no unexamined paper is used as a premise.
