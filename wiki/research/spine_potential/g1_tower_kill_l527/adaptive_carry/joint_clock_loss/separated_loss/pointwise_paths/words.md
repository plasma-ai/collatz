---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/words
desc: Exact complete-word decoding and the depth inventory retained through primitive normalization.
tags: []
sources: []
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:19:21Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/words

***

The decoder is elementary; the finite evidence checks its use.

Write y=x+1. A letter 0 (an even T step) sends odd y to (y+1)/2;
a letter 1 sends even y to 3y/2. For a length-G word with o ones,
its affine map is (3^o y+A)/2^G. The toll is computed from A=0 by
replacing A by 3A at a one, and by A+2^j at a zero in position j.

Given (G,o,A), put

    r=-A*(3^o)^(-1) mod 2^G,   0<=r<2^G.

Run G actual y-parity steps starting at r, and recompute their odd count
and toll. There is a word with the given triple if and only if those two
outputs are (o,A). If it exists it is unique. A complete stretch must
additionally start and end with zero.

To justify the test, every valid word has the unique initial residue r
because 3^o is odd. The first G parity letters depend only on y mod 2^G:
after j steps a change by 2^G changes y by a multiple of 2^(G-j).
Conversely the decoded word, when its toll and odd count agree, has
exactly the required affine map. The representative r is only a residue
calculation; the original positive source is never replaced by r.
Any positive integer exit with that residue follows the same G letters.
The computation uses O(G) parity steps, not enumeration of 2^G words.

The exact checker exhausts all 512 complete words of lengths 1 through
10 and recovers every one uniquely. It also decodes and replays all 16
stretches in each of the regular and shallow-burst controls. Each control
uses ONE positive original realizer across its 4-, 8- and 16-edge cuts:

| Word | Original bank bits | N at 4,8,16 edges | H at 4,8,16 edges |
| --- | ---: | --- | --- |
| regular d_i=5+i, stretch 0 | 232 | 34,84,232 | 4,8,16 |
| burst d_i=7+6i, stretch 0(110)^((d_(i+1)-1)/3) | 1857 | 176,544,1856 | 32,96,320 |

Here H counts all even stretch letters. Every complete affine identity,
actual parity letter, odd joining bank, original-source growth envelope
and floor is checked with integers. These are finite parity controls,
not infinite H1 sources or assertions about their unexamined future pd
times. Seed seven separately retains M=1 and 4*7=3^3+1.

## Toll envelopes and scalar clock coupling do not imply membership

The membership implication is false, with exact witnesses.
This is not a refutation of an infinite-path loss bound.

The smallest useful example here is (G,o,A)=(3,0,5). It satisfies

    A>=3^o,  A>=2^(G-1),  A<3^o*2^(G-o),

but the only length-three word with no ones is 000, whose toll is 7.
For every s>=3 put d=d_next=s, D=s and K=s+3. Choose an odd positive
M satisfying

    3^s M+5 == 2^K mod 2^(K+1),

and, if necessary, add a multiple of 2^(K+1) so M is prime to three.
Then n=(3^s M+5)/2^K is positive odd and prime to three. The row meets
2G<3d_next, 3d_next<=5d+2G and the deep toll floor. Nevertheless no
complete stretch realizes it. The checker replays s=3,5,10,20,50.
These controls have changing sources; no infinite counterexample follows.

There is also a simple inter-edge necessity for a RAW complete chain:

    K_i-D_(i+1)=G_i-o_(i+1)<=G_i<=1+log2 A_i.       (WC)

The saved 256-edge generalized path from the pointwise construction fails WC at its first
join: K_0=21, D_1=2 and A_0=38357<2^18. Independently, exhaustive
decoding of every possible (G,o) for its first sixteen raw candidate
edges gives option counts

    0,0,2,0,0,0,0,0,2,0,0,0,0,0,0,0.

These failures exclude the proposed interpretation as unmerged raw
resets. They do NOT exclude interpretation as normalized blocks:
ternary normalization changes D, and a block is not a single stretch.

