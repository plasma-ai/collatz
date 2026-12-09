---
name: theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance/_proof
desc: "Proof of L8998."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance/_proof

***

Choose the two blocks independently and fairly for an existence
argument. For a>=0,b>=1,r>=2 let E_(a,b,r) be the event that the bit
prefix is U V^r with |U|=a,|V|=b. Put N=a+b and j=(r-1)b, and
call the event forbidden when N>=768 and 6j>=N.

Conditional on the first a+b bits, periodicity determines the remaining
j bits. At least floor(j/4)-1 entirely new blocks lie in that interval.
Each of their independent binary choices is fixed if the event occurs,
so Pr(E)<=2^(1-floor(j/4)). For a fixed j there are at most j divisors b
and at most 6j possible a. Necessarily j>=128. Grouping four consecutive
j values gives

    sum_forbidden Pr(E)
      <=768*sum_(h>=32)(h+1)^2/2^h
       =1737/4194304<1/4.

An infinite avoiding code therefore exists. It can be chosen computably.
Let Z count forbidden events. Each conditional expectation after a finite
choice prefix is computable: finite sums are rational cylinder counts,
and the explicit geometric tail above, multiplied by at most 2^n after
n fixed choices, bounds the conditional tail. Choose at each step the
child with smaller approximate expectation, using errors epsilon_n with
sum 2*epsilon_n<1/4. Child expectations average their parent's, so all
chosen prefixes have expectation below one half. A forbidden event could
not become fully determined as true, which would give expectation at
least one. This defines a computable infinite avoiding code. A supposed
eventual period, enlarged to a long multiple and repeated sufficiently,
would give a forbidden event, so the code is not eventually periodic.

Finite parity coding is a compatible bijection on residues modulo 2^u:
each next source bit flips the next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus the computable code has
a unique computable 2-adic source. This does not make it an ordinary integer.
For any code made of these blocks, o_N>=3N/4-1/4 and every complete
block multiplies lambda by 27/16. For N>=768, avoidance gives L<7N/6,
where L=|U|+r|V|. Consequently

    2^L/3^(o_N)<3^(1/4)*(2^14/3^9)^(N/12) -> 0.

Zeros have spacings 3,4,5. In V V its circular zero gaps are at least
three, so V has at least 2|V|/3 odd letters. For |V|>=3 its multiplier
is at least 9/8; for |V|=1,2 repetition forces all letters odd.
Therefore P_V/(P_V-Q_V)<=9. Nonnegative additive terms make each
exact source lower price at most 9*2^L/P_(UV), bounded as above.
There are only finitely many pairs (|U|,|V|) with N<768, and each has
bounded repetitions by nonperiodicity. Their prices are bounded too.

This bounds numerical inequalities, not simultaneous congruence admission
by any ordinary integer. The finite retained witness is 1024 blocks,
4096 letters and 3072 odd letters; all 7506 repeated periods are checked
at every bit offset and every period length. It is a separate finite
witness, not a claimed prefix of the conditional-expectation construction.
