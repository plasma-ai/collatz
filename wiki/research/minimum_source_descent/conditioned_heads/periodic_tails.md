---
name: research/minimum_source_descent/conditioned_heads/periodic_tails
desc: "Nonuniform kernel tails at periodic rational references and their limitation."
tags: []
sources: []
created: 2026-10-29T21:14:16Z
updated: 2026-10-29T21:14:16Z
---

# research/minimum_source_descent/conditioned_heads/periodic_tails

***

Use the forced-residue kernel G_J and lambda=9/8 from
[[theory/models_computation/minimum_heads/L12179_divergent_mean_head_kernel/_index|L12179's kernel argument]]. Put rho=162/169. These are author
derivations for structured reference words, not a uniform bound on the
minimum's unknown word.

## Periodic rational references: a real extension and its exact limit

There is an extension beyond the integer cycle, but its constant is not
uniform. Let q>1 be positive rational with reduced denominator d prime to
6. Suppose q is not periodic under the native rational 3x-1 map, where
parity is the numerator parity in the odd denominator lattice. Inverse
paths stay in d^(-1) Z and above 1: a forward point at most 1 can never
reach q>1. No point can repeat on a path to a nonperiodic q.

Set beta=169/81. Odd steps at inputs >=9 multiply the square potential by
at least beta. Odd steps at inputs between 1 and 9 multiply it by more
than one, and there are at most 8d distinct lattice points in that interval.
Even steps divide the square potential by four. Thus every path satisfies

    c^2 <= (q/m)^2 beta^(8d) (729/676)^j.

There is at most one path per endpoint, and
sum_(a>d) (a/d)^(-2) <= d. Therefore

    lambda^(-j) G_j(-q) <= q^2 d beta^(8d) rho^j.          (3.1)

The no-repeat hypothesis is essential. It is satisfied by an alternate
predecessor of a point on a specified rational cycle: that predecessor
cannot itself be periodic, since its next point belongs to the specified
cycle while its edge differs from the cycle's unique incoming cycle edge.

Every periodic Z9 word has a negative rational fixed reference with
denominator dividing 9^p-8^p, prime to 6. It is a native rational cycle,
as the fixed-word equation gives its correct parity residue. The same is
true of its F shadow. All cycle values and their alternate predecessors
have magnitude greater than one. Apply (3.1) to each of the finitely many
alternate predecessors. Heads with fewer than J odds are eventually
unpaid as well: the individual-path estimate is at most a constant times
(729/676)^J, whereas the squared original threshold is a positive phase
constant times lambda^J. For an eventually periodic word, a fixed preperiod changes the
thresholds and known-digit counts by fixed factors. Its remaining digits
cost at most G_h<=3^h. The resulting late first-deviation kernel tail
is summable. This concerns new first meetings; an already paid early
head can of course be appended to arbitrarily late targets.

This extension does NOT supply a bound uniform in the word or its period.
Periodic approximants of length p can have denominator 9^p-8^p; the factor
beta^(8d) destroys a limiting argument. Periodic and eventually periodic
words form a null set, and a positive infinite Z9 source cannot be
eventually periodic. Thus this result calibrates the kernel on structured
references but excludes no new actual candidate by itself.

The tempting uniform potential extension is false. Native rational 3x-1
has the cycle

    19/11 -> 23/11 -> 29/11 -> 38/11 -> 19/11

with word 1110. A positive potential multiplying by at least 2 on every
odd step and by at least 1/4 on every even step would increase by at least
2^3/4=2 around this cycle. No such potential exists. This refutes that
potential, not a uniform estimate restricted to the surviving Z9 types.

The periodic denominators and their constants cannot be discarded. The
raw mean-kernel version of a uniform estimate is in fact false, as proved
in L12179, including after any fixed finite past. A progressively
conditioned or clipped first-event estimate remains open. No such
estimate on all nonperiodic surviving types is proved here.
