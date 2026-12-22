---
name: theory/models_computation/L14000_escaping_residue_plane
desc: |
  Over every odd finite field a polynomial Matthews–Watts orbit
  gains three degrees per step on a plane of residues despite negative
  mean degree drift. The denominator and expanding multiplier have
  no common nonlinear polynomial right factor. No integer escape follows.
tags: []
sources: []
id: L14000
statement: |
  Let k be a finite field of odd cardinality q. Put d=t^3,
  A=(1-t^2)(1+t^2)^2, V=span_k(t,1+t^2). For x=dy+r in k[t]
  with r zero or of degree <3, set T(x)=Ay if r is in V and
  T(x)=y otherwise. Both multipliers are units modulo d. For
  inputs of degree at least 3 the mean degree increment over
  uniform residues is 6/q-3<0. For every n>=0 the residue of
  T^n(t^3) lies in V and its state has degree 3(n+1). These
  residues affinely span V. No h,D,B in k[t] with deg h>1
  satisfy d=D(h), A=B(h). All products of slopes along this
  orbit lie in k(t^3/A), a proper subfield of k(t).
  [map: polynomial Matthews–Watts]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T20:33:39Z
updated: 2026-12-15T22:03:22Z
---

# theory/models_computation/L14000_escaping_residue_plane

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14000_escaping_residue_plane/_proof|_proof]]: Solve a quadratic equation for a series in t and show it is a
series in t^3/A. Its coefficients and those of its square give the
two coordinates of every digit.

***

**One orbit uses the expanding plane forever, although a uniform residue
lands there with probability only $1/q$.**

## Statement

Let $k$ be a finite field of odd cardinality $q$. In $k[t]$ put
$$
 d=t^3,\qquad A=(1-t^2)(1+t^2)^2,\qquad
 V=\{at+b(1+t^2):a,b\in k\}.
$$
Write $x=dy+r$ with $r=0$ or $\deg r<3$. Define
$$
 T(x)=\begin{cases}
 Ay & r\in V,\\
 y & r\notin V.
 \end{cases}
$$
Both multipliers are units modulo $d$. For inputs of degree at least
three the mean of $\deg T(x)-\deg x$ over uniform residues is
$6/q-3<0$. Yet for every $n\ge0$,
$$
 x_n=T^n(t^3),\qquad x_n\bmod t^3\in V,\qquad \deg x_n=3(n+1).
$$
The residues have affine hull $V$. There are no $h,D,B\in k[t]$ with
$\deg h>1$, $d=D(h)$ and $A=B(h)$. Every product of branch slopes
along this orbit belongs to the proper subfield $k(t^3/A)$ of $k(t)$.

## What it says

Membership in the plane means that the constant and quadratic
coefficients agree. That single constraint persists under iteration
from $t^3$. The orbit uses both directions in the plane even though
the two polynomials $d,A$ admit no common nonlinear change of variable.

## What it does not give

Every branch visited by this orbit has slope $A/t^3$. The return products
therefore give no example that generates the whole rational function
field. The coefficient argument makes no assertion about integer
orbits, where carries can change a residue.

## Relation to earlier examples

The [[../library/matthews_leigh_1987_generalized_syracuse_fqx/_index|Matthews–Leigh examples]]
concern divergent polynomial trajectories over the two-element field.
Here the field has odd cardinality and the question concerns the
dimension of the visited residues and a common polynomial right factor.

## Standing

Tier 0. The [[research/models_computation/polynomial_escape_plane|report on the working note]]
records the construction and the source's quartic argument. The source
writer and model are unspecified. Two other GPT-6 readers examined §1,
including the factorization and the digit induction. One had the
discussion available. The other read the source independently of the
card author. Independence from the original writer is unknown. Neither
reading is a verification record.

The card author read §1 and derived the digit expansion from a quadratic
recursion, the degree and span assertions, the right factor obstruction
and the subfield assertion. No step depends on the source's further
claims about automatic sequences or integer substitutions.

**Dependency roles.** The proof uses only polynomial division, formal
series and orders at zero. The Matthews–Leigh examples give context.

## How to verify

Check the elimination identity in the proof and the uniqueness of its
zero-constant solution after substitution. Then check the first three
digits and that removing each digit gives another polynomial. The
right factor argument uses degrees alone, including in characteristic
three.

## Roadmap

The [[theory/models_computation/L14000_escaping_residue_plane/_proof|proof]]
establishes all clauses.
