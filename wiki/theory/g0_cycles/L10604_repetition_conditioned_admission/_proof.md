---
name: theory/g0_cycles/L10604_repetition_conditioned_admission/_proof
desc: "Repetition changes the admission modulus in the primitive word count, and a unique full-length native class can descend to a shorter target at the same presented counts."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10604_repetition_conditioned_admission/_proof

***

Writing the carry of j identical blocks and grouping by block gives

    C_m(u^j)=E_j C_m(u),
    E_j=(2^A-m^K)/(2^(A/j)-m^(K/j)).

Hence d|C_m(u^j) exactly when d/gcd(d,abs(E_j)) divides C_m(u).
The indicator that a word has primitive period K is the sum of mu(j)
over its repetition divisors j. Sum that identity over all admitted
words. The repeated subfamilies are exactly those just counted, so the
stated inversion follows. Admission is rotation invariant because
2 and m are units modulo d and rotating a carry multiplies it by a unit
modulo D. Every primitive admitted rotation class has K distinct words,
which accounts for the factor K on the left.

The native witness has

    e=(1,1,1,1,1,2,1,2,1,2,5,1,1,1,3),
    x=(179,275,419,635,959,1445,1087,1637,1231,1853,
       1393,131,203,311,473).

Here D=2428309 and d=D/gcd(D,13)=186793. Enumeration of all
binomial(23,14)=817190 positive words gives 50 admitted words:
15 primitive full-length words in one class and 35 words in seven
primitive five-classes. The source-selected minimum of balanced columns
0,5,10, normalized by a constant shift, is

    h=(0,1,1,2,2,3,3,3,3,3,3,0,0,1,1).

Its target word is (2,1,2,1,2) repeated three times, and direct closure
gives the five ordinary phases (421,319,485,367,557). Each satisfies
2^v_i y_(i+1)=3y_i+13, including the seam. The original source is
primitive; only the shorter target is presented repeatedly. The actual
rank therefore falls from (15,1853) to (5,557).

The executable evidence also verifies the inversion at 22 exact
divisor/slice pairs. For (K,A,m,d)=(6,10,3,59), all six admitted words
are repetitions, so H_d=0. Their repetition factor absorbs d and the
block admission modulus is one, not 59. A naive mean using the original
modulus cannot treat these repetition events as independent samples.

A changed-count example is the ordinary 3x-1 source word 1112114,
phases (17,25,37,55,41,61,91). It is the only primitive admitted class
in its (7,11) slice, but (x_2-x_0)/4=5 closes on (5,7), word 12.
Both examples invalidate the proposed necessary full-length-count premise;
neither proves a uniform supplier for ordinary positive unit sources.
