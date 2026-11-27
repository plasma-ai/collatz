---
name: theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/_proof
desc: "Unrolling the old prefix tree along a supplied head preserves its language, and ternary refinement keeps every guard."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T02:50:00Z
---

# theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/_proof

***

An inverse word is read from the endpoint backward. Its clock is
\(K(v)=3^{P(v)}/2^{|v|}\). On a residue cell r modulo 3^d,
the code selects a finite nonempty set of nonempty, prefix-incomparable words.
Every selected word is an actual unit path for every positive
endpoint in the cell. Acceptance includes arbitrary finite
concatenation, with permission to stop at any intermediate position.

If v is accepted already, make no change. Otherwise initialize a
terminal frontier with the old selected words at x. If a terminal b
is a prefix of v, replace b by all b*c, with c selected by the OLD
code at \(z_b=I_b(x)\). Prefix-freeness gives at most one matching
terminal. Its length strictly increases each time, so there are at
most |v| replacements. No terminal can have v as a prefix, because
that would witness old acceptance. At termination v is incomparable
with every terminal; add it as a new terminal.

Let p_b=P(b), and let d_b be the old cell depth at z_b. Refine only
the original cell along x's ternary digits to depth

\[
 D=\max\{d_{\rm original},P(v)+1,
              p_b+d_b:\ b\text{ was expanded}\}.
\]

For every integer lift x'=x+3^D u,

\[
 I_b(x')-I_b(x)=2^{|b|}3^{D-p_b}u.
\]

Thus all expanded old selections are constant on the final cell.
The added word's source changes by
\(2^{|v|}3^{D-P(v)}u\), preserving integrality and its nonzero
residue modulo three. The full endpoint guard forces each
intermediate parity. Unit sources remain units forward, so all
intermediate states also remain units. Integral sources of positive
endpoints are positive, since nonpositive integers are forward
invariant. These facts certify every claimed positive endpoint in
the cell, including its canonical representative.

On sibling ternary cells retain the original code row. The sibling
cells and the target cell partition the old cell exactly. If D_0
is the old maximum cell depth, then D<=P(v)+D_0. Additional depth
may be imposed to retain a separately specified original source word.

Each terminal replacement merely expands one complete level of the
OLD code tree. Any old finite path stops before a new terminal or
reaches one. After each new terminal the same reasoning continues,
even if its endpoint returns to the changed cell. Every parsed block
has positive length, so a finite old head is parsed in finitely many
stages. Adding v removes no terminal. The new accepted language
therefore contains the old one at every positive unit endpoint.

Concatenation preserves a lower bound of 1/3 on the odd proportion.
For the added word K(v)>1 gives P(v)/|v|>log_3(2)>1/3.
Replacing one terminal by at least two never reduces the number of
alternatives. The result may have more than two words per row.

For cofinality, kappa_U(x)>=1 by the empty head. If it exceeds one,
it has an attaining unit head: every head with clock>=1 has source
at most x, so only finitely many positive unit sources are relevant.
For any such source reaching x, all later visits multiply its clock
by powers of a positive-cycle multiplier below one. Its first visit
therefore maximizes its clocks. This is the L6008 argument restricted
to a finite unit pool. Grafting an attaining head realizes kappa_U(x).
Apply the construction successively for a finite list of endpoints
or of particular tie-breaking maximizing heads.

Enumerating all positive unit endpoints and their finite actual
unit words of clock>1 gives an effective monotone exhaustion. At
each fixed endpoint its maximum eventually equals kappa_U(x).
This has no effective uniform stage and does not imply a gain at
any moving endpoint x_t. In particular, it is not a source-supply
theorem and does not establish convergence.
