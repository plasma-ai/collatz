---
name: theory/models_computation/L9609_native_signed_splice_cost/_proof
title: "Proof and exact certificate of L9609"
desc: "Full source and target words, complete graph coverage, all primitive cuts and symbolic prime-adic seeds certify the native separation."
tags: []
sources: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:15:00Z
---

# Proof and exact certificate of L9609

***

All maps in this page have offset d=149. The source word at 19 and target
word at 667 are respectively

    w=11101001001101111011011111111110010100011010001110101000000,
    V=111101101011110010110111100111010110001100.

Direct native iteration, with distinct phases before return, gives types
(59,33) and (42,26), and maxima 58900 and 11596. The complete word data are

    D_w=570901691736867965, S_w=72799544583895915,
    149*S_w=19*D_w;
    D_V=1856180682775, S_V=8309211512825,
    149*S_V=667*D_V;
    gcd(D_w,D_V)=745.

The retained evidence enumerates every integer 1<=x<2^21, following its
native edge until exit or a previously classified vertex. It finds exactly
the cycles with (minimum,maximum,least period)

    (149,298,2), (667,11596,42), (19,58900,59).

This is a complete finite graph, not an assertion about seeds outside it.
In particular it proves both smaller-graph claims in the statement. The
bound 2^21 is the analytically relevant upper source cap for a period-42
target to satisfy the long-target inequality; the stated consequences need
only the smaller bounds 58900 and 11596.

Here H=floor(log2(58900-1))=15 and 42>2H. The target avoids 1.
L9607 therefore forces every terminating representative above the source
cap, for every proper arc and every target repetition. The maximum-cut
certificate from L9606 is

    n=29450, m=58900, R=0, U=V[:-1],
    Delta=1856180682775, J=53426448592312825,
    h=28783, Z=667,
    interval=(118072408439/4782969,29450).

Its decoded native phases are exactly V's cycle. This supplies a signed
splice despite the positive-t exclusion.

## Exact canonical costs

L9605 constructs the least power-endpoint completion of an odd-start U.
Write A=3^b, Q=2^L. The unique class

    2^e=149*S_U modulo A,  period 2*3^(b-1),

is found by lifting modulo successive powers of three. At each lift, test
the three representatives obtained by adding multiples of the old period.
The least admissible e also satisfies e>=L and 2^e>A+149*S_U. Bit lengths
test this last inequality exactly; no expansion of 2^e is needed. Then

    y=(2^e-149*S_U)/A,  c=2^(e-L)

are exact ordinary integers, with the native U prefix and a halving path
from c to 1. The seed is a representation, not an output phase.

The maximum-cut completion has e=1305320146236 and seed bit length
1305320146195. To optimize the actual seed rather than its exponent,
enumerate all odd target starts, all nonempty proper suffixes R of the
primitive target word, and all matching proper source arcs. There are
exactly 1533 certificates. The longest matching R has length 9, hence
|U|>=33 and every terminating representative is at least 2^33+667.
Every certificate is checked against the full Delta, literal endpoints,
native phases and strict interval.

The smallest canonical seed is at

    U=1111001110101100011001111011010111100, R=10110,
    n=875, m=877, a=27, q=32,
    A=94143178827, S_U=854062775131, Q=137438953472,
    Delta=1856180682775, J=-89096672773200,
    h=-48, Z=2171, interval=(-10640/27,877/32),
    e=456387523, c=2^456387486,
    y=(2^456387523-149*854062775131)/94143178827.

Its seed has 456387487 bits. The least exponent among all cuts is instead
456387520; exponent order alone is not seed order. The smallest canonical
seed with h>0 occurs at

    U=1101111001110101100011001111011010, R=11110010,
    n=11081, m=11515, h=38, Z=1847,
    A=10460353203, S_U=76376871583, Q=17179869184,
    e=1526164257, c=2^1526164223,

and has 1526164224 bits. Thus discarding negative h strictly raises the
optimal canonical cost, even though L9606 retains every output at a
positive-h maximum cut.

For completeness, the exact symbolic comparisons work as follows. Put
b_A=bit_length(A). In all retained certificates
e-b_A>=bit_length(149*S_U). Since A is odd and greater than one,

    2^(e-b_A)<(2^e-149*S_U)/A<2^(e-b_A+1).

This proves the indicated seed bit length. Equal-bit-length seeds are
compared by cross multiplication. For e_0=min(e_1,e_2), the numerator of
y_1-y_2 has sign equal to

    2^e_0 (A_2*2^(e_1-e_0)-A_1*2^(e_2-e_0))
      -149*(A_2*S_1-A_1*S_2).

The exponent differences are small. If the parenthesized coefficient is
nonzero, the evidence checks that its power-of-two factor dominates the
additive correction by a bit-length comparison. If it is zero, only the
correction remains. The seed residue modulo Q is independently computed
using modular exponentiation modulo A*Q and equals the target start Z.

## Why repeated displays cannot improve the minimum

Every retained arc satisfies |R|<=15<42, so every repeated display reduces
to one of the primitive cut positions just enumerated. Fix such a cut,
with target start Z and retained entry m'. Adding j target periods before
R multiplies A,Q by A_V^j,Q_V^j and leaves Z,m' fixed. If the longer
word has a power endpoint c and an ordinary seed, then c is also an
admissible power endpoint for the short word: A_short divides A_long,
and the equation for the displacement is

    y-Z=(Q/A)(c-m').

Here Q_short>M. A terminating seed cannot be Z, so it exceeds Z and
c>m'. Thus the short seed corresponding to the same c is also greater
than one and follows its native word. Its value is strictly smaller
because Q_V/A_V>1. Taking minima proves that no repeated display lowers
the canonical cost. Symbolic checks of two and three repetitions are
included as finite first tests; the argument covers all repetitions.

Finally D_w/gcd(D_w,S_w)=D_V/gcd(D_V,S_V)=149. The normalized 667-cycle
has minimum 667/149>1 but lacks the unit divisibility D_V|S_V. Its complete
lower graph has only the alternating cycle. This refutes a supplier using
only native closure, normalized positive height and predecessor branching;
it leaves ordinary unit-source forcing open. No division by 149 is used
to infer an ordinary unit cycle.
