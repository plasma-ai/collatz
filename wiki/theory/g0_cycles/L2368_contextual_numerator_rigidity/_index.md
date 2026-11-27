---
name: theory/g0_cycles/L2368_contextual_numerator_rigidity
desc: "Full-context numerator laws, an exact inverse-grid criterion and a sharp short-interval rigidity condition."
tags: []
sources: []
id: L2368
statement: |
  Use the complete-word conventions below. Replacing an interval by
  one of the same length and total changes R_full by
  2^E_head*p^n_tail*Delta R_interval. If its sign parity is also retained,
  it changes J_full by epsilon_tail*2^E_head*p^n_tail*Delta J_interval.
  Changes of disjoint intervals with these properties add. For odd p>2,
  positive words of length m and total E have injective unsigned numerator,
  with minimum (p^m-2^m)/(p-2) and width
  (2^(E-m)-1)*(2*p^(m-1)-2^m)/(p-2). If q is coprime to 2p,
  q exceeds that width, and q divides Delta R_full, the single interval
  cannot change. Signed numerators at a fixed positive word are injective
  in the flags. For the positive paired construction at odd forcing f,
  both full residual divisibilities below are equivalent to ordinariness
  of every inverse phase.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:57:03Z
---

# theory/g0_cycles/L2368_contextual_numerator_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2368_contextual_numerator_rigidity/_proof|_proof]]: Exact argument and scope for L2368.

***

## Conventions

For positive exponents a_0,...,a_(t-1), let A_j=sum_(i<j) a_i,
a=A_t, and let eps_j=-1 on the reversal set and +1 elsewhere. Define

    R = sum_j p^(t-1-j) 2^A_j,
    J_0=0, J_(j+1)=eps_j(p J_j-2^A_j), J=J_t.

The paired construction uses H>=1, B=2^H, positive odd forcing f,
an odd number of reversals, a_j>H at each reversal, and 2^a>p^t.
It is the unique positive rational literal cycle with exponents a_j
on both rows at ordinary positions and a_j+H,a_j-H at reversals,
with the row orientation interchanged at each reversal. Its initial
sum and oriented difference are

    S=f(B+1)R/D, W=f(B-1)J/M,
    D=2^a-p^t, M=2^a+p^t;
    l=(S+W)/2, sigma=(S-W)/(2B).

The full residuals are q_D=D/gcd(D,f(B+1)) and
q_M=M/gcd(M,f(B-1)). The inverse-grid criterion is exactly
q_D|R and q_M|J. It is not a license to choose R and J separately.

For an interval, E_head is the exponent total before it, n_tail is
the number of letters after it, and epsilon_tail is the product of
the tail signs. Rank means the lexicographic pair (primitive literal
period, maximum ordinary phase).

**Scope.** The width condition only forbids a single interval with a fixed
clock. It does not forbid sufficiently large intervals or compensating
changes in separated intervals.


**Standing.** Author-recorded, tier 0. No independent verification or solution
of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/_index|The evidence contract separates reconstructed finite inputs from the written uniform arguments]].

## Roadmap

The stated result has no remaining mathematical obligation. Its extension to
arbitrary actual-height sources is not proved.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/_index|The complete-source sketch identifies the missing uniform supplier and primitive-sum obligation]].
