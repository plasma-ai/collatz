---
name: theory/models_computation/source_elimination/L12438_conditioned_packet_measure/_proof
title: "A source-conditioned low-cut measure bound: argument"
desc: "The actual packet low cut has homogeneous payer measure below 0.256 and cannot be covered by a finite bank of fixed complete words."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:21:45Z
---

# A source-conditioned low-cut measure bound: argument

[[theory/models_computation/source_elimination/L12438_conditioned_packet_measure/_index|Claim and standing]]

Throughout, T(x)=x/2 for even x and (3x+1)/2 for odd x. A canonical rank
is a positive even integer coprime to 3; its head is one less. Put

\[
D=3^{23}=94143178827,\quad C_0=452462283127,\quad
N=181549864782+188286357654j,\quad
R=\frac{2^{N+36}-C_0}{D}+1.
\]

For every ordinary j>=0, R is canonical and
2^(N-1)<R<2^N. The literal word W0=(OOE)^10 EOOO has length 34,
23 odd letters, and physical constant C0-5*2^34. It sends R-1 to
2^(N+2)-5; its shifted endpoint is H0=2^(N+2)-4.
The full-divisor and parity argument is also supplied in
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433's packet construction]],
which is the dependency used here, not its guarded post-exit payer.

For completeness, P=188286357654=2D satisfies 2^P=1 modulo 3D,
and 2^(N0+36)=C0 modulo 3D. Hence the original head is odd and
divisible by 3. Its binary residue modulo 2^34 is
-C0/D, which yields W0. The inequalities 2^36<D<2^37 and
(2^37-D)2^39>C0-D prove the displayed price bounds since N>=N0>40.
All these small comparisons are recomputed in the evidence.


## Conditioning and the stopped frontier

Binomial lifting gives v3(H0(j)-H0(j'))=24+v3(j-j') for j!=j'.
Thus all parameters share exactly the first 24 ternary digits. For each
k, the remaining k digits permute the 3^k parameter classes modulo
3^k. This defines the uniform parameter-cylinder measure without
identifying a 3-adic realizer with an ordinary original.

Stop each native inverse word at its 24th O. Before that frontier its
admission is completely determined by the forced digits. A word of
length l and b odd letters has normalized leading price and weight

\[
\lambda=2^{l-34}3^{23-b},\qquad
w=\left(\frac{2^{34}}D\right)^2\frac{9^b}{4^l}.
\]

The exact finite certificate tracks `(b,h)` with
h modulo 3^(24-b), together with the number of words at each length.
It starts at h=2^(N0+2)-4 modulo 3^24. E maps h to 2h-1;
O is admitted when 3 divides h and maps it to 2h/3 with one fewer
known trit. States with h=1 modulo 3 have only an increasing E tail;
they can neither reach the frontier nor acquire a new lower slope.

Through length 50 the only state with lambda<=1 is one word with
(l,b)=(34,23), the reverse of W0. Its value is exactly R. Every
later word with b<=24 has lambda>1 by the direct integer comparison
at length 51. The certificate therefore establishes the asserted
pre-frontier exclusion and the exhaustive equality case.

The accumulated frontier weight through length 50 is exactly
34339959/134217728. The omitted tails are bounded as follows. Before
the next O, admissible E-run lengths have one fixed parity (or none),
so their total possible weight factor is at most

\[
\sum_{r=0,2,4,\ldots}\frac9{4^{r+1}}=\frac{12}5.
\]

For each still-live state of odd count b, its total future frontier
weight is therefore at most its current weight times (12/5)^(24-b).
The exact rational sum, including all word multiplicities, gives

\[
M_0=\frac{513863131552140610994774192658288469}
 {2008387814976000000000000000000000000}<0.255858518819.
\]

At each frontier node the unused trits are uniform. Applying
[[theory/models_computation/source_elimination/L12437_inverse_price_measure/_index|L12437's stopped squared-weight bound]]
with threshold 1/lambda bounds the measure of its further crossings
by its prefix weight lambda^(-2). Summing over all frontier words
proves the claim. Overlapping cylinders are counted repeatedly, so no
disjointness assumption enters. Canonical normalization is included as
further native O letters.

## The ordinary finite-bank consequence

Take any finite bank of fixed **complete** inverse words. Its words
with lambda<1 occupy a finite union of clopen ternary cylinders of
measure at most M0<1. Their complement contains a nonempty residue
class, hence arbitrarily large ordinary nonnegative j. At such j,
those words are not admitted. Every remaining word with lambda>1
has endpoint lambda R plus a fixed constant; for a finite bank all
these endpoints exceed R once j is sufficiently large. The only
lambda=1 word returns R and does not pay. This proves noncoverage.
Allowing an unbounded number of canonical-normalizing O letters
creates an infinite bank and is not this consequence.

## A separate later-cut check

At the next packet cut, source clock 37, the forced prefix has 26
trits. The same certificate through length 52 gives the exact upper
bound

\[
\frac{115621701807793323210885285300374821741}
 {451887258369600000000000000000000000000}<0.255864044995.
\]

The only pre-frontier nonexpanding word there also returns R, with
length 37 and 25 odd letters. This is a checked extension at one
specified cut, not a uniform theorem over all packet cuts.
