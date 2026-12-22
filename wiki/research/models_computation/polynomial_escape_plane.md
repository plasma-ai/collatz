---
name: research/models_computation/polynomial_escape_plane
title: An orbit confined to a plane of polynomial residues
desc: |
  A working note constructs an escaping orbit for a polynomial
  Matthews–Watts map in odd characteristic. A quartic identity
  specifies every digit on the orbit. This report has no tier.
tags: []
sources: []
created: 2026-12-15T20:33:39Z
updated: 2026-12-15T20:33:39Z
---

# An orbit confined to a plane of polynomial residues

***

## The reported construction

The working note *An escaping plane with no common polynomial right
factor*, §1, asks whether a small space of digits can force a common
change of variable. Its example uses two directions modulo a cubic.

Let $k$ be a finite field of odd cardinality $q$. Set
$$
 d=t^3,\qquad A=(1-t^2)(1+t^2)^2,\qquad
 V=\{at+b(1+t^2):a,b\in k\}.
$$
Write $x=dy+r$ in $k[t]$ with $\deg r<3$ or $r=0$. Send $x$ to $Ay$
on $V$ (that is, when $r\in V$) and to $y$ elsewhere. Both multipliers
are units modulo $d$ since $A(0)=1$. For inputs of degree at least
three the uniform mean degree change is $6/q-3<0$, since $q^2$ of
the $q^3$ branches gain three degrees and the rest lose three.

The note reports that from $x_0=t^3$ all residues lie in $V$ and
$\deg x_n=3(n+1)$. The digits span the plane. A common polynomial
right factor of $d,A$ of degree greater than one would have degree
three and make $A$ a polynomial in $t^3$. Its $t^2$ coefficient is one.

## How the note obtains the digits

Put $Z=t^3/A$. Recursion on the coefficient of each power of $z$
gives a unique series $w\in z\mathbb Z[\![z]\!]$ satisfying
$$
 w=-z(w^2-1)^2 .
$$
Reduce coefficients in $k$ and put $u=w(Z)$, which has order three
at $t=0$. With $U=t+t^{-1}$ the note factors the equation for $u$
over $k((t))$ using
$$
 (X^2-UX+t^{-2})(X^2+UX+t^2)=(X^2-1)^2+X/Z .
$$
The linear coefficient is $U(t^{-2}-t^2)=A/t^3$. At $X=u$ the
right side vanishes. The first factor has order $-2$, so the second
vanishes. Multiplying that equation by $t$ gives
$$
 t^3=-t u^2-(1+t^2)u
     =\sum_{j\ge0}r_jZ^j,\qquad
 r_j=-t[z^j]w^2-(1+t^2)[z^j]w .
$$
Each $r_j$ belongs to $V$. Since $Z$ has order three, subtraction of
the first digit followed by division by $Z$ implements one step of the
map. Each tail is therefore a polynomial by induction. Removing a digit
leaves the leading term intact and the step adds three degrees.
The first three digits are $0,1+t^2,-t$.

## Standing

This is a report of the construction and argument in §1, with no
derivation claimed here. The working note identifies neither its writer
nor a model. Two GPT-6 readers checked the factorization and passage
from series to polynomial iterates. One read the argument separately
from the discussion of this report. Independence from the source writer
is unknown. The report author read the full section. No verification
record is filed for this report and it has no tier.
[[theory/models_computation/L14000_escaping_residue_plane/_index|L14000]]
gives a separate derivation starting from a quadratic equation.

## What the report does not give

The expansion takes place in a formal series ring. Substitution of an
integer base can produce carries, so the argument gives no escaping
integer orbit.
