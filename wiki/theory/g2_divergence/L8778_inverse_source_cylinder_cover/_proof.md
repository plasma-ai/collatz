---
name: theory/g2_divergence/L8778_inverse_source_cylinder_cover/_proof
title: "Exact ternary covers for contracting inverse paths: argument"
desc: "Author-recorded argument with literal integer scope, dependency roles and controls."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# Exact ternary covers for contracting inverse paths: argument

***

Use [[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774's literal inverse ports]].
At a vertex $(W,E)$, port $h$ has

$$R=2^{E-h+1}3^hW-1,\qquad b=v_3(R),\qquad (W',E')=(R/3^b,b).$$

Every fixed inverse path therefore has the affine form

$$W=\frac{2^a3^gU-c}{3^b},$$

with nonnegative integer exponents, and $a\geq1,c>0$ on a nonempty
path. A new port multiplies the old numerator by its positive multiplier,
adds the old denominator to $c$, and multiplies the denominator by its
ternary divisor. If the leading coefficient is below one, this gives
$0<W<U$ for every positive ordinary input in the path's domain. Positivity
and integrality come from the literal ports. If the leading coefficient
exceeds one, payment instead requires
$(2^a3^g-3^b)U<c$; the claim does not exclude these additive exceptions.

An exact valuation is a finite union of residue classes. For example
$v_3(4U-1)=1$ holds at $U=1,4\pmod9$, not at one cylinder.
Intersecting finitely many such conditions still gives a finite union.

For a precise finite cover, carry a source cylinder $U=r+3^kz$ and a
current core $W=w+gz$, with leading multiplier $2^a3^s$. Its derivative
is $g=2^a3^{s+k}$. After any port the valuation of the derivative tells
exactly how many source digits determine the next valuation: if the
constant's valuation is smaller it is already fixed; otherwise split
the source cylinder until it is fixed. At a final port only a lower
valuation bound sufficient for strict contraction is necessary.

Let $j$ be the least integer with $3^j>2^a$ at such a first terminal
contraction. The required net division threshold needs at least $j$
source digits: the derivative's valuation before division is the current
net ternary exponent plus the available source precision. Thus $j\leq K$
and $2^a<3^K$. Every port increases $a$ by at least one. Restricting to
this bound gives a finite enumeration, with every intermediate exact
valuation and final lower threshold using at most $K$ digits. Stopping
at the first contraction loses no successful path. Conversely every
enumerated terminal path has its claimed guard and contraction. Every
fixed finite successful path needs only finitely many digits, which
proves the increasing-union assertion.

At $U=1$ every valid inverse path gives a positive integer core at least
one. Strict leading contraction would give a core below one, which is
impossible. Hence $1$ lies outside every cover. The complement of their
union is closed in the ternary units. No measure-zero or exclusion of
other individual positive integers follows.

**Controls and dependency role.** L8774 supplies only the literal graph.
The subtractive port constant gives the positive no-threshold payment.
The signed map has the opposite constant in its native center. The
quinary analogue is a conditional inverse operation and supplies no
divergence theorem. A formal real multiplier without a successful ordinary
source cylinder does not satisfy this claim.
