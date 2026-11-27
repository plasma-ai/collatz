---
name: theory/models_computation/unit_return_trace/L8122_raw_binary_core/_proof
title: "The raw binary recurrent core and the anchored return series — proof"
desc: "All raw power traces factor through the cyclic lattice quotient; an anchored insertion recovers the exact return height."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# The raw binary recurrent core and the anchored return series — proof

***

Premises: [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]]. The uses are identified below.

Use \(L,b\) as in the native-complex theorem, allowing either sign of \(D\) here. Define the raw integer map, without stabilization, by

\[
 {\cal C}(s)_i=\lfloor s_i/2\rfloor+
 \frac{m-1}{2}(1-(s_i\bmod2))+\frac{Q_i}{2}(s_{i+1}\bmod2).
\]

The classification below is a finite-lattice theorem. The subsequent anchored equivalence uses \(D>0\) and the least-action facts in [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]].

Let every \(Q_i\) be even, \(m\ge3\) odd, \(D=\prod Q_i-m^r\ne0\), and
assume \(\gcd(Q_i,m)=1\). This includes all six positive fixtures and both negative-cycle profiles; either sign of the determinant is permitted. Put

\[
 B=\prod_i\{0,\ldots,Q_i+m-2\},\quad b=Q-\mathbf1,\qquad
 q(s)=L^{-1}(s-b).
\]

The raw map \({\cal C}\) preserves \(B\). For an even coordinate its largest
possible output is \(Q_i+m-2\); for an odd coordinate the output is smaller.
Writing \(a_i=(s_i-b_i)\bmod2\), direct substitution gives

