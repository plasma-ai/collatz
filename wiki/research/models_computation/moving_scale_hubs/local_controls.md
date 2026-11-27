---
name: research/models_computation/moving_scale_hubs/local_controls
title: "A control for the short-cell maximal argument"
desc: "An altered map shares any fixed short parity depth and all corresponding cell contractions, while its explicit integer spine grows forever."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# A control for the short-cell maximal argument

***

The [[theory/models_computation/moving_scale_hubs/L5972_short_cell_maximal_barrier/_index|finite-depth control theorem]]
rules out deriving the complete maximal supplier from short-cell contraction
and generic graph facts alone. It is author-recorded and does not refute an
upper estimate for the actual Collatz map.

Fix \(m\ge4\), keep the even branch, and subtract \(2^{m-1}\) from the
usual odd branch exactly when \(\nu_2(n+1)=m\). The resulting positive
map \(G_m\) has indegree at most two and obeys the same affine upper growth
bound. Its first \(m\) parity bits agree with the usual map at every input,
so every odd-spaced \(2^b\)-point cell, \(b\le m\), still enumerates
all words. The upper virtual-path coupling proves the same guarded
quarter-power contraction for each such cell.

Yet

\[
G_m(2^mz-1)=2^m\lfloor3z/2\rfloor-1.
\]

Every \(z\ge2\) grows strictly forever. This is a proved positive-density
family of unbounded ordinary integer orbits for this altered map. For
\(m=4\) one path begins
\(31,47,63,95,143,207,303,447,671,\ldots\). The infinite conclusion
comes from the formula, not from those displayed initial values.

With \(R=2^k,H=R^3\), the first-block potential is at most
\(R^{1+(\log_2 3)/4}=o(R^{45/32})\), while final frozen potential is
at least \(R^{3/4}(\lfloor R/2^m\rfloor-1)\). The complete maximum
cannot be subcritical even at exponent \(159/100\). The control therefore
decides against a proof that uses only the retained finite-depth cell facts,
positivity, indegree, the generic growth envelope and complete stopping.

The actual-map facts it loses are precise. At depth \(m+1\), inputs
\(2^m-1\) and \(2^{m+1}-1\) share the all-odd word. Changed odd images
also leave residue 2 modulo 3. Thus unrestricted-depth coding and the
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|exact odd-image spatial identity]]
are outside this obstruction. They remain possible inputs to the
[[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|open actual-cohort maximal bound]].

The [[research/models_computation/moving_scale_hubs/evidence/_index|finite check]]
reconstructs the spine for parameters 1 through 256, 401 admissible cells
at each \(m=4,5,6\), exact quarter-root enclosures, and the lost next-depth
bijection. No claim of divergence for \(5x+1\) is involved.
