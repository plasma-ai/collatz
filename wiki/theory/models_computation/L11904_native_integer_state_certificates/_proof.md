---
name: theory/models_computation/L11904_native_integer_state_certificates/_proof
desc: "Exact full-state transition, periodic-tail exclusion and the valuation price of native guard exposure."
tags: []
sources: []
created: 2026-10-30T05:31:31Z
updated: 2026-10-30T05:31:31Z
---

# theory/models_computation/L11904_native_integer_state_certificates/_proof

This proves [[theory/models_computation/L11904_native_integer_state_certificates/_index|L11904]].
All state integrality refers to ordinary integers, not just2-adic integers.

## State convention and zero entrances

Let8g_(t+1)=9g_t+e_t, e_t in{0,1}, f_t=g_(t+1)-g_t, and
delta_t=e_(t+1)-e_t. Then8f_(t+1)=9f_t+delta_t. For a matrix B
of length-n filter rows, set X_t=B(f_t,...,f_(t+n-1)) and
Phi_t=B(delta_t,...,delta_(t+n-1)). These satisfy the displayed
state recurrence without any rounding.

If every row is in the m-row digit-difference kernel, then
8^m divides every coordinate of X_0 on a native prefix of m+n digits.
Any separately justified strict affordability bound below8^m forces
X_0=...=X_m=0. A direct known zero entrance can also be used without
an affordability claim.

Use vertices (u_(t-1),X_t), where
u_(t-1)=(e_(t-1),...,e_(t+n-1)). Appending e_(t+n) gives u_t and
accepts the edge exactly when X_(t+1)=(9X_t+Phi_t)/8 is integral.
For a paid m-row block the initial vertex is(u_(m-1),0). A direct
entrance at t=0 may use any dummy preceding bit; it disappears before
the next forcing is calculated. Every actual continuation follows this
graph, and the full state is part of each vertex.

## Periodic finite-graph certificates

Suppose the entire reachable graph is finite and every infinite walk
spells eventually periodic digits. An eternal ordinary native source
would follow such a walk. A positive ordinary source cannot have a
periodic digit tail: at the start of a period p, put
q=9^p-8^p and K=sum_(j=0)^(p-1)e_j9^(p-1-j)8^j. Iterating periods
makes8^(kp) divide the fixed positive integer qg_0+K for every k,
which is impossible. The same argument applies after an initial tail.

A completely explored finite graph of outdegree at most one has only
finite or eventually periodic walks, so it supplies a convenient
sufficient certificate. A cap leaves unexplored successors and cannot
certify completeness. A finite graph with branching recurrent components
can spell aperiodic words; its finiteness alone is insufficient.

The zero-absorbing consumer is a special case. If no path through
zero-forcing windows can reach a nonzero Phi in8Z^rank(B), an actual
zero state can never restart, by the ordinary integer update. Any
nonzero filter row then annihilates delta forever. Equivalently,
(x-1)c annihilates the binary digit sequence, giving a fixed nonzero
rational recurrence. Its extreme nonzero coefficients determine the
next digit from finitely many preceding digits; a bounded finite
alphabet therefore gives eventual periodicity. No all-word supplier
of this absorbing property is asserted.

## Informative filters expose native failures

On a formal rational orbit, define P_(t,0)=0 and
P_(t,j+1)=9P_(t,j)+e_(t+j)8^j. Then
8^j g_(t+j)=9^j g_t+P_(t,j), so

$$
8^n c(E)f_t=a_c g_t+b_t,\qquad
a_c=\sum_{j=0}^{n-1}c_j9^j8^{n-1-j},
$$

where b_t is an integer depending only on the n digits in that window.
No native guard is assumed for this identity. The coefficient a_c is
nonzero exactly when c(9/8)!=0.

Start from an ordinary g_0. At the first noninteger g_tau, its2-adic
valuation is -u for some1<=u<=3. Once that valuation is negative,
adding an integer digit cannot cancel it, and9 is odd. Therefore

$$
v_2(g_{\tau+j})=-u-3j.
$$

If the filtered state at tau+j is integral, the affine identity forces
a_c g_(tau+j) to be integral. Consequently u+3j<=v_2(a_c). Choosing
j beyond this bound forces a noninteger filtered state. Computing that
state uses at most n additional digits beyond its initial index,
giving the conservative appended-digit bound in the statement. Also

$$
v_2(a_c)\le\log_2|a_c|
\le\log_2\|c\|_1+(n-1)\log_2 9.
$$

If c_(n-1) is odd and the preceding window is native, the first invalid
appended guard makes its newest increment noninteger with power-of-two
denominator. The earlier increments are integral; the odd coefficient
cannot cancel the denominator. The new filtered state is immediately
noninteger.

If the initial affine zero equations and native prefix admit a positive
ordinary root, every formal continuation's computed filtered states
agree with graph transport by induction. An infinite integral-state
walk containing an informative filter cannot hide a failed native guard,
by the valuation argument. Conversely every native continuation follows
the integer-state graph. This proves the stated equivalence and explains
why a universal rooted termination theorem would still owe native
exclusion, not merely another congruence observation.

## Controls and verification record

For c=8x-9, the exact identity c(E)f_t=delta_t is integral on every
formal binary word. The graph from the constant window has eight
vertices and branching cycles. Ordinary source64 follows digits00 as
64,72,81, but neither binary next digit gives an integral next source;
the uninformative graph nonetheless continues indefinitely. The
informative hypothesis is necessary even with a valid initial prefix.

The ordinary1927 source follows1010 and has
(1,-3,3,-1)(E)f_0=0. Its two-vertex graph allows one nonzero restart
and then no integral successor. This is a direct zero entrance with
m=0, not an affordable-block asymptotic theorem. The evidence also
checks explicit informative masking filters and100 actual updates on
full-digit sources1 and137; those controls remain uncertified by the
finite graph test. No3x-1 or5x+1 cycle is excluded: the positive fixed
growth ratio and the positive periodic numerator are essential native
hypotheses, with no transfer to those bounded cycles supplied.

The proof and checker are author-recorded. No uniform finite graph size,
price, actual-original coverage, E9 exclusion or L529 conclusion follows.