The next repair retains a shared incoming/outgoing depth and both scalar
anchor inequalities in a bounded search. It starts once from M=1,d_0=9
(the actual initial integer would be 511). At edge i, beginning at i=0,
it tests next depths from 5+floor(log2(i+1)) through six higher values,
all 1<=G<3d_next/2, and 0<=o<G. It computes the unique positive odd
toll residue modulo 2^(K+1), retaining the complete toll envelopes,
both scalar score inequalities, the exact floor, and the same-source
bound n*2^N<=3^(N+9). Discovery keeps eight states, ranked with floating
logarithms; the resulting path is replayed with integer guards.

Without decoding it retains 48 edges with

    N=1291, D=1063, H=224, d_end=13, bank bits=394,
    D=N+9-d_end-H.

ALL 48 tolls fail complete-word decoding. Thus even this same-source
finite model, with the exact depth transport and all those inequalities,
still omits a substantive arithmetic-language restriction. This is not
a member of L3797 asserted to be an actual word; raw banks in this test
are only required to be odd, and no infinite path is constructed.

With decoding and the internal shallow-anchor score condition added,
the same bounded search has no first edge. That is an exhaustive result
only for this initial state and first-edge box; it proves no general
termination or exclusion theorem. The genuine finite controls ensure
that the decoder itself is not rejecting every complete word.

## The depth and even-step inventory survives primitive normalization

The following is an identity, not the missing upper estimate.

For consecutive raw edges, put N=sum K_i, E=sum D_i and
H=sum(G_i-o_i). Then

    E=N+d_start-d_end-H.                              (DT)

Every complete stretch has an even letter, so H is at least its raw
reset count. This records information omitted by a bare generalized
edge. It follows just by telescoping D_i=d_i+o_i and
K_i=G_i+d_(i+1).

To see exactly what normalization preserves, let a normalized block
have raw boundary banks m,m', raw exponents D_raw,K, and positive
composed toll A_block. Write nu=v3(m), nu'=v3(m'), n=m/3^nu and
n'=m'/3^nu'. The separated prefix phases force

    D_gen=D_raw+nu-nu'>=h,
    C=A_block/3^nu',
    2^K n'=3^D_gen n+C.

Indeed the lower phase at the block's right boundary equals the ternary
valuation of the full prefix there; the earlier prefix has strictly
higher phase. In particular v3(A_block)=nu'. Put s=d+nu at each raw
boundary. The exact annotation of every normalized edge is

    K-D_gen=s_next-s+H_block.                          (NDT)

On H1 the retained raw boundary indices tend to infinity, so s>=d tends
to infinity; H_block is at least the number of its constituent raw
resets. The bounded source absorption from the pointwise construction merely changes the
one fixed starting boundary. No ternary factor is discarded without
including it in s.

This identity by itself supplies no forbidden drift. In fact

    V=log2 n+a*s=log2 m+a*d,
    V_next-V=(a-1)K-a*H_block+lambda_block,
    lambda_block=log2(1+A_block/(3^D_raw*m)).            (VG)

On an actual divergent positive orbit lambda_block is the sum of
log2(1+1/y) over exactly its even letters. Since y tends to infinity,
the cumulative lambda is o(H). For a normalized floor path with K_i
tending to infinity, one can also use C/(2^K n')<=2^(-.049K), giving
lambda_i->0 and cumulative
lambda=o(number of normalized blocks), hence o(H).

Nonnegativity of V gives only the necessary upper bound
aH<=(a-1)N+V_start+o(H). It does not give a lower density of H that
would contradict growth. The regular ramp has H/N->0; the burst word
above has H/N->1/6. Both rates allow positive growth in VG. This is a
precise failure point for trying to turn clock transport into the loss
supplier: a word-dependent arithmetic restriction beyond this drift
identity is still unproved. No lower bound on H is manufactured.
Nor does this annotation provide small moving coefficients for free:
a form using 3^s as a coefficient must pay its full height a*s, which
has not been shown to be o(N).

[[theory/g1_tower/L3796_depth_monotone_potential_obstruction/_index|L3796 tests the depth-aware potential repair on actual terminating pd anchors]]. Its exact controls, the decoder, and the clock-coupled finite history are replayed by the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/evidence/_index|evidence owner]].
