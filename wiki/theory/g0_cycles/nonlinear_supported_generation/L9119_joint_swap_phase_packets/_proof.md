---
name: theory/g0_cycles/nonlinear_supported_generation/L9119_joint_swap_phase_packets/_proof
desc: "Two unpaid swaps can jointly close a native cycle and give literal ordinary packets outside the single-swap class."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9119_joint_swap_phase_packets/_proof

***

For a positive-letter word w=(a_1,...,a_l), write A=sum a_i,
s_i=a_1+...+a_i, X_w=2^A, Y_w=3^l,
C_w=sum_(i=0)^(l-1) 3^(l-1-i)*2^s_i, and D_w=X_w-Y_w.
Then T_w(x)=(Y_w*x+C_w)/X_w and
C_(uv)=Y_v*C_u+X_u*C_v. An ordinary positive cyclic source has
D_w>0 and D_w|C_w. Native offset k means the map (3x+k)/2^a;
its fixed point is k*C_w/D_w. A rational fixed word or an ordinary
open window does not supply an ordinary cyclic source.

For w=a b c d and v=b a d c, put

    K_ab=D_b C_a-D_a C_b, K_cd=D_d C_c-D_c C_d,
    Delta_L=Y_c Y_d K_ab, Delta_R=X_a X_b K_cd.

Concatenation proves C_v-C_w=Delta_L+Delta_R. The intermediate words b a c d
and a b d c have the separate increments. Given ordinary source integrality,
the joint word is integral exactly when D divides their sum, even if neither
increment is divisible by D.

A native example, at offset 233, has w=11131312,v=11311213 and blocks
(1)|(1,1,3)|(1,3)|(1,2). Its increments are 1944,-2560, with residues 5,2
modulo the effective conductor 7. It descends 6949->4741, but is also reachable
by one differently chosen coarse swap. That qualification was checked.

Another example escapes the entire single-swap class:

    a=(1,1), b=(1,1,3,1), c=(2,1,2), d=(3),
    w=(1,1,1,1,3,1,2,1,2,3),
    v=(1,1,3,1,1,1,3,2,1,2),
    D=6487=13*499, C_w=92105, C_v=157105.

Here K_ab=360,K_cd=140, Delta_L=29160,Delta_R=35840. Neither pair's clock
gcd pays a factor of D. At native offset 499 the remaining modulus is 13;
the separate residues are 1,12 and their sum is 65000=13*5000. The exact
positive odd states, closing to their first entries, are

    source: 7085,10877,16565,25097,37895,14273,21659,16369,24803,18727;
    target: 12085,18377,27815,10493,15989,24233,36599,13787,10465,15947.

Both words are primitive and have their displayed exact valuations. The
maximum drops 37895->36599. All rotations and all cuts of the source were
checked: no one adjacent two-block swap gives this target up to rotation.
The normalized source has minimum 7085/499>5, but is rational. The ordinary
factor 499 remains unpaid, since it does not divide 65000. Frozen support
also fails: the target introduces 23,37,47,59,271,431,811,1499,2203,2417,5563,
36599. This is an exact joint construction, not an ordinary source supplier.

## An ordinary literal packet from the new pair

For the same w,v,

    128*C_v=25*C_w+2745*D

makes H(x)=(25*x+2745)/128 satisfy T_v H=H T_w. In the affine prefix maps,
the source state after four letters is (81*x+65)/16. It exceeds every target
prefix state when x>24833/1823, hence at every x>=17. Every coefficient
difference is positive and every margin at 17 is positive, so this is a
proof on a whole half-line, not a sampled maximum test. Integral odd endpoints
still have to be paid.

An exact ordinary open window pays them:

    source: 12137439,18206159,27309239,40963859,61445789,23042171,
            34563257,25922443,38883665,29162749,10936031;
    target: 2370615,3555923,5333885,2000207,3000311,4500467,
            6750701,2531513,1898635,2847953,2135965.

Both follow ordinary 3x+1 with exact exponents and matched endpoints under H.
Their maxima are 61445789 and 6750701. The source window is open and its full
continuation reaches 1. Even that entire continuation does not pay the target
primes 97,107,307,337,401,809,1307,1933,2179,5237,5563,12157,181837,379727,
1066777,6750701. The evidence reconstructs the complete source continuation. Thus literal
positive rows and a uniform peak bound exist, with global coverage and support
still separate. A single packet is neither a universal cover nor the win.

## Positive source-phase boundary

The two-phase and synchronous failures do not eliminate positive source-phase
payment at coarser boundaries. For the joint word pair w,v displayed above, let
P_j(x) denote the ordinary source prefix of j steps. The positive combination

    H(x)=(717*P_0(x)+1983*P_1(x)+1396*P_7(x))/4096
        =(1708287*x+1139935)/1048576

satisfies the exact identity

    1048576*C_v=1708287*C_w+1139935*D,
    T_v H=H T_w.

At native offset 499 the same weights give

    (717*7085+1983*10877+1396*16369)/4096=12085.

This is a positive dyadic mixture at the boundary. It is not the nonexistent
positive synchronous representation in the synchronous moment model. Its target word is literal. A full
affine-envelope comparison shows that source phase 4 exceeds every target
prefix for x>11307991/1402633, hence for all x>=17. The comparison has positive
slope differences, with exact positive margins at 17.

An ordinary literal realization starts at 93645779935; its target starts at
152562969655. Their source/target maxima are 474081760925 and 434446894061,
and their endpoints are 84376368095 and 137461712575, related by H. All eleven
states of each path and their exact exponents are reconstructed by the evidence.
The paths are open. This supplies source-conditioned nonnegative boundary
weights, literal word acceptance, a conditional full-conductor transport and
a strict packet peak bound. It does not force coverage of one whole ordinary
cycle, and the native target has the same unpaid support listed above.

**Verification.** Author-recorded argument and exact author checks.
No independent verification or source-forced ordinary cover is asserted.


If the source is an actual ordinary cycle, D|C_w and either dyadic identity
implies D|C_v, since its dyadic denominator is coprime to D. The native
unpaid499 therefore concerns the displayed rational source. It is not a
further debt after an actual whole ordinary source cover has been supplied.
The missing implication is that such a compatible cover exists.
