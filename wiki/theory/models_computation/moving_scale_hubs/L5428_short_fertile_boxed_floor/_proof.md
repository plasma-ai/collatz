---
name: theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_proof
title: "A constructive boxed floor with fertile inputs and short depth \u2014 argument"
desc: "The retained rational predecessor certificate constructs an odd fertile subset with logarithmic odd depth and no compression logarithm."
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# A constructive boxed floor with fertile inputs and short depth — argument

[[theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_index|Claim and standing]]

## Construct the subset before counting it

Let \(\theta=41/64\), \(\lambda=2^\theta\), and \(\delta=1/32\).
Write \(c_m\) for L149's positive class vector modulo 81, normalized by
\(\min c_m=1\), and put \(c_{\max}=\max c_m\) and
\(\Delta=\lambda^{-54}/c_{\max}\). Its retained certificate inequalities
are the input to this proof, with no change of verification tier.

For a fertile odd non-cycle root \(u\) and \(y\ge0\), define a finite
set \(Q_u(y)\) recursively. If \(y\le54\), set \(Q_u(y)=\{u\}\).
Otherwise consider the eighteen fertile children

\[
u_s=(2^su-1)/3,\qquad s\in\{k_0,k_0+2,\ldots,k_0+52\},
\]

where \(k_0=1\) or 2 according to \(u\pmod3\), retaining those with
\(3\nmid u_s\). Take the union of \(Q_{u_s}(y-t(s))\), attaching each
child's explicit path to \(u\), where

\[
t(1)=1/32,\qquad t(s)=s-\log_2 3\quad(s\ge2).
\]

Every recursive argument is positive and drops by at least \(1/32\).
All leaves are fertile odd integers. Different child sets are disjoint:
a common predecessor would force a forward return to \(u\), which is
nonperiodic. Descendants of a nonperiodic root are themselves nonperiodic.

For \(s\ge2\),

\[
2^{y-t(s)}u_s < 2^y u.
\]

For \(s=1\), the same holds since
\(2^{-1/32}(2u-1)/3<u\). The whole child-to-root segment, including its
ordinary \(3n+1\) peak, is at most \(2^s u\le2^y u\), because the split
is used only for \(y>54\ge s\). Thus the construction stays in the claimed
box even for the unshortened map. The subtraction of 1 in the inverse
formula is used literally.

Put \(d(y)=\lceil32\max(0,y-54)\rceil\). Every leaf has at most
\(d(y)\) odd edges to \(u\), since
\(d(y-t(s))+1\le d(y)\) whenever \(y>54\).
The same class-vector induction as the boxed certificate gives

\[
\#Q_u(y)\ge\Delta c_{u\bmod81}\lambda^y.
\]

On the base interval the right side is at most 1. At a split, the actual
child class dominates the minimum of its three allowed class entries, and
the certificate inequality for the root's class supplies the induction step.
Precisely, its eighteen admissible terms satisfy

\[
\sum_{s\in I_m}w(s)
 \min_{j\equiv(2^s m-1)/3\pmod{27}}c_j\ge c_m,
\qquad 0<w(s)\le\lambda^{-t(s)},
\]

where the minimum is over the three fertile lifts modulo 81. Each actual
child class is one such lift. Multiplying this row by
\(\Delta\lambda^y\) proves the required lower bound. This
argument applies directly to the recursively constructed subset; no
monotonicity of that subset in \(y\) is assumed.

## Uniform arbitrary fertile roots

Given fertile odd \(b\), among its three eligible children with exponent
at most 6 there are two fertile children and at most one on a cycle through
\(b\). Choose a fertile non-cycle child
\(u=(2^s b-1)/3<64b/3\). Its path to \(b\) stays at most \(64b\).
For \(X\ge64b\), apply the construction at \(y=\log_2(X/u)\) and
append this one edge. Since the retained rational constant satisfies
\(c\le\Delta(3/64)^\theta\), the resulting count is at least
\(c(X/b)^\theta\). Its depth is at most
\(1+\lceil32\log_2X\rceil\), using \(u\ge1\).

## Coding the actual lower support

Every input already is fertile and odd. Apply L5412's at-most-five-edge
inverse code directly. Each fixed word is injective and at most
\(B_0=9330\) words occur. At least

\[
\frac{c}{B_0}(X/b)^\theta
\]

distinct coded integers remain. Their mantissas lie in \([3/2,31/16]\),
their paths to \(b\) remain at most \(C_0X\), and their depth is at most
\(6+\lceil32\log_2X\rceil\), where \(C_0=2^{40}\).
For \(X=(A/2-1)/C_0\), take the distinct doubling-ray tops below \(A/2\).
L5416 sends a top \(y\) to endpoint \(y\) at height \(A\) when
\(y\equiv2\pmod3\), or to endpoint \(2y\) at height \(2A\) otherwise.
Its selected source is \((8y-1)/3\) with the corresponding doubled endpoint.
The two-height injection is one-to-one on coded odd integers; doubling adds
no odd edge. The extra logarithmic multiplicity from compressing arbitrary
integer inputs is absent, because no such compression was performed.

## Evidence and controls

The exact constructive test uses all 54 fertile classes modulo 81 and
\(y=54,55,58,62\), verifying 216 finite boxes, their distinct leaves,
the class-vector floor, all path ceilings and depth bounds. All comparisons
of recursive real budgets are reduced to integer powers. Two three-cone
examples check the selected code: one in the killed basin of 1 and one on
an explicitly exiting finite Mersenne prefix. These tests support the
construction; the infinite statement is the induction above.

The exponent and class certificate are specific \(3x+1\) inputs. The graph
identities for \(3x-1\) and \(5x+1\) do not furnish this floor or its
selected code, and no divergence conclusion is drawn from finite controls.
