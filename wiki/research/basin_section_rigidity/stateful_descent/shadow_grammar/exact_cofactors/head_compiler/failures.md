---
name: research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/failures
desc: "Exact limits of exponent folding, two-run heads, stopped logarithms, greedy decoding and fixed-suffix repairs."
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/failures

***

These failures concern particular proposed suppliers in the
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|original-preserving capture sketch]].
None refutes the target or the unrestricted inverse language.

## Exponent folding does not pay the original

For K=2^h, h>=1, take canonical original n_h=2^(1+3K/2)-3
and boundary x_h=2*3^K-3. The full cofactor
B_h=(3^K-1)/2^(h+2) is odd and obeys
B_(h+1)=B_h(1+2^(h+1)B_h), B_1=1. The initial odd run has
length h+3 and peak 3^(h+3)B_h-1.

For 1<=j<=h+1, after j odd edges,

    x_j+3=2*(2^(h+2-j)3^j B_h+1).

Its binary valuation is one, ternary valuation zero, and rough unit
greater than one. The state and its canonical owner are still above
n_h. These are arbitrarily long actual no-return prefixes and
failures of ordinary canonical descent. They are not one infinite
trajectory, nor an exclusion of all inverse captures at those clocks.

For even h>=4 the next reflection gives m=3^(2^h)-2>n_h.
The inequality holds at K=16 and strengthens because 3/sqrt8>1.
Reducing a visible exponent label to h+3 therefore does not reduce
the arithmetical state: the full B_h persists. A sound repair must
control B_h or find a different original-preserving event.
`first_tests.py` checks the formulas through h=12 and compares
earlier canonical owners with first smooth returns for K<=256.
For example original 125 gets owner 40 before its first smooth
return, so actual smooth return is an unnecessarily narrow supplier.

## A two-run paying-head rule is false

At h=4 the actual prefix is f=o^7 p o^5 u. In v=-(x+1)
coordinates f(2)=1539475/32768, and ch(f)=-7. The complete decoder
excludes every head of charge <=-8. Its binary counts are only
15,16,17, so this is a complete finite exclusion, not a short-word
search. The corresponding universal two-run payment premise is false.
`two_run_heads.py` also tests one-run prefixes through length 64,
all four two-run endings for 2<=t<=16, 0<=k<=16, and actual
first two runs for h<=64. No all-length two-run theorem is inferred.
Allowing general tails and residual heads supplies the repaired
infinite productions of
[[theory/models_computation/L5845_guarded_long_packet_captures/_index|L5845]].

## A stopped logarithm estimate does not force a return

While the original n remains unpaid, every actual raw-row input
x_i>=n, since ordinary forward descent is an allowed certificate.
The exact product equation therefore improves to

    |sum_i log(1+c_i/(x_i+3))| <= 7k/(n+3).

This removes the crude 4^k loss in
[[theory/models_computation/L5842_fixed_row_first_returns/_index|the fixed-row estimate]],
but neither bounds k nor supplies a same-unit return. On unequal
units the exact product contains an additional factor w_end/w_start.
At original 13, boundary 15 takes one o step to 23; the product
is 26/27, including rough-unit factor 13. Dropping it would give
the false value 2/27.

Already one o row from x=2*3^K-3, K even, has
w_end=(3^(K+1)-1)/2 and logarithmic correction
log(1-3^(-K-1)). This tends to zero on actual integer inputs.
A three-log estimate has a growing cofactor height, so inserting
that logarithm repairs the equation without supplying the missing
occurrence theorem. A rank must retain the full cofactor.

## Greedy divisions and p runs lose the needed information

For g=uooop, g(0)=-59/128. The greedy choice of a legal ternary
division that still passes a size bound chooses U and gets stuck,
although PVVVP and PVVVU are valid zero heads. At g=uppu it gives
UPPU with ternary count two, losing PVVUU with count four. At
g=uoppu it loses the productive count-five head PVUVVU.
[[theory/models_computation/L5843_affine_count_decoder/_index|The complete count decoder repairs this loss]]
without a branch heuristic.

For -3/8<v<-1/4 every successful zero head starts P: V and U
enter (-1/4,0), whose inverse words cannot reach zero. The map
p(v) remains in that strip, and P(p(v))=v. Thus any appended p
preserves the complete set of zero-head ternary counts there.
Every negative shadow approaches -1/3 under repeated p, proving
eventual all-length stabilization. Appending any forward letter
preserves each existing excess e=a_H-a_g by prepending its inverse
to the head, but preservation is not strict growth. A long actual
p run can still provide ordinary descent and must remain available.

## Repairs and their distinct remaining gaps

The unshifted zero-head compiler fails at every tail of the completed
original 13. The terminal-signature proof and its asynchronous
owner 9 are
[[theory/models_computation/L5846_zero_head_coverage_failure/_index|L5846's exact obstruction and repair]].
That fixed suffix fails on packet counts r>=5, so it cannot replace
a variable-count production. Residual reserve repairs the false
rule that a failed fully stripped finisher permits discarding an
excess. Full cycle heads repair additional finite-t zero-intermediate
failures at h=12,48. All retain actual guards and smaller endpoints.

The fixed-tail normal form is complete, but g, its offset D and
its cutoff T_g can grow together along the unpaid actual orbit.
Its inner rank b is not an outer rank. The remaining input is an
arithmetic selection or well-founded transfer rule on actual prefixes,
with one unchanged original and every alternative supplier retained.
The tested larger language survives; universal occurrence is open.
