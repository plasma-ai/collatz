---
name: theory/models_computation/pair_trace/L7801_ternary_green_boundary/_proof
desc: "Proof of L7801: The ternary Green function has an exact odd-count boundary; its high-conductor tail retains every fixed divergent source."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7801_ternary_green_boundary/_proof

***

## Haar resolvent and actual positive sources

All sums below are nonnegative. The substitution \(x\mapsto2x\)
preserves Haar measure on \(\mathbb Z_3\); the guarded substitution
\(x\mapsto(2x-1)/3\) has domain measure \(1/3\) and maps it
uniformly onto \(\mathbb Z_3\). Thus \(\int Pf=q\int f\), where

\[
q=\frac{\sqrt2+\sqrt6}{4}<1,\qquad
\int\Gamma=\sum_{m\ge0}q^m=C.
\]

The inequality follows by squaring: \((\sqrt2+\sqrt6)^2=8+4\sqrt3<16\).
At \(-1\) the odd inverse fixes \(-1\) and has coefficient \(b>1\),
so \(\Gamma(-1)=\infty\). Haar integrability alone says nothing
pointwise about a specified positive integer.

At a positive endpoint the guarded inverse words are exactly the positive
integer source/depth pairs. A noncyclic endpoint is visited at most once
by each source. At a cyclic endpoint all later hits follow full turns of
its cycle. Its return clock \(A<1\) by positive carry. Therefore
\(\Gamma(x)=F_p(x)\) off cycles and
\(\Gamma(x)=F_p(x)/(1-A^p)\) on a cycle. Finiteness follows from
[[theory/models_computation/pair_trace/L7800_first_hit_potential/_index|L7800's positive-source domination]],
not from an almost-everywhere statement on the ternary integers.

## Odd-count decomposition without a depth cutoff

Resolve all even inverse steps before the next odd inverse. With
\(d=(1-a)^{-1}\), this yields
\(\Gamma=d+R\Gamma=d\sum_{j\ge0}R^j1\).
It can also be seen by uniquely grouping every finite inverse word by
its odd count; Tonelli justifies the grouping. Write \(A_j=R^j1\).
Its complete integrality guard depends only on the residue modulo
\(3^j\), and its coefficients are nonnegative. Moreover
\(\int Rf=\rho\int f\), where
\(\rho=b/[3(1-a)]<1\), since \(a+b/3<1\).
Hence \(\int A_j=\rho^j\).

Let \(E_k\) be conditional Haar averaging modulo \(3^k\).
The guarded substitutions give \(E_kR=R E_{k-1}\) for \(k\ge1\).
Since \(E_0\Gamma=C\), iteration gives the exact formula

\[
J_k:=E_k\Gamma=d\sum_{j<k}A_j+C A_k.                         \tag{1}
\]

Equivalently, on residues \(r\bmod3^k\),

\[
J_k(r)=1+aJ_k(2r)+b\mathbf1_{r=2\ (3)}
 J_{k-1}((2r-1)/3),\qquad J_0=C.                            \tag{2}
\]

At a fixed positive integer, finiteness of \(\sum A_j(x)\) implies
\(A_k(x)\to0\) and \(J_k(x)\to\Gamma(x)\). This convergence
has no uniform-in-endpoint conclusion.

## The boundary at the moving conductor

Let \(k(x)\) be the least integer with \(3^{k(x)}>x\). Positivity
and the total Haar integral imply \(J_k(r)\le3^k C\). Thus

\[
d\sum_{j<k(x)}A_j(x)\le J_{k(x)}(x)\le3Cx.
\]

For \(p=3/2\) this head divided by \(x^p\) vanishes. At noncyclic
positive endpoints the remaining part of \(F_p(x)/x^p\) is precisely
\(Q_{k(x)}(x)/x^p\), where \(Q_k=d\sum_{j\ge k}A_j\).
The equivalence in L7800 proves the stated equivalence with L529: if
divergence exists its endpoints are noncyclic, and if no divergence exists
all first-hit normalized sums tend to zero. Independently,
\(\int Q_k=d\rho^k/(1-\rho)=C\rho^k\).

To see the fixed-source boundary explicitly, take an odd divergent source
\(n\) and its distinct synchronous partner \(3n+1\). After one
step they have the same endpoints, and their clocks differ by a factor
3. If the first has odd count \(j_m\), the second has count
\(j_m-1\). Along this orbit
\(3^{j_m}/x_m=2^m/L_m(n)\to\infty\), using finite completion.
Eventually both odd counts exceed \(k(x_m)\). Their two actual terms
then give

\[
\frac{Q_{k(x_m)}(x_m)}{x_m^p}
 \ge\frac{1+3^{-p}}{L_m(n)^p}.
\]

Every divergent orbit reaches an odd positive integer, so the odd-source
restriction loses no divergent case. These are two fixed sources with
their full conductors; they cannot be replaced by a changing Haar sample.
