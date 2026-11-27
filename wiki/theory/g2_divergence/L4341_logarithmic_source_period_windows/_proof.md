---
name: theory/g2_divergence/L4341_logarithmic_source_period_windows/_proof
title: Logarithmic windows for an odd source-period image — proof
desc: |
  Exact argument, full coefficient accounting and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Logarithmic windows for an odd source-period image — proof

***

All positions in this proof are relative to the anchor y. The E and C maps
are \(z\mapsto3z/2\) and \(z\mapsto(z+1)/2\). Let
\(\epsilon_t=z_t\bmod2\), \(H=\lfloor\log_2y\rfloor+1\), and
\(N=2^{n-1}\). Inspect states far enough to read the short words starting
at positions through S; the final word uses at most n-1 extra branch steps.

## Repeated words give simultaneous source-null circuits

If u<v have the same branch word of length n-1, put d=v-u and let e count
E branches between them. For local prefixes \((a_t,E_t)\), equality of
the short words gives \(3^ea_{u+j}=a_{v+j}\) for every j<n. In weighted
coordinates \(w_t=2^{S-t}v_t\), the two-term vector

\[
 k(u,v)=3^ee_u-2^de_v
\]

cancels every source row \((2^{S-t}a_{t+j})_t\). Its normalized periods are

\[
 D_j(u,v)=3^ez_{u+j}-2^dz_{v+j}\equiv\epsilon_{u+j}\pmod2.
\]

These periods are negative affine deposits across d actual branches, so are
independent of y while the finite branch word is fixed. Their absolute values
are at most \(3^d\le3^S\). Its exact original coefficient cost is
\(2^{S-u}(3^e+1)\).

Thus n independent early n-bit parity columns, each with a later matching
length-(n-1) word, give the required odd period determinant.

## Failure of span forces finitely many periodic stretches

Suppose these eligible early n-bit columns fail to span \(\mathbb F_2^n\).
A nonzero row \(b=(b_0,\ldots,b_{n-1})\) annihilates them all. Only the
last occurrence of each length-(n-1) word in positions 0,...,S can be
ineligible. There are at most N exceptions. On at most N+1 intervening
intervals of row positions the recurrence

\[
 \sum_{j=0}^{n-1}b_j\epsilon_{u+j}=0
\]

holds. Trim its zero end coefficients. Both remaining end coefficients are
one, so the recurrence has an invertible finite-state transition. Its state
space has at most N elements. Every finite recurrence stretch therefore
extends to a periodic binary sequence of period at most N. The order-zero
case forces zero bits and has period one. An interval starting at a, of
length ell, contains at least ell actual periodic branch bits starting at
a+l for some \(0\le l\le n-1\).

## Integrality bounds a noncyclic periodic stretch

A q-periodic branch block has period map

\[
 w\longmapsto(Aw+B)/2^q,\qquad A=3^e,\quad |B|\le3^q,
 \quad D=2^q-A\text{ odd and nonzero}.
\]

If k whole periods are realized, the integer period-map identity, reduced
modulo \(2^{kq}\), gives \(2^{kq}\mid Dw-B\). For example this follows
by subtracting the rational fixed point B/D; D and A are odd units modulo
every power of two. If \(Dw-B=0\) and one whole period is present, the
actual state repeats after q steps, an actual cycle. Otherwise

\[
 kq\le\log_2|Dw-B|\le\log_2(w+1)+q\log_2 3.
\]

After an unfinished period, a noncyclic stretch of period q<=N has length
at most \(\log_2(w+1)+3N\). A stretch shorter than one period already
satisfies the bound and entails no cycle exception.

For positive ternary states, \(z_t+1\le(3/2)^t(y+1)\) and
\(\log_2(y+1)\le H\). The recurrence interval above therefore has

\[
 \ell\le H+a+(n-1)+3N.
\]

Including its following exceptional position gives
\(a_{\mathrm{next}}\le2a+K\), where \(K=H+n+3N\). Starting at zero
and using at most N+1 intervals, the whole row range has length strictly
less than \(2^{N+1}K\). This contradicts S=S*. Unless the actual short
cycle alternative has occurred, the eligible columns span. Selecting n of
them and their later matches proves the occurrence assertion.

This is a same-integer argument at every anchor. It needs neither a pd-gap
bound nor a return-time bound for a prescribed word. For a divergent orbit
the cycle alternative is excluded. In particular it applies at each original
bounded-depth pd anchor. For fixed n the support is \(O_n(\log(y+1))\).

## The fully paid zero bank

Let D be the resulting n by n odd period matrix, \(\delta=\det D\), and
\(b=(z_{S+j})_{j<n}\). Define

\[
 v=\delta e_S-\sum_i[\operatorname{adj}(D)b]_ik_i.
\]

Each circuit has even last coordinate, because its source row is zero and
only the last original weight is odd. Hence v_S is odd. Its n normalized
evaluations vanish. Its source coefficient at shift j is exactly
\(\delta a_{S+j}\), so the root is genuine. For a fixed word all periods
and circuit coefficients are constant, and v is affine in y on the word's
integral residue class. This gives a conditional \(O_{\mathrm{word}}(y+1)\)
bound, whose constant must be paid.

Explicitly, determinant and adjugate bounds, circuit cost at most
\(2^{S+1}3^S\), and \(z_{S+j}\le(3/2)^{S+j}(y+1)\) give

\[
 B\le n!3^{nS}
       +2n n!(3/2)^{n-1}3^{(n+1)S}(y+1).
\]

Thus \(B\le C_n(y+1)^{1+(n+1)2^{N+1}\log_2 3}\) for an explicit
n-dependent constant. This is much too weak for a useful primitive-height
supplier. Occurrence and a finite paid price do not prove such a supplier.

## Controls

The family \(y=2(2^k+1)/3\), k odd, begins \(EC^k\) and is globally pd
of depth one. Its first full two-row period image occurs at S=k+1 while
H=k. Constant-width occurrence at each anchor is too strong. The longer
window and its cycle alternative handle these examples.

Over the quinary shifted lattice \(z=3x+1\equiv1\pmod3\), the same
proof uses \(\log_2(z_t+1)\le H+2t\) and periodic-stretch error 4N.
A valid replacement bound is
\(3^{N+1}(H+2(n-1)+4N+1)\). Occurrence alone therefore does not
distinguish the ternary target. The signed map retains actual short cycles;
no fixed-point form is declared nonzero. The key finite bound uses the
absolute size of a nonzero ordinary integer \(Dw-B\), unavailable for
a general 2-adic point or a family of finite realizers.

The finite evidence reconstructs 2712 cases, each with explicit selected
pairs or exact short-cycle repetition. These are checks of the construction,
not independent verification of the general proof.
