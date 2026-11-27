---
name: theory/g0_cycles/unit_support/L7868_two_step_chord_obstruction/_proof
desc: |
  Author proof with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7868_two_step_chord_obstruction/_proof

***

Put $B=a+b$ and $C=m+2^a$. Composing the given rows yields
$m^2N+C=2^B Y$. The endpoint gcd $g$ divides $C$.
Suppose a claimed chord exists and write $u=N/g$, $v=Y/g$,
$q=C/g$. Then

\[
 m^2u+q=2^Bv,\qquad mu+1=2^ev,
\]

so

\[
 q=(2^{B-e}-m)(mu+1)+m. \tag{1}
\]

If $B-e\ge0$ and $2^{B-e}<m$, the coefficient in parentheses is
an integer at most $-1$, giving $q\le m-(mu+1)<0$.
If $B-e<0$, the coefficient is less than $1-m$, so the same strict
negativity follows. Equality $2^{B-e}=m$ is impossible because $m$
is odd and greater than one. Therefore $2^{B-e}>m$, and its excess
over $m$ is an integer at least one. Equation (1) implies

\[
 C=gq\ge mN+g(m+1).
\]

But $2^a\le mN+1$, since $X\ge1$, so
$C=m+2^a\le mN+m+1$. Consequently $g\le1$, the contradiction.

## Scope and controls

This argument consumes the positive unit offset. It also works for
$5x+1$, excluding only two-step endpoint shortcuts and not its cycles.
It makes no assertion for a negative offset or for a longer arc.

The shared evidence tests odd starts $N\le100000$ prime to $3$,
each forward length $1$ through $12$. The only proper accepted chords
in that domain occur at length $6$, from $25$ to $5$ and from $65$ to
$13$, both giving the quotient row $5\to1$, and at length $11$, from
$1445$ to $17$, giving $85\to1$. Their respective exponents are $4$
and $8$. This checks the short-arc claim and exhibits why it cannot be
extended to all lengths. The absence at lengths $3$ through $5$ is
only a finite observation, not a proved general restriction.
