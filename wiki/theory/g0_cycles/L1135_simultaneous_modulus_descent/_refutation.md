---
name: theory/g0_cycles/L1135_simultaneous_modulus_descent/_refutation
desc: >-
  Exact eight-neighbor minima, optimal escape barriers, enlarged-spread source reductions, and the failure point of an integer-height repair.
tags: []
sources: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:05:22Z
---

# theory/g0_cycles/L1135_simultaneous_modulus_descent/_refutation

***

This is an author-recorded refutation of two specific universal selectors.
All indices are cyclic. The full conductor and rotated numerators are
those in the statement. They satisfy $2^{e_i}\rho_{i+1}=3\rho_i+D$.
For an integer $n$, let $p_6(n)$ remove every factor of 2 and 3 from
$|n|$. Since $D$ is prime to six, $H(n/D)=p_6(n)/D$.

Write $P$ for a nonzero weighted pair with $H<1$, and $Q$ for a positive
four-sum with $H<1$, allowing repeated phases. Both contradict integer
closure. For each $M$, the complete minimum-pair table modulo $M$ gives
$F$ by matching opposite residues. A second implementation minimizes
states before forming pair sums. Both cover every four-tuple and agree
exactly on the stated cells.

Only finitely many cells can have finite $F\ge1$, because then
$M\le4x_{\max}$. Thus either proposed strict rank would force $Q$
from failure of $P$. This per-word finite termination bound is not a
uniform existence proof.

The envelope used below is

$$
\lfloor C\rfloor h_i\le x_i<z\lceil C\rceil h_i,\qquad
h_i=3^i/2^{E_i},\quad z=2^A/3^K,\quad C=x_0. \tag{E}
$$

Its proof and the exact lifted transfer are in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|residue-height construction]].
Local word windows supply residues without requiring a chosen four-tuple.

## Exact counterwords

Use the exact word asset
wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json.
All swap indices below are zero-based. Let J compose swaps (155,147) and
(149,145). Let V additionally swap (185,135). Both have K=306, A=485,
m=110 and are primitive since gcd(306,485)=1. Their common full conductor is

    D=102065376400825306534437391838939444403106454408085639783964140880896699835673006969445010534504805079858638689074275443284439551032910142670903.

The comparisons below are exact rational comparisons, not numerical
tolerances. The checkers reconstruct both words from the asset, compute
exact pair minima by two formulations, and compare rational numbers.

For J the central value lies strictly between 1 and 2, and every one
of the eight neighboring values is strictly larger. For V the central
value lies strictly between 1 and 2, and all eight neighboring values
are strictly larger than 2. Complete exact fractions and minimizing
indices are emitted by the evidence driver; all comparisons are rational.

For J the center tuple is (167,170,170,189), and its F numerator over D is

    104761750766419472616076278182669822050104410411018806409959906013992670210994755027271615233236092702031204163212240164666979387218629785883687.

Every nontrivial move with |delta a|,|delta b|<=1 raises F. The exact
smallest unavoidable barrier is F(4,8) lying in (1.7000067628,1.7000067629), attained on

    (4,7) -> (4,8) -> (4,9),

whose final F is a value in (0.6687259479,0.6687259480) with tuple (142,152,155,159).
The lower bound is the smallest first-neighbor value, and the displayed
path attains it, proving global optimality among all eight-neighbor paths.
The independently constructed envelope (E) sums to less than 210808 at
this tuple, below M=314928. The earlier tuple's full smooth divisor is
exactly 34992, so simply increasing its modulus cannot give the escape.
J also has Q at M=65536, tuple (156,162,167,169).

A natural repair allows a temporary rise of F within its integer interval:
rank the rejected vertices lexicographically by (floor F,-M). This repair
passes every rejecting vertex of the canonical word, both old single-swap
words and J. It is nevertheless false. On V the center has 1<F<2 and
every one of its eight neighbors has F>2. Its center tuple is
(153,156,166,167), with numerator over D

    132243103972226742471337219335478183266655878176091291821112227559004932572007408131491757875750214110742646912193154926764935249731070134177919.

Its exact optimal barrier is a value in (2.1842050189,2.1842050190), attained along

    (4,7) -> (5,6) -> (6,6) -> (7,6),
       F: 1.29567..., 2.18420..., 1.09210..., 0.54605....

The last three vertices use (157,159,159,175); the final modulus is
93312. Envelope (E) gives a sum below 50968, strictly below that modulus.
Again the center tuple's full smooth divisor is 34992. V also has Q at
M=32768, tuple (156,157,172,172). Thus neither word refutes a union supplier.

### Qualification that P really fails on both words

Each word has its own exact finite remainder and tail reduction. J satisfies D<min rho, max rho<2^20 min rho and max rho<2^512.
Its least positive p-adic axis residues are
12247446961256478184703025061779 and 1242438252608799023862730.
The real mixed reduction has eta>147431/10000000000 and cutoff 69.

