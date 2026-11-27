---
name: theory/models_computation/L5843_affine_count_decoder/_proof
desc: "Unique first-letter recursion, complete zero spectra and three-count cycle-head decisions."
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5843_affine_count_decoder/_proof

***

The [[theory/models_computation/L5843_affine_count_decoder/_index|claim's scope]]
is a finite algebraic decision. Use v=-(x+1), so the forward letters are
o(v)=3v/2, u(v)=(3v-1)/4 and p(v)=(v-1)/4. Their inverse letters are
V(v)=2v/3, U(v)=(4v+1)/3 and P(v)=4v+1. A dyadic guard means that the
result remains in Z[1/2]. Counts (a,b) record factors of 3 and 2:
o,V have (1,1), u,U have (1,2), and p,P have (0,2).
Words are applied from left to right; their charge is 2b-3a.

## Unique decoding

Every forward word has the form (3^a v-D)/2^b with D a nonnegative
integer and 0<=a<=b. Peeling its first letter gives:

| First letter | Suffix counts | Suffix offset |
| --- | --- | --- |
| o | (a-1,b-1) | D/2 |
| p | (a,b-2) | (D-3^a)/4 |
| u | (a-1,b-2) | (D-3^(a-1))/4 |

For D>0 even, only o is possible. For D odd, o is impossible;
3^a and 3^(a-1) are opposite residues modulo 4, so at most one of
p and u is possible. If a=0, u is unavailable. Reject a negative
offset, unavailable count, or negative remaining binary cost.
If D=0, every remaining letter must be o, and acceptance requires
a=b>=0. At b=0 acceptance requires a=D=0.

These conditions are necessary by composition. Conversely, an accepted
suffix composed with its selected first letter gives the required
affine word. Induction on b proves uniqueness and completeness. The
same b is a terminating integer rank, decreasing by one or two at
each nonterminal step. The implementation returns the reversed inverse
word, which is uniquely determined by the decoded forward word.

## Zero heads

Suppose g starts with u or p. Then g(0)=-D/2^b with D odd and b equal
to g's binary count: after the initial departure from zero, every
forward numerator remains odd. For a nonintegral negative dyadic,
any guarded inverse word first reaching zero has binary count exactly
b. Indeed its last predecessor is -1/4, followed by U or P; earlier
inverse steps consume exactly their binary counts without reaching an
integer. A nonzero integer cannot later reach zero: all three guarded
inverse maps preserve nonzeroness on integers. Conversely a decoded
word taking zero to -D/2^b gives its guarded inverse zero head.

The counts a=0,...,b-1 therefore enumerate every first-zero head,
each by the unique decoder. Further V loops at zero are excluded
by the first-zero convention. There are O(b^2) integer recursion
steps in total; this is an operation count, not a bit-complexity claim.
No arbitrary inverse depth or P-count bound enters.

## Cycle heads

Let v=A/2^d be reduced. Before the first integer, each inverse step
reduces the denominator exponent by its binary cost, except that the
last U or P can overshoot by one. An integer inverse state that can
reach 2 must be 2 or 3. To see this, reverse the integer part: the
integer-valued forward branches from 2 and 3 are only 2 -> 3 and
3 -> 2. From 3 one final V reaches 2. Extra loops through 2,3 have
charge zero and can be removed.

Thus a reduced head to 2 has binary count b in {d,d+1,d+2}.
For each such b and 0<=a<=b, its forward reverse must satisfy

    (2*3^a-D)/2^b = A/2^d,
    D = 2*3^a-A*2^(b-d).

Decode this integer D with counts (a,b), rejecting negative D.
Every accepted word is a guarded head to 2; every reduced head is
included. Restricting 2b-3a to any specified cap gives a complete
finite decision. For integer inputs the same rule includes the
empty head at 2 and V at 3, and rejects the other integers.

## Evidence and integrality

The shared `zero_decoder.py` compares complete spectra on 6560 generated
shadows (15544 heads), 3644 arbitrary odd numerators, 1000 deterministic
random words of length 101 and 24200 cycle-head queries. The comparison
implementation branches on inverse dyadic guards, independently of the
first-letter offset recursion. Failures remain effective under `python -O`.

These are formal dyadic decisions. Applying them to a positive original
requires a separate transfer of every ternary guard and a real integer
endpoint below that unchanged original; the decoder alone proves
neither coverage nor Collatz convergence.
