---
name: theory/models_computation/source_elimination/L10057_guarded_native_exit_payments/_proof
desc: "Three exact positive donor progressions beat the unchanged original rank, with native clocks and explicit limits on repeating their entry guards."
tags: []
sources: []
created: 2026-10-28T20:13:47Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10057_guarded_native_exit_payments/_proof

***

Use O=(3x+1)/2 and E=x/2. For a native word with length t and o odd
letters, its map is (3^o x+C)/2^t. An O at position i sends
C to 3C+2^i; E leaves C unchanged. A fixed word specifies exactly one
native residue modulo 2^t, as proved in
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050]].
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
Thus checking the base head and divisibility of each progression stride
by the relevant binary modulus proves nativeness for every parameter.

## Two original entry guards

For u>=0, put

\[
n=807+7558272u,\qquad h=447+4194304u.
\]

The source starts with B=1110110. Its clock-five word 11101 and the
donor's clock-twenty word 11111101110010111100 give

\[
T^5(n)=\frac{81n+73}{32}
      =\frac{3^{14}h+6350777}{2^{20}}=T^{20}(h).
\]

Equivalently h=(32768n-48873)/59049. Both base words are native;
7558272=128*59049 and 4194304=2^22 preserve them. The source is
0 modulo 3, so R=rho(n)=n+1. For b=v3(h+1), the full donor price is
Q=2^b(h+1)/3^b<=h+1<R. Both heads are positive and odd. Source ranks
through clock five are R at clocks 0 through 2 and
(27n+35)/16 at clocks 3 through 5; the latter exceeds R. No forward
rank decrease has paid the source at this merger.

The second family is

\[
n=4699+279936u,\qquad h=4399+262144u.
\]

The source starts with A=1101110. The donor word 11110101010 has
length 11, odd count 7 and constant 2939, and

\[
T^{11}(h)=\frac{2187h+2939}{2048}=n.
\]

The source stride is 128*2187 and the donor stride is 2^18, preserving
all native letters. The source is 1 modulo 3, so R=n+1; the complete
price Q=2^b(h+1)/3^b, b=v3(h+1), obeys Q<=h+1<R. The source
meeting clock is zero. Its ternary entry guard is n=325 modulo 2187.

For either family fix any additional finite GE block code. After the first
seven letters, the source stride divided by 128 is odd. The unique binary
source residue of that extended word therefore fixes exactly one u modulo
a power of 2. Arbitrarily large positive lifts preserve the same donor
formula, price and clocks. This proves finite extensions, not one integer
realizing an infinite prescribed word.

## Exact limitation on repeating these entry guards

The first family requires n=807 modulo 59049, hence 3 divides n. After
the first O, every value along a persistent GE word is 3-free: O produces
2 modulo 3, and E preserves nondivisibility. That family cannot recur.

For the second family consider any clock t>=14. The two preceding full
blocks have multiplier numerator 243^2, divisible by 2187. At every phase
of the present block, the source residue modulo 2187 therefore depends
only on those two blocks and that phase, since powers of 2 are invertible.
Compose each of the eight three-block choices through phases 0,...,6
of its third block. The complete union is

\[
\{263,395,593,719,992,1079,1291,1390,1453,1633,1937,2177,2180\}.
\]

It excludes 325. This finite calculation implies the all-time statement
because the old coefficient has vanished modulo 2187; it is not a time
cutoff. Both guards remain genuine entry payments, but neither supplies
late recurring cuts of a persistent GE word.

## Payment after an actual exit

For u>=0 put

\[
n=2139+98304u,\qquad h=2031+93312u.
\]

Both are positive odd heads with 3-free increments. Hence

\[
R=2140+98304u,\quad Q=2032+93312u,\quad R-Q=108+4992u>0.
\]

Their entire native words are 11011101111100 and 111101, of lengths
14 and 6. The source's GE prefix first fails at zero-based clock 10.
Composing the full words proves

\[
T^{14}(n)=\frac{59049n+96749}{16384}
        =7715+354294u
        =\frac{243h+227}{64}=T^6(h).
\]

Both strides preserve the words. Direct substitution into the source
prefixes, taking the full odd part at each even checkpoint, gives

| source clocks | complete canonical rank |
| --- | --- |
| 0,1 | 2140+98304u |
| 2,3,4,5 | 2408+110592u |
| 6,7,8,9,10,11 | 4064+186624u |
| 12,13,14 | 5144+236196u |

All exceed or equal R, so this eligible donor pays after the actual exit
and before any forward rank decrease. The meeting endpoint is odd.
At clock seven the source is x=4063+186624u and h=(x-1)/2. This is
the B-address reduction of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150's positive source construction]];
the explicit calculation here checks that its price beats the earlier
original R. A factor-two decrease from a later checkpoint is not by itself
such a comparison.

For all three families the displayed donor word fails at its second bit on
the base head under both 3x-1 and 5x+1. No guard is exported to those maps.
The full control cycles through 5 and 17 for 3x-1 and through 13 and 17
for 5x+1 remain in the common evidence. These controls test the scope of
the native formulas; they are not termination claims for either map.