V needs the larger spread max rho<2^24 min rho, still with max rho<2^512
and D<min rho. The source specialization recorded in L1057 extends as follows. The source height
choices log A1=2 and log A2=512 do not change; neither do its p-adic
bound 300000(log t+12)^2 and 10^12 axis cap. At a>=129 the enlarged
spread is still below 2^128, and at b>=65 it is below the corresponding
half-power threshold, so the v3>=80 and v2>=96 tests remain sufficient.
For positive mixed exponents the weight must be less than 2^25; the
24-by-24 rectangle contains every remaining possibility. For opposite
mixed signs the real comparison becomes |a-t log2 3|<25, hence a<2t+25.
The Matveev cutoff 10^20 is unchanged because log(2*10^20+25)<62.
The same rational approximation

    p=3864812267597295609689840565,
    q=2438425051595107335801557824

gives eta>1183573/250000000000, cutoff 70. The least positive axis
residues are 77635341447919541691140904717433 and
234550900467679168719209. Every enlarged finite remainder was checked.
These statements rely on the same published Bugeaud-Laurent and Matveev
theorems as L1057. The computations check their explicit application,
not independent proofs of those source theorems.

## Integer heights: the exact interface and the failed repair

Fix M and an occupied phase with exponent e. Write r=x mod M in [0,M),
q=(x-r)/M, and let r_tilde=x mod 2^e M. Put

    eta=(r_tilde-r)/M in {0,...,2^e-1},
    t=(3r_tilde+1)/2^e,
    r_next=t mod M,
    k=floor(t/M) in {0,1,2}.

The local congruence makes t integral. The exact transfer is

    q=2^e q_tilde+eta,       q_next=3q_tilde+k.                  (I1)

On an integer orbit q and q_tilde are nonnegative integers, so

    q_next=3 floor(q/2^e)+k,
    sum q_i=3 sum floor(q_i/2^e_i)+sum k_i.                     (I2)

Range-only use of (I2) cannot exclude cycles: the 3x-1 odd cycle 5,7,
with e=(1,2), at M=2 has q=(2,3), eta=(0,3), k=(0,2), and satisfies
it exactly. The sign and the lifted residues must remain coupled.

At M=1, F(0,0)=4x_min. Its reduced denominator is odd, so integral
F(0,0) is equivalent to integral x_min, hence full cycle closure. An
integer-only no-trap statement for all nontrivial cycles therefore does
not become an independently weaker premise merely by using this rank.
Also replacing x_i by rho_i makes J and V positive integer cycles of
2^e_i rho_next=3rho_i+D. Since D is a 6-unit, zero-congruence patterns
are unchanged and all F values are multiplied by D. Their strict scalar
traps survive. This rules out a rank proof using just integral heights and
arbitrary positive forcing; it says nothing against a literal +1 theorem.

The attempted unit-error repair exposes exactly where +1 matters. If four
states have the same e, their sum S transports to

    S'=(3S+4)/2^e.

Taking M'=3M/2^e gives S'/M'=S/M+4/(3M), an attractive small real error.
But for e=1 or 2 and a>=e, an integer S=0 mod M yields

    S' = 4/2^e mod M',

which is nonzero modulo 3. For e>2 such a quartet with S divisible by
2^e cannot occur on an integer orbit, because 3S+4 is not divisible by
2^e. Correcting by 4/2^e restores a zero residue but gives exactly
S'-4/2^e=(3/2^e)S, with unchanged H. With unequal exponents, clearing
denominators produces weights 2^(E-e_i) and increases coefficient mass.
No proved size decrease accompanies them. This is the failure point of
the proposed floor argument, rather than a general impossibility theorem
about all integer-height constructions.

## Consumed source interfaces and controls

The infinite-weight statements use Bugeaud–Laurent Theorem 3 for the
rational $p$-adic logarithms at $(q,p)=(2,3),(3,2)$ with logarithmic
height allowances $(2,512)$, and Matveev Corollary 2.3, display (2.6),
on $(2,3,\rho_i/\rho_j)$ with height allowances $(1,2,512)$ and
coefficients $(a,-t,-1)$. The exact versions and elementary constants
are stated in
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation|L1057's source specialization]].
Only these published estimates are imported. Neither a source proof nor
an independent examination is asserted. Complete ordinary, axis,
same-sign mixed and opposite-sign mixed remainders are recomputed for
both words by [the evidence](evidence/_index.md).

All nonzero certificate expressions on a single integer cycle lie in
$\mathbb Z[1/6]$ and therefore have positive integer norm. This keeps
the trivial positive cycle, the negative $3x+1$ cycles through
$-1,-5,-17$, positive $3x-1$ cycles through $5,17$, and positive
$5x+1$ cycles through $13,17$. Rational counterwords do not disprove
an assertion restricted to actual positive integer cycles.
