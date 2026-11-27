---
name: theory/g0_cycles/L12358_binary_one_cut_quotients/_proof
desc: "Complete binary runs pay canonical one-cut quotients with a positive-unit residue floor."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12358_binary_one_cut_quotients/_proof

***

## Positivity and paid division

A row with exponent one strictly increases a positive state. A minimum of
a complete source is therefore preceded by a two. If the minimum $m<c$,
its predecessor $(4m-c)/3$ would be smaller than $m$, impossible. Equality
$m=c$ propagates backward through twos to a one, whose predecessor is
$c/3<c$. There is at least one one, so every phase exceeds $c$.

At a cut before a one, $X_j\equiv c+2\pmod4$, so
$q_j=(X_j-c)/2$ is positive and odd. Under the one row it becomes
$(3q_j+c)/2$, and under each following two it becomes $3q/4$.
For a complete run of $t_j$ twos,

$$
q_{j+1}=\frac{3^{t_j}(3q_j+c)}{2^{2t_j+1}}.
$$

The quotient $q_{j+1}$ is integral; because $3$ is coprime to the denominator,
$3^{t_j}$ divides it. This pays $u_{j+1}=q_{j+1}/3^{t_j}$ on the actual
source. Division by an odd power preserves oddness. Substitution gives

$$
2^{2t_j+1}u_{j+1}=3^{t_{j-1}+1}u_j+c.                     \tag{1}
$$

Modulo three, $2^{2t_j+1}\equiv-1$, so $u_{j+1}\equiv-c\pmod3$.
At actual positive unit forcing, oddness gives $u_j\equiv5\pmod6$,
hence $u_j\ge5$. The sufficient size contradiction follows.

## Exact finite scope and repair

The shared evidence verifies every quotient and every closing row of (1)
on all $206$ retained classes. Each has $\min u_j<5c$.
The retained $306$-letter source instead has
$7.45958879<\min u_j/c<7.45958880$; the uniform *native* bound is false.
This is not an ordinary counterexample.

Use the canonical quotient itself as an actual odd seed. At cut $271$ on
the long source, $t_{j-1}=6$ and
$u=(X_{271}-c)/(2\cdot3^6)$. Its exact prefix word is

$$
(1,1,1,2,1,1,1,2,1,1,1,2,2,2,3,3,1,1,1,2,4,1).
$$

It has length $22$, total $35$, excess $13$, and $b=9$, charged against
original excess $179$. All its states exceed $c$, and its nonzero endpoint
error satisfies $0.84966744<(Y-u)/c<0.84966745$. The seed and prefix minimum
are respectively in $(18.66817c,18.66818c)$ and
$(12.67856c,12.67857c)$. These conditions would force ordinary exact
closure by [[theory/g0_cycles/L12356_unit_near_transition_descent/_index|L12356]].

Eighteen of the $206$ retained classes also have a quotient-seed near return;
all already pass the residue-size exclusion. Both other binary stress
fixtures pass both tests. These are finite witnesses, not a theorem of
uniform disjunction. Equation (1) contains powers of three, not literal
shortcut iterations; converting it to a target path still requires all
intermediate constants and the closing carry. Initial $u\ge5$ does not
prevent a later visit to one.

## Controls and gap

For $3x-1$ the residue is $u\equiv1\pmod6$, and the cycle through five has
$u=1$. Negative $3x+1$ cycles fail positivity. For $5x+1$, $X-c$ is not the
fixed-point coordinate of an exponent-two row, so (1) is not its recurrence.
Positive one has no one cut and remains the excluded $A=2K$ boundary.
The missing theorem is a source-conditioned choice between the size
contradiction and a strict actual-prefix or graph certificate. It is open.
