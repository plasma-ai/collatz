---
name: theory/models_computation/pair_trace/L6057_computable_bounded_margin/_proof
desc: "A positive-measure closed class of dense words has bounded repetition margin and admits a computable element."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6057_computable_bounded_margin/_proof

Define the orbit-point margin as in the repetition claim:
M=m-o log2(3)-O_t log2(3)+t for any repetition of period ell and
length m starting at t. Here O_t counts the preceding odd symbols
and o counts the period. In a dense word, triple grouping gives
M<=k-g_0(t+ell)+4log2(3), k=m-ell and g_0=2log2(3)/3-1>1/20.
The last strict inequality follows from 3^40>2^63.

## A computable bounded-margin class

The conclusion below is an infinite-word statement, not an extrapolation of finite random tests. Choose A=110, B=1110 and C=11110 independently with probability
1/3. For fixed
t,ell, requiring a periodic extension of k symbols after its first period
forces at least floor(k/5)-2 fresh complete blocks. Thus its probability
is at most 3^(-floor(k/5)+2); the two partial end blocks account for the
constant. This remains valid after conditioning on the entire period.

For r=t+ell forbid extension of length ceil(r/20)+60. The total probability
of any forbidden event is at most

    sum_(r>=1) r * 3^(-floor(r/100)-10)
      = 14925/3^10 = 4975/19683 < 1/2.              (9)

Every word avoiding these events has bounded ORB margin, by the same
g_0 > 1/20 estimate. More generally the summable exponential event bound
shows that the margin is finite almost surely for these iid dense blocks.
This is a theorem about words, not positive integer diagonals.

It is even possible to choose an avoiding word computably. The event
measures are finite rational cylinder calculations and the tail of (9)
has an effective geometric bound. Hence the measure of the surviving
closed set inside any finite block cylinder is computable. Starting with
its positive measure, choose a child cylinder whose measure is provably
positive, and repeat. At least one such child always exists; successive
approximations detect positivity. The resulting computable word stays
in the closed survivor set. Thus mere computability of an integer orbit's
word cannot supply the missing repetition theorem.



To justify the almost-sure statement, replace 60 in the forbidden
extension length by an integer C tending to infinity. The same
summable union bound tends to zero with C. A word with infinite
margin belongs to every such bad-event union, so it has measure zero.
For the fixed C=60 surviving set, k<ceil((t+ell)/20)+60 yields
a finite uniform margin bound directly. Computability of a selected
word is a property of formal symbols; it neither creates nor excludes
an ordinary positive integer with those parities. A separate source
arithmetic argument is still required.

No finite executable check is offered as evidence for the measure or
computable-selection proof. The exact series bound and its effective
tail are the mathematical construction. Finite random samples are not
premises of either conclusion.
