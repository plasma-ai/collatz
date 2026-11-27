---
name: research/models_computation/relational_induction/original_price_clauses/transport
desc: "Exact failures of locality, generic finite-word transfer and certificate-depth descent, with the surviving original-conditioned domain."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:27:12Z
---

# research/models_computation/relational_induction/original_price_clauses/transport

***

The actual hard domain is stronger than a generic convergent pair:

    n=2^b+h, 1<h<2^b, n odd, T^i(n)>=n for 1<=i<=b,
    y=T^b(h), k=#O in the shared b-letter prefix,
    h<=y<3^k, b<sigma(h)<=tau(h)=t.

These conditions come from
[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_index|L8264]].
The following failed shortcuts do not eliminate a method using all of
them and the complete original head certificate.

## Payments need not have height O(n)

For every even L>=4, let n=2^L-1 and h=2^(L-1)-1. The native
words O^L EE and O^(L-1) EO meet at (3^L-1)/4. Every source
point through this merger is at least n, while the merger height divided
by n tends to infinity. This is the true top-bit head, not a freely
chosen companion. It directly refutes a uniform O(n) bound on all
payments. L8264 proves the family; the present evidence replays even
L through 256. L8267 gives a distinct high family on the complementary
mixed-state interface.

Under induction, K_n=union of Orb(m) for 0<m<n is finite. Its
maximum is therefore finite, but no linear bound in n follows. At
n=27 the whole true head orbit is below 27, while the source's
trajectory rises much higher before paying. Both high head orbits and
high excursions above low head orbits must remain possible.

## A head contraction does not transfer to the source window

At the actual hard original n=27,h=11,b=4, the shared prefix gives
(y,k)=(20,3) and source 47. In the next 16 letters the head has six
odd steps, the source twelve. After five suffix letters the head is
at 2 while the source is at 121. Thus head-window contraction or
head-terminal synchronization is not a valid source bound. This does
not refute the full 2*tau(h) source-run budget of B2.

The parity coding identity pi_k=Q o (+3^k) o Q^(-1) is a 2-adic
isometry and preserves uniform finite-word measure. It provides no
contraction inequality by itself.
[[theory/models_computation/relational_induction/L8269_finite_word_certified_heads/_index|L8269]]
shows that every finite source word occurs beside a generic positive
certified head, even with y<3^k when k may vary. The original hard
domain is not realized by that construction. A transfer using its full
provenance remains open.

## A smaller inverse sibling can have a longer certificate

For odd h and n=2^b+h, the first source step is

    T(n)=m+2^b, m=T(h)+2^(b-1),
    n-m=(2^b-h-1)/2.

Off the Mersenne boundary m<n, but tau(m)<tau(h) is false.
The retained literal counterexamples are

| n | h | tau(h) | m | tau(m) |
| --- | --- | --- | --- | --- |
| 11 | 3 | 4 | 9 | 12 |
| 27 | 11 | 9 | 25 | 15 |
| 39 | 7 | 10 | 27 | 69 |
| 71 | 7 | 10 | 43 | 19 |
| 8388891 | 283 | 39 | 4194729 | 175 |

All are hard originals through b. At n=39 the new pair (59,27)
is itself a top-bit pair, so restricting to that case does not fix the
rank. Its original induction price remains 39; a theorem licensed by
price 59 cannot be invoked below 39. This refutes certificate depth as
the proposed decreasing rank, not all full-history relations.

There is also a counterexample to choosing a different incoming head
to avoid the clock increase. At n=3175 the genuine head 1127 has
first-1 time 88, while the paid terminal
T^26(3175)=6113=T^13(2543) has first-1 time 100. Every incoming
head at 6113 therefore has first-1 time at least 100. The
[[research/models_computation/relational_induction/original_price_clauses/progression_returns/first_paid_clock|complete native witness and proof]]
exclude all replacements at that terminal with time at most 88.
They leave the smaller-original call 2543<3175 valid.

## The remaining word-carry obligation

With a fixed complete original head certificate and the full source
prefix, the numerator N_W in
[[research/models_computation/relational_induction/top_bit_trace/word_carries|the word-carry interface]]
satisfies exactly N_W=3^d*2^ell*J_W(T^ell(n)). This expresses a
local displacement; it does not charge a change from W to another word.
A bound controlling successive recharges from the same original head
certificate is still missing. The local payment clauses here give an
alternative source of successful leaves, not that global inequality.
