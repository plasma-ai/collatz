---
name: theory/g2_divergence/L4853_dyadic_cycle_repair/_proof
title: The dyadic graph and its actual source
desc: Exact transitions, endpoint guards, complete source payment and an escape repair prove the conditional construction.
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# The dyadic graph and its actual source

***

This proves [[theory/g2_divergence/L4853_dyadic_cycle_repair/_index|L4853]]
at author standing. For a word w of length l and weight s, use
T_w(x)=(3^s x+C(w))/2^l, where the branches are x/2 and (3x+1)/2.
For a pair w,v of equal length, with respective weights s,r, an affine
state H(x)=a x+b changes to

    a'=3^(r-s)a,
    b'=(3^r b+C(v)-a'C(w))/2^l.

Set P(x)=(17x-15)/32, Z(x)=17x/32 and Q(x)=(17x-95)/32.
The complete list of identities T_v H=H' T_w is:

| H | w | v | H' |
| --- | --- | --- | --- |
| P | 1 | 1 | P |
| P | J=11111000011000001 | J'=01001111100110000 | Z |
| P | H=111110000000000111111 | H'=010000111111001011010 | Q |
| Z | 0 | 0 | Z |
| Z | K=0000010101 | K'=1010000100 | P |
| Z | L=000001101111 | L'=110100011010 | Q |
| Q | W=111100 | W'=110110 | Q |
| Q | E=111100010 | E'=101010110 | P |
| Q | F=11110100 | F'=01011011 | Z |

Direct substitution in the coefficient formula proves each row. The
evidence recomputes these identities from the displayed digits, including
all intermediate states. They give a bank of 69 states, with positive
slopes between 17/2592 and 459/32. Finiteness and positivity, rather than
this exact count, are what the infinite transport uses.

## Ordinary endpoint guards

At each P endpoint the future input starts with at least five ones. If
one-letter loops occur, either a later nonloop begins with five ones or
the tape would consist entirely of ones. The latter cannot be the future
of a positive ordinary integer: it would require x=-1 modulo every
power of two. Thus x=31 modulo 32 and P(x) is a positive integer.

At each Z endpoint the same argument with zeros shows that the future
begins with at least five zeros. An ordinary positive integer cannot have
an all-zero future. Hence 32 divides x and Z(x) is a positive integer.
At each Q endpoint the next fixed edge starts 11110, whose unique source
class modulo 32 is 15. Hence Q(x) is integral and positive, since x>=15
and Q(15)=5.

Every fixed edge therefore starts and ends at integral values. From

    3^r y_start+C(v)=2^l y_end

and invertibility of 3^r modulo 2^l, y_start has the unique residue
whose literal l-bit word is v. The positive actual output consequently
follows that word and reaches the stated endpoint. At a common-one loop,
the next P guard supplies six input ones, so P(x)+1=17(x+1)/32 is even;
the output is odd. At a common-zero loop, the next Z guard supplies six
input zeros, so Z(x) is even. Thus the one-letter loops are literal too.
Induction concatenates every edge on the same ordinary output.

## Original-source payment

At initial P, Z and Q, the same guards make their displayed values
integral and positive. All three are strictly smaller than n. For the
fourth acquisition, the input is 1 followed by a Q path, so its first
six bits are 111110 and n=31 modulo 64. At input time one,

    m=Q(T(n))=(51n-173)/64.

It is an integer, positive already at n=31, and less than n. The entire
initial odd step is included in this formula. No later reset pays an
unaccounted original prefix or substitutes a new source.

After acquisition the literal orbits are related synchronously by the
finite positive bank, with the one input-time shift in the fourth case.
Positive slope bounds give divergence equivalence.
[[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553]]
gives H2 equivalence. Discarding a finite prefix changes neither property.
Ordinary leastness then gives exactly the stated language exclusions.

## The escape that the Q state repairs

The negative rational r_0=-49/17 has a first odd step to c=-65/17.
The word W=111100 fixes c: its multiplier is 81/64 and its carry is 65.
Meanwhile P(r_0)=-2 has word 0 followed by all ones. The Q state maps
c to -5, whose word is (110)^infinity. Thus

    T_(110110) Q = Q T_(111100).

For any positive ordinary n with prefix 1W^r11110, the original outputs
P(n) and Q(T(n)) are both paid and integral. The first has an initial zero
and at least 6r ones; the second has the word (110110)^r. At the input
cut x=T^(1+6r)(n), their exact relations are

    T^(1+6r)(P(n))+1 = 9^r(17x+65)/96,
    T^(6r)(Q(T(n))) = (17x-95)/32.

The next five input bits supply the necessary binary guard. All input
homogeneous prefix multipliers in this word are at least one. The
counterburst therefore does not depend on an earlier homogeneous descent.

Such prefixes also have ordinary convergent completions with full input
depth envelope 15. Append a zero tail of length q leading to one: if the
prefix has length M, weight s and carry C, choose q>=1 with
2^(M+q)=C modulo 3^s and 2^(M+q)>C. Its last one makes C a ternary
unit. The order of 2 modulo 3^s is 2*3^(s-1), so arbitrarily large q
exist. The integer n=(2^(M+q)-C)/3^s follows this prefix and reaches
2^q, then one. All input odd runs have length at most five, with initial
length five. Hence D_n(0)=15. This construction supplies different finite
ordinary inputs as r grows, not one divergent orbit.

## Controls and remaining scope

For the unchanged Q loop, the constant coefficient of
T_(110110) Q-Q T_(111100) is -1615/1024 for 3x-1 and -24677/1024 for
5x+1. Both are nonzero. The operation is therefore specific to its stated
map, and the finite graph asserts no cousin exclusion.

The original choices and graph are a conditional construction. H2 does
not supply its bridge words, recurrent centers or initial entry classes.
The Q repair's good displayed prefix also does not control an arbitrary
later output future. The exact joint failure in
[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_index|L4854]]
prevents treating this finite menu as a universal shallow-envelope rule.
All results here are author-recorded; no independent review is claimed.
