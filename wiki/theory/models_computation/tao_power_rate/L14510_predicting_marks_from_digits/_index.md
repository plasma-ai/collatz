---
name: theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits
desc: |
  For a fixed number of leading digits the best mean square
  error depends only on how often two possible prefixes differ
  given the message. In every base, a reader with a bounded
  number of states and passes learns asymptotically nothing
  about a fixed vector of marks.
tags: []
sources: []
id: L14510
statement: |
  Assume the finite-place rational Subspace Theorem as in L14137.
  For T(2n)=n and T(2n+1)=3n+2 on positive integers, a mark f is a
  bounded real function with f(Tx)=f(x) except at finitely many x,
  extended by zero at nonpositive integers. Write d(f) for its
  natural mean and s^2=d(f^2)-d(f)^2.
  (i) Let U,V be independent uniform indices from zero through R-1
  and m-1 respectively, R>=1 fixed. Given U, choose a finite-valued
  message J independently of V. Let U' be an independent copy of U
  conditional on J, drawn independently of (U,V) given J. As m tends
  to infinity the minimum mean square error in predicting f(mU+V)
  from (J,V) is s^2 P(U!=U')+o(1) uniformly over messages. With at
  most r possible messages, 1<=r<=R, the optimum over the message
  rule and predictor is s^2(1-r/R)+o(1).
  (ii) Fix b>=2, p,q>=1 integers. Take x uniform from 1 through X,
  a positive integer. Pad its base-b numeral with high zeros to the
  length of X. A deterministic reader has q states and makes p passes,
  each from one end to the other in a prescribed direction. The rules
  may depend on X, pass and position. For any fixed finite vector of
  marks G with natural law mu and final state S, the joint law of
  (G(x),S) has total variation distance o(1) from mu times the law of
  S, uniformly over readers as X tends to infinity. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14137]
created: 2026-12-23T23:29:22Z
updated: 2026-12-23T23:37:00Z
---

# theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_proof|_proof]]: Center the marks on adjacent intervals. The shift law makes
the rows asymptotically orthogonal. Calculate conditional
variance for messages and bound the rank of the acceptance
matrix for successive passes.

***

Choose a binary string of length $k+\ell$ uniformly, allowing
leading zeros. We see the last $\ell$ bits and one bit of our
choice about the first $k$. For a mark with positive natural
variance, the maximum fraction of variance explained tends to
$2^{1-k}$ for each fixed $k\ge1$ as $\ell$ grows.

## Marks and messages

Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. Let $f$ be
a bounded real function satisfying $f(Tx)=f(x)$ except on a finite
set. Put $f(x)=0$ for $x\le0$. Write $d(f)$ for its natural mean
and $\sigma^2=d(f^2)-d(f)^2$. We use
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
under its finite-place rational Subspace Theorem hypothesis.

Fix $R\ge1$ and take $U,V$ independent and uniform on
$\{0,\ldots,R-1\}$ and $\{0,\ldots,m-1\}$. The hidden index $U$
determines a finite-valued message $J$, possibly at random,
independently of $V$. Given $J$, draw $U'$ independently of
$(U,V)$ from the conditional law of $U$.

As $m\to\infty$, uniformly in the rule for the message,

$$
\min_h \mathbb E[(f(mU+V)-h(J,V))^2]
=\sigma^2\Pr(U\ne U')+o(1).
$$

Here $h$ can be any real function. With at most $r$ messages,
$1\le r\le R$, the optimum is $(1-r/R)\sigma^2+o(1)$. For any partition into
$r$ nonempty sets, sending the class of $U$ attains this limit. With a constant message the observation is just the
residue modulo $m$. Compare the sampling interval and uniformity
over moduli in
[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]].

## Several passes

Fix a base $b\ge2$ and positive integers $q,p$. For $x$ uniform
on $\{1,\ldots,X\}$ use the base-$b$ expansion with high zeros
added to the length of $X$. A deterministic reader makes $p$
complete passes over the digits with $q$ states. It carries the
state from one pass to the next. Fix the directions in advance.
The initial state, directions and transition rules may depend on
$X$. The state update may also depend on the pass, position and
digit.

For any fixed finite vector $G$ of marks with natural law $\mu$
and final state $S$, uniformly in the reader,

$$
d_{\rm TV}\bigl(\mathcal L(G(x),S),\mu\otimes\mathcal L(S)\bigr)
\longrightarrow0.
$$

This is an absolute error. It does not control predictions after
conditioning on a state whose probability tends to zero. It
imposes no fixed transition table across lengths or positions.
It gives no rate for growing numbers of states or passes.
