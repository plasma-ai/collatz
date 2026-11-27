---
name: theory/models_computation/L5673_shifted_valuation_rank_obstructions/_proof
desc: "Exact positive-conductor flow balances obstruct three strict shifted-prime-valuation rank families."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/models_computation/L5673_shifted_valuation_rank_obstructions/_proof

For a nonnegative integer weighting \(m_n\) of genuine transitions, if
\[
\prod_n(n+a)^{m_n}=\prod_n(C(n)+a)^{m_n}\quad(a\in S),
\]
every prime valuation of every displayed shift cancels. Hence
\(\sum_n m_n(F(C(n))-F(n))=0\), contradicting strict decrease on each
used edge. Only finitely many primes occur, so arbitrary real coefficients
cause no convergence issue.

For \(S=\{0\}\), take
\[
25\to19\to29\to11,\qquad55\to83\to125.
\]
Internal coordinates cancel and \(25\cdot55=11\cdot125=1375\).
The exponents are \((2,1,3)\) and \((1,1)\); thus \((K,A)=(5,8)\)
and \(2^8-3^5=13>0\). Every coordinate is below 162 and coprime to three.

For \(S=\{0,1\}\), take the four paths

```text
43 -> 65 -> 49 -> 37 -> 7 -> 11 -> 17 -> 13
7 -> 11
125 -> 47 -> 71 -> 107 -> 161 -> 121 -> 91 -> 137
    -> 103 -> 155 -> 233 -> 175
143 -> 215
```

There are 20 edges, 19 distinct, with exponent sum 32. The endpoint identities
are
\[
43\cdot7\cdot125\cdot143=13\cdot11\cdot175\cdot215,
\]
\[
44\cdot8\cdot126\cdot144=14\cdot12\cdot176\cdot216.
\]
Thus both shifted products telescope exactly. All coordinates are below 486.

For \(S=\{0,2\}\), the 71 transitions and integer weights are given in
[the exact balance input](evidence/assets/balances.json). The checker
independently verifies both complete product equalities, every literal
transition, positivity of the weights, the totals \((K,A)=(5493,8743)\),
the bound 1458, and positivity of \(2^A-3^K\). The same checker replays
the smaller exposed witnesses. These finite identities complete the proof;
no optimization solver verdict is a premise.

The input/output multisets differ in all three cases. Prime-factor balance
therefore forgets the joining of coordinate lists even when the aggregate
conductor is positive. The result does not refute an arbitrary whole-word
invariant, all finite shift sets, or a weak rank with a separately controlled
zero set. The native `3x-1` and `5x+1` cycles have equal shifted products
because their whole coordinate lists are permutations; strict rank conditions
correctly fail on those controls as well.