\[
 s'_i-b_i=\frac{s_i-b_i+m a_i-Q_i a_{i+1}}2,
 \qquad q(s')=\frac{q(s)-\eta(s)}2,
 \quad \eta_i(s)=a_{i+1}\in\{0,1\}.                 \tag{11.1}
\]

This is an equality of ordinary rational vectors, not only a congruence.

**Theorem at author level.** The periodic states of this raw map consist
of exactly \(|D|+1\) states: one for each nonzero element of
\(L^{-1}\mathbb Z^r/\mathbb Z^r\), and the two fixed states \(b\) and
\((m-1)\mathbf1\). On the nonzero classes the map is division by two.
Consequently, on the free abelian group with basis \(B\),

\[
 \operatorname{tr}({\cal C}^j)=1+\gcd(2^j-1,|D|),\qquad j\ge1. \tag{11.2}
\]

**Proof.** The lattice quotient is cyclic of order \(|D|\): in its
presentation, multiplication by \(m\) is invertible and each coordinate
generator is a multiple of the preceding one. Also every \(Q_i\) is
coprime to \(D\). If one coordinate of a representative in
\(L^{-1}\mathbb Z^r\) is integral, the cyclic equations and those
coprimalities force every coordinate to be integral. Thus a nonzero class
has a unique representative \(q_\kappa\in(-1,0)^r\).

For that representative, \(s_\kappa=b+Lq_\kappa\) is integral and

\[
 -1 < Q_i(1+q_{\kappa,i})-1-mq_{\kappa,i-1}<Q_i+m-1.
\]

Hence \(s_\kappa\in B\). Formula (11.1) maps its coordinates back into
\((-1,0)^r\), so it is the representative of the class divided by two.
Since \(D\) is odd this permutes the nonzero classes.

Conversely, an orbit of period \(j\) satisfies
\(q=-\sum_{n<j}2^n\eta_n/(2^j-1)\), so \(q\in[-1,0]^r\).
A nonzero class has already been counted. In the zero class all coordinates
are 0 or -1. A transition from 0 to -1 would make the corresponding source
coordinate -1, outside \(B\); a transition from -1 to 0 would make it
\(Q_i+m-1\), also outside \(B\). Thus only the all-zero and all-minus-one
vectors occur. These give the two displayed fixed states. The diagonal of
the permutation part counts the solutions of \((2^j-1)\kappa=0\);
transient states have no diagonal contribution to any positive power.
This proves (11.2).

The coprimality hypothesis cannot simply be dropped. For \(m=3\),
\(Q=(6,2)\), \(D=3\), the raw map has six periodic states, not four:
the two fixed states \((5,1),(2,2)\) and two 2-cycles
\((6,0)\leftrightarrow(4,1)\) and
\((3,2)\leftrightarrow(1,3)\).

The exhaustive graph construction did **not** obtain its cycles by a
lattice or stabilization test. It built the raw map on every point of
\(B\), removed the transient trees, and then checked the rational-coordinate
description independently:

| Fixture | States of \(B\) | Periodic states | Nonfixed cycle lengths | Maximum transient depth |
| --- | ---: | ---: | --- | ---: |
| terminal | 6 | 2 | none | 2 |
| \(19/5\) | 160 | 6 | 4 | 7 |
| \(5/7\) | 40 | 8 | 3, 3 | 5 |
| production five at 13 | 1,296 | 4 | 2 | 10 |
| production five at 17 | 864 | 4 | 2 | 9 |
| threshold 10 | 2,654,208 | 798 | 796 | 18 |
| negative cycle at 5 | 24 | 2 | none | 4 |
| negative cycle at 17 | 110,592 | 140 | 138 | 15 |

Every periodic representative and the first twelve power traces were
checked exactly. The extra noncoprime fixture also reproduced its six
periodic states.

### What the anchored observable does retain

Let \(J\) send the basis vector at \(b\) to the one at \(Q\), and every
other basis vector to zero. Then

\[
 \operatorname{tr}({\cal C}^nJ)=[{\cal C}^n(Q)=b].
\]

For \(D>0\), the anchored calculation below and (11.1) give the exact resolvent

\[
 \sum_{n\ge0}\operatorname{tr}({\cal C}^nJ)z^n=
 \begin{cases}
 z^{\operatorname{bitlength}(\max_i x_i)}/(1-z),&x\in\mathbb Z^r,\\
 0,&x\notin\mathbb Z^r.
 \end{cases}                                                   \tag{11.3}
\]

Here the bit length is of the actual positive integer maximum; no reduction
modulo a denominator supplies it. The hit times on the positive integral
fixtures are 1, 7, 6 and 8. On the sign controls the same starting state
\(Q\) tends instead to \(2\mathbf1\); the evidence also checks their reverse legal executions. The positive anchored formula is not asserted for negative determinant.

**Failure point of this repair.** Even before stabilization, every
unweighted power trace of the complete bounded raw map discards the
transient depth and factors as (11.2). The anchored insertion \(J\)
escapes that loss, but its exact answer (11.3) is the integrality and
maximum-height condition itself. No independent dyadic exclusion of that
answer was obtained. This is a restriction on these traces, not a theorem
that all operators on the raw states factor through the quotient.
## The anchored ordinary-height calculation

At a unit return define

\[
 q_n=\lfloor x/2^n\rfloor,\qquad s_n=b+Lq_n.
\]

Then

\[
 s_0=Q,\quad s_{n+1}={\cal C}(s_n),\quad
 \operatorname{stab}(s_n)=b,\quad u(s_n)=q_n.                 \tag{6.1}
\]

Indeed \(b\) is odd, so \(\epsilon_i(b+Lq)=1-(q_i\bmod2)\).
Equation the phase-aware prefix identity projects a complete odometer \(q\) to \(\lfloor q/2\rfloor\);
also \({\cal C}(b)=b\). Induction proves (6.1) without a hidden terminal
avalanche or a phase reset.

Writing \(r_{n,i}=x_i\bmod2^n\), for \(n\ge1\) gives

\[
 (Lq_n)_i=(1+mr_{n,i-1}-Q_i r_{n,i})/2^n.
\]

At production three, \(0\le s_{n,i}\le Q_i+1\), and the only overflow is

\[
 s_{n,i}=Q_i+1
 \quad\Longleftrightarrow\quad
 3r_{n,i-1}-Q_i r_{n,i}=2^{n+1}-1.                          \tag{6.2}
\]

These are exact ordinary integer boundary states. The zero odometer is
reached after \(\lfloor\log_2\max_i x_i\rfloor+1\) levels. At production
five the upper source bound is \(Q_i+3\), not \(Q_i+1\).
The raw production-three map preserves the entire box \(0\le s_i\le Q_i+1\):
for even \(s_i\) its three terms sum to at most \(Q_i+1\), and for odd
\(s_i\) to at most \(Q_i\). Thus it is a finite automaton even before
assuming an integral return.

Conversely, if the raw trajectory from \(Q\) reaches \(b\), put \(d_n=s_n-b\).
Its recursion is
\[
 d_n=2d_{n+1}+L\eta_n,\qquad
 \eta_{n,i}=1-(s_{n,i+1}\bmod2)\in\{0,1\}.
\]
Starting with \(d_0=\mathbf1\) and ending at \(d_N=0\) reconstructs
\(x=\sum_{n<N}2^n\eta_n\in\mathbb N^r\), \(Lx=\mathbf1\).
The positive inverse makes \(x>0\). No denominator clearing is used.

**Open exclusion statement:** for production three, dyadic \(Q\)
and \(D>0\), the raw trajectory beginning at \(Q\) reaches \(b\) only
when \(Q=(4,\ldots,4)\). On primitive profiles this leaves just the
single terminal site. This is equivalent to the target, not a verified
weaker keystone. Its concrete tool is the finite, phased height automaton
and its explicit boundary (6.2).

### Failed local repair and the necessary anchoring

For the genuine dyadic profile
\[
 Q=(8,2,2),\quad b=(7,1,1),\quad q=(0,1,1),
\]
the source \(s=b+Lq=(4,3,0)\) is nonnegative, lies below \(Q+1\), has a
legal complete execution to \(b\), and satisfies \({\cal C}(s)=b\).
An explicit legal word fires site 1 and then site 2, giving
\((4,3,0)\to(4,1,3)\to(7,1,1)\).
It is not reached from the literal initial source \(Q\).
A theorem forbidding every local last-boundary state is therefore false.

At the last nonzero level, \(q\in\{0,1\}^r\). Source bounds allow a support
transition \(0\to1\) only at \(Q_i=2\), \(1\to0\) only at \(Q_i\ge4\),
and \(1\to1\) only at \(Q_i=2\) or 4. Such patterns exist on dyadic
profiles. Their classification alone cannot exclude the anchored path.

## Verification standing

Author-recorded mathematics. All exact finite checks are rerunnable from the retained evidence. They are not independent review; no unexamined paper is used as a premise.
