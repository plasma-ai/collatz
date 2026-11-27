---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/conductor_selection
desc: "Full-modulus junction selection, native coprime-conductor repairs and exact limits of generic residue counting."
tags: []
sources: []
created: 2026-10-28T13:33:06Z
updated: 2026-10-28T13:33:06Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/conductor_selection

***

The [[theory/g0_cycles/nonlinear_supported_generation/L9108_junction_charge_and_exchange/_index|junction-charge identity]]
separates the residue requirement from support. For an arc word of
target conductor D', its weighted charge G satisfies

    G=d*C(target)-n_start*D'.

Thus D' divides G exactly when the native target is integral. A
same-sign conductor gives positive states. Nontriviality, support and
smaller global minimum remain independent obligations. In the ordinary
case the full target D' must divide C(target); offset normalization
cannot pay that obligation.

## Exact residue interfaces

For arcs v,u,z with length l and exponent sum A, concatenation gives

    C(vuz)=q^l_z*C(vu)+2^(A_v+A_u)*C(z).

For fixed target type, put E'=|D'|/gcd(|D'|,|d|). The admissible third
arc residue is therefore

    C(z)=-q^l_z*C(vu)*2^(-A_v-A_u) modulo E'.

The inverse exists because E' is odd. Grouping third arcs by type and
residue gives an exact finite join when a finite source-arc inventory
is specified. Disjoint equal-clock block choices similarly join by
their additive carry changes. Neither interface proves that a matching
row exists, pays its target states, or bounds an unbounded neighbor graph.

For positive ordinary source conductor D=2^A-3^k, a net one-product
change with the same exponent sum gives conductor 2^A-3^(k-1), and

    gcd(2^A-3^k,2^A-3^(k-1))=1.

Indeed a common divisor would divide 2*3^(k-1), whereas the source
conductor is prime to 6. More generally conductor-sharing congruences
are kernels of (x,y) -> 2^x*3^(-y) in the unit groups modulo source
prime powers. These exact algebraic facts do not imply an obstruction
to nonlinear generation of a carry divisible by a new target conductor.

## Two distinct failure points

The offset-59 example in L9108 has a true fixed-clock minimum descent
185->149, with effective conductor 5 and mixed junction gaps
(122,-380,122). It fails support at the explicitly listed target
primes. Requiring all junction gaps nonpositive would miss it, and is
in fact vacuous for strict descent by permuting a complete partition.

Conversely the accepted offset-137 and offset-313 recipes in
[[theory/g0_cycles/nonlinear_supported_generation/L9107_accepted_cross_ratio_packets/_index|L9107]]
pay every target state and close with new effective conductor factors.
The source effective conductors are 34381086258471447335 and
15819555456269298664750501; the target values 119 and 13 are coprime
to them. The missing step is ordinary normalization, exactly 1/137
and 11/313. It is false that these packets succeed only because the
offset absorbs the whole conductor. It is also false that paid support
alone makes them ordinary cycles.

The constructive repair is selection driven by already accepted rows,
with support and endpoint conditions imposed jointly with the conductor
test. The cross-ratio recipes first-test that repair beyond the failed
degree-one and pure-product grammars. A universal supply from an ordinary
positive periodic source remains unknown.

## Counting does not force a packet

Indexed subsets can vastly outnumber residues while no nonempty zero
sum exists: one hundred copies of 1 modulo 101 have 2^100 indexed
subsets, but every nonempty sum lies between 1 and 100. Collisions
can give signed differences, which do not establish nonnegative
occupation or accepted row incidences. A generic zero-sum guarantee
requires 101 terms in this cyclic group; one hundred identical units
show sharpness. Any much shorter guarantee needs source arithmetic.

A type (A,k) has exactly binom(A-1,k-1) positive-exponent words,
regardless of how many arc descriptions represent those words. There
is a useful conditional comparison with the full ordinary conductor.
Use [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
at its recorded author standing: for a hypothetical ordinary nontrivial
cycle, m>=33, A/k<8/5 and
m<(2^18433/3)*k^(17/3). Its evidence is not independently verified
by the present witness replay. These premises give

    binom(A-1,k-1) < (29/10)^k,
    D > 3^k/(2^18434*k^6).

For the first bound, the binomial entropy bound at A/k<8/5 gives base
(8/5)^(8/5)/(3/5)^(3/5), smaller than 29/10 because
8^8*10^5 < 29^5*5^5*3^3. For the second, every positive word has
C>=3^k-2^k, while D=C/m. The stated weaker denominator follows from
the minimum bound above.

For k>=1,000,000 the conductor lower bound exceeds the word-count
upper bound. Indeed (30/29)^29>2, so their ratio is larger than
2^floor(k/29)/(2^18434*k^6). At the endpoint k<2^20 and
floor(k/29)>18434+120; thereafter
k/29-1-6*log_2(k)-18434 increases. This excludes a direct
more-words-than-residues argument at that clock and in that range,
conditional on the cited minimum estimate. It does not exclude
special congruences, changed clocks or a justified signed-to-positive
occupation conversion. Raw counts of arc descriptions do not prove
a necessary density rate for successful selection.

Finally the absolute-value power-difference shortcut must retain signs:
3^3-2^2=23=2^5-3^2 already refutes uniqueness of the absolute
difference for every c>13. No absolute-value uniqueness premise is
used in L9107 or L9108. A fixed-sign theorem would be a separate
literature input, not something proved by these finite controls.
