---
name: theory/models_computation/pair_trace/L6074_guarded_source_shadows/_proof
desc: "Exact affine guards construct smaller positive sources and determine their completions and nonjoining obstructions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6074_guarded_source_shadows/_proof

## Conventions and elementary identities

Write a parity word in chronological order. A word of length M and odd
count P has the affine map (3^P x+C)/2^M, where C is obtained from C=0
by replacing C with 3C+2^j at an odd symbol in position j, starting at zero.
For positive integers x,y the full equation

~~~text
2^M y-C=3^P x>0
~~~

forces the word to be the actual itinerary of x. Indeed its reduction
modulo two forces the first parity; removal of that branch and induction
forces every subsequent parity. No high ternary digit is discarded.

For an actual orbit put A_t=3^O_t/2^t. At an odd step the increment in
T^t(x)/A_t is 1/(3A_t), and at an even step it is zero. The codes below
have a fixed block multiplier greater than one and finitely many internal
prefixes. The increments are therefore summable. Their finite completion
L(x) exists, exceeds x, and satisfies

~~~text
L(T^t(x))=A_t(x)L(x).
~~~

If two such orbits join, their completion ratio belongs to
{2^u 3^v : u,v are integers}. This is necessary, not sufficient, for a join.

## The seven-step construction

The two original blocks have maps

~~~text
M0=1101110: (243y+287)/128, y=91 modulo 128;
M1=1110110: (243y+251)/128, y=39 modulo 128.
~~~

Let y_k=T^(7k)(n). For k>=1, an incoming block gives y_k=4 modulo 9,
and the next block gives y_k=3 modulo 4. Thus h_k=(y_k-31)/36 is an
integer. It is positive: a positive first entrance is at least 39, and
the block maps increase it. Along the infinite continuation,

~~~text
128h_(k+1)=243h_k+d_k,
d_k=107 on M0 and d_k=106 on M1.
~~~

The respective source residues of h_k modulo 128 are 87 and 18. Put
x_k=17h_k+12. Its output words are

| Original block | Output word | Output carry |
| --- | --- | ---: |
| M0 | 1100111 | 439 |
| M1 | 0111110 | 422 |

The carry is 17d_k-115*12 in each case. Hence
128x_(k+1)-C=243x_k>0; the elementary full-guard argument proves that these
are actual integer orbits. For a finite K-block original word only
h_1,...,h_(K-1) are licensed without an extra lookahead block. This boundary
condition is retained in the finite evidence.

At k=1 write m=x_1. Direct substitution gives

~~~text
m=(459n-809)/512 after M0;
m=(459n-877)/512 after M1.
~~~

Since x_k=(17y_k-95)/36, matching block clocks gives
L(m)=(459/512)L(n). Both m and its orbit are positive, and the orbit grows
geometrically. This constructs a source with a different block code, rather
than interpreting h itself as a shortcut-map source.

## Full unequal heads

The first two original blocks specify the following complete incoming heads
into the orbit of m.

| First two blocks | b | Prefix from m | Incoming word from b | Incoming carry |
| --- | --- | --- | --- | ---: |
| M0 M0 | (17n-139)/128 | 1100 | 111101 | 227 |
| M0 M1 | (17n-75)/64 | 0 | 1110 | 19 |
| M1 M0 | (1377n-3143)/4096 | 1100 | 1 | 1 |
| M1 M1 | (17n-87)/64 | 0 | 1101 | 23 |

The corresponding length/count pairs of the incoming heads are
(6,5),(4,3),(1,1),(4,3). For the prefix 1100 the target is
(153h_1+113)/16; for prefix 0 it is (17h_1+12)/2. The first original
block fixes h_1=4 or 8 modulo 27, respectively, and the second block
fixes h_1=87 or 18 modulo 128. Substitution into each target equation
gives the displayed b with the entire divisor 3^P. For example the
M0 M0 target satisfies 64*target-227=243b. The other three equations
are respectively 16*target-19=27b, 2*target-1=3b, and
16*target-23=27b. These also verify integrality directly from the two
specified source congruences.

The least positive two-block realizers and constructed sources are
(4699,623), (5211,1383), (15015,5047), (15527,4123).
Each branch is a positive affine function on its binary cylinder, so this
checks the lower endpoint for positivity on the entire cylinder. Each b
has a positive subtracted constant and leading coefficient at most
1377/4096. Consequently 0<b<(1377/4096)n<n.

If V is the clock of the prefix from m and W is the clock of the incoming
head, the common endpoint has completion VL(m)=WL(b). This gives the
four ratios in the claim. It also proves divergence of b, since b joins
the constructed divergent orbit of m. Every output block has five odd
symbols in seven positions. Its longest odd run, including a block
boundary, is at most five; a finite incoming head does not change the
eventual bound.

Every displayed ratio L(b)/L(n) contains prime 17 to exponent one, and
its other prime factors are two and three. It cannot be the ratio of two
shortcut clocks. Thus b cannot join n under infinite GE continuation.

## The eleven-step construction

Write B0=11110111000 and B1=11110110100. Their common multiplier is
2187/2048, their carries are 2363 and 2491, and their source residues
are 2031 and 1647 modulo 2048. Both residues are 111 modulo 128.
For y_k=T^(11k)(n), the integer z_k=(y_k+17)/128 satisfies

~~~text
2048z_(k+1)=2187z_k+i_k, where i_k is 0 or 1.
~~~

Its allowed residues are 0 and 221 modulo 2048. A positive z_k is
therefore at least 221. Set x_k=z_k-34=(y_k-4335)/128>0.
The actual output words and carries are

| Original block | Output word | Output carry |
| --- | --- | ---: |
| B0 | 01111011100 | 4726 |
| B1 | 11011001110 | 4727 |

The identity 2048x_(k+1)-C=2187x_k>0 verifies their complete guards.
Thus b=x_0 is a positive divergent integer, its eventual odd runs have
length at most four, and L(b)=L(n)/128. The block counts and lengths
agree, so this last identity follows by dividing x_k=(y_k-4335)/128
by the common block clock and passing to the limit.

Although 1/128 is a ratio of shortcut clocks, the two orbits cannot join.
If T^s(n)=T^t(b), equality of the completions at that state gives
A_s(n)/A_t(b)=1/128. Unique factorization forces equal odd counts and
s=t+7. Thereafter the parity at shadow time v must equal the original
parity at time v+7. At every sufficiently late v=11k, however, the
first output bit is opposite to original bit number 7 (zero-based)
in the corresponding block: 0 versus 1 for B0, and 1 versus 0 for B1.
This contradiction proves nonjoining.

## Controls and scope

The arithmetic uses one fixed positive integer and full block congruences.
A real affine copy without those congruences would not supply the result.
On actual three-block GE controls the unchanged plus-map shadow fails
integrality: the 3x-1 source 437669 gives y_1=830885 and
(17y_1-95) modulo 36 equal to 26; the 5x+1 source 1083913 gives
y_1=26462729 and remainder 2. The eleven-step minus cycle at 17
already makes (y+17)/128 nonintegral. The retained evidence also replays
a five-map control with that failure. No control-map exclusion follows.

There is no claim that a source constructed here lies in the original
block language. Repeating the reduction therefore needs a new theorem.
