---
name: theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_proof
title: "Signed transport through actual first-exit fibres"
desc: "A deterministic positive-part contraction retains whole futures and connects finite cancellation certificates to the complete spatial sum."
created: 2026-10-27T11:15:00Z
updated: 2026-10-27T14:04:45Z
---

# Signed transport through actual first-exit fibres

***

Use \(a(x),b(x),g(x)\) and the auxiliary kernel of L5449, with 1
absorbing and with the mask zero at 1. A path with \(u\) up moves has
probability \(g(y)3^{-u}/g(x)\), so its coefficient of \(F(y)\)
after multiplication by \(g(x)\) is \(3^{-u}\). Therefore

\[
g(x)r_m(x)=F(x)-\sum_w3^{-u(w)}F(y_w)
=\sum_n d_{x,m}(n)f(n).
\]

Paths absorbed at 1 contribute zero. This expansion has finite support.
Choose \(K\) above that support and every intermediate auxiliary state.
For \(H\ge K\), the expansion agrees with the finite-height block.

Follow each original integer source to its first actual exit \(z\ge K\),
or to an internal repeat. An internal cycle has \(f_H=0\). Sources
sharing an exit have the same entire future flag, including the flag at that
exit. With \(D_z=\sum_{n:\mathrm{exit}(n)=z}d_{x,m}(n)\),

\[
g(x)r_m^H(x)=\sum_zD_zf_H(z),\qquad
g(x)(r_m^H(x))_+\le\sum_z(D_z)_+=C_m(x,K).
\]

The inequality relaxes the remaining bits freely; it does not assume their
independence. Known exits above \(H\) have bit 1, and relaxing those bits
only weakens the bound. Each original source contributes exactly its one
signed coefficient.

If \(K'\ge K\), follow each old exit to its first new exit or internal
cycle. This groups old coefficients into sums or deletes a group killed by
a cycle. Since \((\sum_i D_i)_+\le\sum_i(D_i)_+\),
\(C_m(x,K')\le C_m(x,K)\). The same argument works for the unbounded
mask, which is invariant at all states and zero on cycles.

## What a uniform construction would imply

If every actual orbit is bounded, the finitely many sources in any one block
have finite maxima. Above their maximum every group is killed, so some
finite \(K\) has \(C_m(x,K)=0\).

Conversely, suppose such a cutoff exists for every \(x\ge2\), with one
fixed \(m\). The unbounded mask would then have
\(h_\infty-P^m h_\infty\le0\) everywhere. The fixed-charge part of
L5979 proves that a nonempty unbounded mask cannot satisfy this inequality.
This proves the stated equivalence. It is a finite-certificate formulation
of the full target, not a smaller keystone.

For the quantitative implication, suppose a zero certificate can always be
chosen with \(K_x\le C(x+1)^\alpha\). At height \(H\), all states
with \(x+1\le(H/C)^{1/\alpha}\) have nonpositive block reward. At the
remaining states, \((r_m^H(x))_+\le h_H(x)\le1/(x+1)\), since
\(P_H^m h_H\ge0\). The number of sampled interior times is at most
the total stopping time. L5449 bounds its mean by \(36\log D\), with
\(D=\lfloor(3(H-1)+1)/2\rfloor\). Uniformly in the starting state,

\[
U_{m,+}(x,H)=O((\log H)H^{-1/\alpha}).
\]

Taking \(H=R^3\) and \(\alpha<3\) gives the claimed critical upper
bound. This pays the complete auxiliary future, including the upper strip.
It does not supply the hypothesized certificates.

## Two exact affine families

For the plus sign and \(m=1\), the coefficients are \(-1/3\) on
\([1,\lfloor x/2\rfloor]\), \(2/3\) on
\((\lfloor x/2\rfloor,x]\), and \(-1/3\) on
\((x,b(x)]\). For \(x\ge8\), the following triples are disjoint.

- If \(x/4<u\le3x/8\) and \(u\equiv2\pmod3\), take
  \((p,u,v)=(2u,u,(2u-1)/3)\). Then \(T(p)=T(v)=u\).
- If \(n\equiv3\pmod8\) and \((8x-5)/9<n\le x\), take
  \((p,u,v)=(n,(3n+1)/2,(9n+5)/8)\). Then
  \(p\to u\to2v\to v\).

Each triple has coefficients \((2,-1,-1)/3\), and therefore zero
contribution for any flag invariant along its displayed paths. In the first
family the two negative sources lie in disjoint subintervals below \(x/2\).
In the second, both lie above \(x\); their residues modulo 3 are 2 and 1,
so the two injective image lists are disjoint. Positive sources are even in
the first family and odd in the second. These facts also prove disjointness
between families. All paths stay at most \((9x+5)/4\).

The number of cancelled positive sources is \(x/18+O(1)\), giving a
literal arithmetic reduction of the raw positive mass by \(x/27+O(1)\).
For the minus sign replace the first congruence by \(u\equiv1\pmod3\),
its upper endpoint by \((3x-4)/8\), and its odd source by \((2u+1)/3\).
In the second use \(n\equiv5\pmod8\), \(n>(8x+5)/9\), and
\(((3n-1)/2,(9n-5)/8)\). The same disjoint cancellation follows.

These families do not close an induction on the residual coefficients.
For example, at \(x=288\) for the plus sign they remove 16 of 144
positive sources; even source 146 remains. Reapplying exactly the same
triples removes nothing further. New matching identities or a controlled
residual construction are needed. No equality between an integer count
and an annealed word law enters the argument.

The [whole-profile construction](_profiles.md) pays the displayed even
source by collapsing every available halving chain at once. Its subsequent
odd-image formula retains the entire residual and exposes a false
smaller-scale positive-cone closure. Those operations do not supply the
all-time upper estimate required by this claim's conditional consumer.
