---
name: theory/g2_divergence/native_remainder/L9143_joint_shadow_height
title: L9143 Original-paid joint height of a suffix-period shadow
desc: An open bound for the reduced numerator and denominator of a rational certificate attached to the one literal ordinary remainder.
tags: []
sources: []
id: L9143
statement: |
  Let N>=2 and s_0,...,s_(N-1) be binary symbols. For the shifted map
  S(z)=3z/2 on even z and (z+1)/2 on odd z, let r be the least positive
  residue modulo 128^N with native word M_(s_0)...M_(s_(N-1)), where
  M_0=1101110 and M_1=1110110. For a block word w of length L define
  C_w by F_w(z)=(243^L*z+C_w)/128^L; C_empty=0. Set c_0=172-36s_0
  and T_N=7(N-1). For each 1<=L<=N, put j=N-L, w=(s_j,...,s_(N-1)),
  a_(N,L)=(128^j*(-C_w/(243^L-128^L))-C_(s_0,...,s_(j-1)))/243^j,
  A_(N,L)=(13a_(N,L)-c_0)/128, and w_(N,L)=S^(T_N)(A_(N,L)), using
  numerator parity for reduced rationals of odd denominator.
  Write ht(P/Q)=max(|P|,Q) for a reduced fraction with Q>0.
  Then min_(1<=L<=N) ht(w_(N,L))<=r.
status: open
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# L9143 Original-paid joint height of a suffix-period shadow

[[theory/g2_divergence/native_remainder/_index|..]]

***

The proposed inequality is called SH. Each rational source $a_{N,L}$ has
the same first $N$ native blocks as $r$. Its remainder $A_{N,L}$ therefore
has the same first $T_N$ native letters as the one positive integer
$R=(13r-c_0)/128$. The output of the proposed descent is always $R-1$;
the rational shadows are certificates about its literal orbit.

**Standing.** Open. Exact tests cover all 8188 prefixes of lengths two
through twelve and thirteen specified longer prefixes, including eight
300-block inputs. They prove no all-length estimate. The weaker
denominator-only estimate also passes that finite bank. A square-root
denominator price fails on the retained forty-block witness, even after
minimizing over all suffix periods and allowing the factor 115.

The [[research/g2_native_remainder/height_suppliers/evidence/_index|exact evidence]]
reconstructs every selected original, its native word, and both reduced
height components. It uses no presumed infinite source.

## Integer interface

Let $z_i=S^{7i}(r)$, $Z_N=S^{T_N}(R)$ and let $O_N$ count output ones
before $T_N$. For $j=N-L$ set

$$
\Delta=243^j(243^L-128^L),\qquad
Q=13\,3^{O_N}(z_N-z_j),\qquad g=\gcd(\Delta,Q).
$$

Then the exact certificate is

$$
w_{N,L}=Z_N-\frac Q\Delta,\qquad
\operatorname{ht}(w_{N,L})
=\frac{\max(\Delta,|\Delta Z_N-Q|)}g.
$$

The [[research/g2_native_remainder/height_suppliers/_index|supplier argument]]
derives this identity and its relation to the unbounded native carry.
Merely constructing this state or bounding its unreduced denominator
does not prove SH: the reduced affine numerator must be paid too.

## Roadmap

Prove or refute this joint integer inequality, or a uniform bound depending
only on the fixed original. The
[[theory/g2_divergence/native_remainder/L9144_bounded_shadow_consumer/_index|bounded-height consumer]]
would then give divergence and full-future bounded depth of the same
smaller ordinary output for every fixed infinite binary source. Supplying
an analogous certificate for arbitrary H2 remains a separate open link.
