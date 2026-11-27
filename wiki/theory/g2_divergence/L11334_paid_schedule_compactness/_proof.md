---
name: theory/g2_divergence/L11334_paid_schedule_compactness/_proof
desc: "Exact original-price factorization, mixed reachability, finite branching and the conditional divergent-source contradiction."
tags: []
sources: []
created: 2026-10-29T10:43:52Z
updated: 2026-10-29T10:43:52Z
---

# theory/g2_divergence/L11334_paid_schedule_compactness/_proof

This is the author proof of
[[theory/g2_divergence/L11334_paid_schedule_compactness/_index|L11334]].
For $2^tX_t=p^{s_t}n+C_t$ and a primitive original $(A,B)$ with
$A>0$, $E=An+B\ne0$, write

$$\eta=v_2(A),\quad\zeta=v_p(A),\quad\nu=v_2(E),\quad
A_0=A/(2^\eta p^\zeta),\quad d=\nu-\eta,$$

$$Q=\frac{2^\nu}{A+|B|},\quad \vartheta=E/A,\quad
S_t=\frac{2^tX_t}{p^{s_t}},\quad
L_t=\max\left(1,\left|X_t(\vartheta/S_t-1)\right|\right).$$

Here $p=3$ for the claim; the identities also hold with $p=5$ and
on nonzero signed-three cycle states.

## Complete storage factor

By [[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328's complete local gcd formula]],
the unnormalized local row and its full content are

$$(2^tA,\ p^{s_t}B-AC_t),\qquad
g_t=2^{\min(t+\eta,\nu)}p^{\min(s_t,\zeta)}.$$

Its positive leading coefficient is
$a_t=A_0 2^{\max(t-d,0)}p^{\max(\zeta-s_t,0)}$.
The exact slope is $b_t/a_t=X_t(\vartheta/S_t-1)$. Consequently

$$N_t=\frac{A_0}{Q}\,2^{\max(t-d,0)}
 p^{\max(\zeta-s_t,0)}L_t. \tag{SF}$$

No constant coefficient, full gcd, or original norm has been dropped.
In particular, with the whole odd original core $J=|E|/2^\nu$,

$$QJ=\frac{|\vartheta|}{1+|\vartheta-n|},\qquad
\frac{A_0}{Q}=
\frac{A_0J(1+|\vartheta-n|)}{|\vartheta|}.$$

This $J$ retains the native odd prime too. Extending the binary deadline
alone need not reduce either the core factor or the angle factor.
The zero form $E=0$ is excluded before any valuation is taken.

## Exact paid reachability

Put $b_t=C X_t^\theta$. In a finite declared bank let $\mathcal A_{t-1}$
be the originals reachable after the previous time. At an ordinary time,
the update is

$$\mathcal A_t=\{r\in\mathcal A_{t-1}:N_t(r)^2\leq b_t\}.$$

At an allowed switch cut, transport all incoming originals to $t$
before testing the mixed product. If the incoming set is nonempty, put
$m_t=\min_{r\in\mathcal A_{t-1}}N_t(r)$. Then exactly

$$\mathcal A_t=\{q:N_t(q)^2\leq b_t,\quad m_tN_t(q)\leq b_t\}.$$

If $q$ was already reachable and affordable, leaving it unchanged is
allowed, because $m_t\leq N_t(q)$. Otherwise a minimizing incoming
original witnesses the change. One must not delete incoming originals
at a switch cut just because their solo storage bound has expired there.
Their actual mixed product may still be affordable. An empty incoming
set cannot be repaired by a later cheap row. Thus pointwise existence
of cheap rows does not itself imply a schedule.

For $\theta=1/2$, it is convenient to write $B=C^2$ and
$j_r(t)=N_t(r)^4/(BX_t)$. The storage predicate is $j_r\leq1$;
the exact mixed switch predicate is $j_rj_q\leq1$. Testing a larger
level $\lambda$ replaces these by $j_r\leq\lambda$ and
$j_rj_q\leq\lambda^2$. This is the convention used by the linked
finite evidence.

## Finite branching and compactness

On one positive ordinary source, $Q\leq n$. Every stored state at time
$t$ therefore has

$$P_t=Q N_t\leq n\sqrt C\,X_t^{\theta/2}.$$

There are only finitely many primitive integer local rows in this box.
The rationally invertible prefix substitution gives at most one
primitive positive-leading original per local row. Infinite donor,
endpoint or conductor aliases do not increase this set. The eligible
literal bank is fixed on the same entire orbit, so eligibility is not
changed when a schedule is truncated.

Make a tree of all finite paid schedules, adjoining a root before the
initial time. Truncation preserves every requirement. Each node has
finitely many children by the preceding box bound, including the root.
If schedules have arbitrarily large horizons, some child of the root
has arbitrarily deep descendants; otherwise finitely many finite bounds
would bound the whole tree. Repeating this choice yields an infinite
path. This proves compactness without requiring compatible finite
optimizers. The same $n,C,\theta$, switch set and eligible bank are
essential; varying any of them with the horizon does not prove this claim.

## The divergent-source contradiction

Suppose $X_t\to\infty$ and there is an infinite paid schedule.
If it changes originals infinitely often, at those cofinal times the
two distinct primitive originals have nonzero evaluations and

$$R_t=N_t(r_{t-1})N_t(r_t)\leq C X_t^\theta.$$

Distinct originals remain independent at the common cut. Their residual
cores satisfy $M_t\leq n^2R_t$, with the same fixed $n^2$ throughout.
[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|L11331, conditional on its stated published input, excludes these unbounded states]].

If the schedule changes only finitely often, it eventually stores one
fixed original. Equation (SF) gives $N_t\geq c_0 2^t$ for some
$c_0>0$ after its finite deadline. The shortcut recurrence gives
$X_t+1\leq(3/2)^t(n+1)$, so

$$\frac{N_t^2}{X_t^\theta}\geq
\frac{c_0^2}{(n+1)^\theta}
\left(\frac4{(3/2)^\theta}\right)^t\longrightarrow\infty.$$

This contradicts the fixed storage constant. Both possibilities are
excluded, completing the conditional proof.

The finite-branching argument uses one ordinary positive integer and
integer local rows; a 2-adic orbit or a family of growing cylinders
does not supply it. The same algebraic identities preserve the native-five
13 cycle and signed-three cycle $-5,-7,-10$. Their bounded states do
not trigger the unbounded-state consumer, and finite bank expiry does
not assert their descent or rule them out. The three-map input still
needed is a uniform supplier of paid schedules under the full-pd and
permanent source-floor constraints.
