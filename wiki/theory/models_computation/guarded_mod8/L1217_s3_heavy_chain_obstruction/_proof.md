---
name: theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction/_proof
desc: "A specified noncommuting killed-heavy automaton has no finite-range upper reset. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:40Z
---

# theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction/_proof

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

## The specified S3 heavy automaton: a uniform repair

**Standing: PROVED at author standing.** Consider the following
nine-state natural automaton:
three layers a,h,b, each with phases 0,1,2. On 0 all three layers
apply S=(01), with weight 2 only in h. On 1 the outer layers apply
R=(012); there are also identity-phase edges a_q->h_q and h_q->b_q,
and no internal h edge on 1. Start at a_0 and accept a_0 and b_1.
Let Y be its natural value on canonical finite numerals.

There is NO finite-range U such that (U,Y) is lexically weak on
every guarded shortcut step in Omega_H. This resolves the specified
noncommuting heavy first test uniformly, beyond the
finite samples in the finite examples. It does not resolve general accepted support.

### Common carries and buffers with fixed endpoints

For a requested L take Q=9^L and odd t divisible by 3, with endpoints

    n_j=9^j 2^(s+3(L-j)) t-5,  j=0,...,L, s>=9.

Each segment has parities 110. For sufficiently large t all its
points lie in Omega_H. Build t from its low bit 1. The products
q_j=9^j t-1 have carries c_j=floor(C/9^(L-j)) from one common
carry C, initially C=(Q-1)/2. Appending an ell-bit input v changes

    C to C' = floor((C+Qv)/2^ell).

Fixing C' restricts v to an interval with 2^ell/Q+O(1) integers.
When the incoming and outgoing common carries are fixed, changing
v changes NO output bit outside that window, at ANY endpoint.
The lower bits have already been emitted and the upper bits depend
only on the fixed outgoing carry. This is the conditional locality
missing from the false generic routing argument.

At stage i, use a fixed lower buffer to reach C_i=9^(L-i).
Choose its input to be 0 modulo 3 and its own endpoint output to
be nonzero. Such a choice exists for sufficiently large ell: the
output ranges over a progression in an interval of length
2^ell/9^(L-i)+O(1). Its first 1, read from the high side, will be
the designated exit from h below the heavy zero window.

Choose an even heavy length R_i and put

    c'_i = 2^(-R_i) modulo 9^i, 1<=c'_i<9^i,
    v_i = (2^R_i c'_i-1)/9^i.

This is a finite input block of length R_i. It emits 0^R_i at
every endpoint j>=i and changes C_i to c'_i 9^(L-i). At j<i it
emits the first R_i low digits of -1/9^(i-j). These are nonconstant
periodic digits with zero-run lengths bounded in terms of L alone.

Now append a RANDOM upper buffer of length ell. Fix its outgoing
carry equal to its incoming carry c'_i 9^(L-i), impose input
v=0 modulo 3, and impose output low bit 1 at endpoint i. The latter
condition is just v=1-c'_i modulo 2. Thus the admissible inputs form
one progression modulo 6 in a fixed interval. Every such buffer
preserves the source modulo 3 and all output bits outside its window.
The low output 1 is the designated a->h entry immediately above
the heavy zeros.

Write that endpoint's output as 2u+1. Then u ranges uniformly over
an interval progression of modulus 3*9^i, in a word of fixed width
ell-1; the interval has length comparable to 2^ell/9^(L-i).
Apply (S3-AP), or just its two-dimensional standard representation.
For ell sufficiently large depending only on L, the action of u
sends ANY given outer phase to each desired phase with probability
at least 1/4. The bound is uniform in R_i, c'_i, the chosen carry
class and all the other buffers.

Finally append a fixed completion buffer with highest input bit 1,
outgoing carry Q-1, and the residue making t=0 modulo 3. The
completion can be fixed before sampling the upper buffers: all
their inputs are 0 modulo 3 and their lengths and outgoing carries
are fixed. Thus the set of samples is a product of genuine finite
input choices. Canonical leading digits and the unit condition hold
for every sample, not only on average.

### Conditional acceptance and deterministic comparison

Condition on ALL buffers except the random upper one at stage i.
The outer phase above it is now fixed. The designated entry 1,
heavy zeros, zeros before the fixed lower buffer's first 1, that
exit 1, and the remaining lower numeral prescribe one required
phase at entry. Outer b transitions are permutations, so that
required phase exists and is unique. The upper-buffer mixing
therefore gives probability at least 1/4 that the designated heavy
path is accepted. This is a conditional estimate on the actual
integer fiber, not an inference from independent marginal digits.

When accepted, that path contributes at least 2^R_i to Y(n_i).
For any numeral, the automaton's value is at most
1+(word length)^2 2^(maximum zero-run length): an h path enters on
a 1, reads a zero run and exits on the next 1; all other weights are 1.
At endpoint j the zero-run length is at most

    R_1+...+R_j+C_L,

uniformly over all random buffers and all heavy lengths. Later
windows have bounded zero runs, and the TOTAL length of all the
buffers and the top/bottom completions is bounded by a constant
depending only on L and ell. No probabilistic upper-value estimate
is used.

Choose R_i=N*3^(i-1), with N even. At endpoint i-1 the exponent
bound is at most R_i/2+C_L, whereas the accepted lower bound at i
is 2^R_i. All word lengths are O_L(N). For sufficiently large N,
uniformly over every sample, each accepted own window therefore
gives Y(n_i)>Y(n_(i-1)). Increasing N also puts the entire positive
chain above the given H.

The expected number of accepted own windows is at least L/4.
Some sample has that many, without any independence requirement
between the acceptance events. If U has B+1 possible values, take
L>4B and apply PA. This proves the claimed obstruction.

### Exact first test

`s3_heavy_chains.py` implements these fixed-carry, residue-zero
upper buffers, their prescribed output low 1, a genuine lower exit
1, and the final unit completion. It evaluates the full nine-state
natural value and replays every individual shortcut step. It also
tests the actual upper-buffer progression by 120 samples of its
group product; no unrelated uniform word is substituted.

The test uses L=4,6,8, three seeds each, ell=128L+256 and
R_i=16*3^(i-1). Each designated accepted heavy endpoint is checked
to contribute at least 2^R_i and to exceed its predecessor. These
small finite parameters are verified directly; they are not claimed
to meet the deliberately coarse uniform bound in the deterministic comparison above.
The universal result is the conditional Fourier argument and the
large-N deterministic bound, not an extrapolation from these trials.

For L=4 the designated accepted sets are [2,4], [2], [2,3]; for
L=6 they are [2,3,5], [2,6], [2,3,6]; for L=8 they are [6],
[2,7,8], [2,3,6,8]. The largest retained source has 74241 bits.
The 120-sample conditional group counts in the last L=8 trial are
[17,21,21,19,18,24] in the six permutation classes. Their finite
role is to test the implemented fiber; the exact norm identities
supply the uniform probability theorem.
