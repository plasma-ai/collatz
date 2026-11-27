---
name: research/models_computation/moving_scale_hubs/inverse_limits
title: "Positive inverse windows and scoped weight barriers"
desc: "Unbounded climbing-word collisions and boxed residue/valuation counterpaths leave the general small-source-window all-depth count open."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# Positive inverse windows and scoped weight barriers

***

Inverse counting must retain the positive source window and sum complete
first-hit depths without counting a start twice. The following author-recorded
barriers refute specific shortcuts; they do not forbid every inverse supplier.

## Climbing multiplicity and a useful large modulus

[[theory/models_computation/moving_scale_hubs/L5974_climbing_residue_multiplicity/_index|The climbing collision construction]]
produces arbitrarily many distinct ordinary first hitters at one endpoint,
with fixed word length and odd count within each family and multiplier
\(3^o>2^t\). Its one-odd base positions are \(2i\); appending enough
odd bits preserves a common residue modulo \(3^o\) and makes the words
expanding. A pigeonhole refinement yields multiplicity at least
\((3/2)^{e+1}/(2e+2)\) for some climbing residue at fixed even count \(e\).
An absolute multiplicity bound over all climbing residues is therefore false.

This does not impose the simultaneous small-window conditions
\(n<R\) and \(v\ge R^\kappa\). Nor does it sum all time depths for
one source. Those remain substantive open requirements.

Even when \(3^o>v\), the congruence and source window retain information.
At \((t,o)=(12,8)\), starts \(1\le n<256\) and endpoints
\(1\le v\le512\), the modulus is 6561. Only 25 endpoints occur;
endpoint 242 has exactly the starts 145,146,147, and endpoint 1 has none.
Discarding the residue because it exceeds the endpoint would lose a real
constraint. Exact finite parity coding, including its affine constant, is
needed to use that constraint.

## Burst tracking and the boxed repair

An inverse superharmonic weight must dominate each retained predecessor
branch. A positive periodic multiplier of \(v^{-s}\), \(s>0\), fails
at the smaller predecessor \(2Qz-1\) of \(3Qz-1\), which shares its
residue modulo \(Q=3^d\).

Tracking the maximal odd-inverse burst repairs one missing datum, but not its
replenishment. Its length is \(\nu_3(v+1)\), since
\(O^j(v)+1=(2/3)^j(v+1)\). From \(v=3^\ell-1\), the burst ends at
\(2^\ell-1\); one even-inverse step gives new valuation
\(\nu_3(2^{\ell+1}-1)\), zero when \(\ell+1\) is odd and
\(1+\nu_3((\ell+1)/2)\) otherwise. For an arbitrary unit core at
\(\ell=1\), choosing \(u\equiv4^{-1}\pmod{3^J}\) makes the next
valuation \(\nu_3(4u-1)\) at least any prescribed \(J\). Old burst
length alone cannot bound new burst length.

Even arbitrary positive weights on that valuation and a fixed residue fail.
The ordinary path

\[
8Qz-5\to12Qz-7\to18Qz-10\to9Qz-5
\]

has endpoints with equal residue and valuation zero at one plus the endpoint,
but its first endpoint is smaller. For example
\(14563\to21845\to32768\to16384\) is known bounded. Suppressing its
above-root excursion does not rescue the class: the
[[theory/models_computation/moving_scale_hubs/L5973_boxed_inverse_weight_barrier/_index|boxed counterfamily]]
uses \(D=27Q\) and the entirely boxed path

\[
8Dz-10\to4Dz-5\to6Dz-7\to9Dz-10=v.
\]

The endpoints share residue \(-10\) and valuation 2. Thus every
\(f(x)=(x+1)^{-s}g(x\bmod Q,\nu_3(x+1))\), \(g>0,s>0\), has
\(f(8Dz-10)>f(v)\), contradicting inverse superharmonicity along the
included path. Arbitrarily large power-of-two roots make these known bounded
nonperiodic examples. The initial endpoint is about \(8v/9\), so this does
not refute weights designed for a much smaller positive source window.

The [[research/models_computation/moving_scale_hubs/evidence/_index|retained evidence]]
constructs the finite collisions on both ternary signs and the quinary map,
the exact small positive window, 64 burst lengths, twelve regeneration
examples and ten ordinary inverse-weight paths. Infinite counterfamilies are
proved on their claim pages; no finite quinary trace proves divergence.

The remaining inverse route needs additional root, source-budget, core or
nonlocal information, together with a complete distinct-source depth sum.
No such upper supplier has been constructed here. This limitation is narrower
than a claim that inverse arithmetic or maximal credit must fail.
