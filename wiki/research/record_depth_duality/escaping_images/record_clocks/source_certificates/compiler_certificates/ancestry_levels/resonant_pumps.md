---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/resonant_pumps
desc: "Ternary-resonant native certificates give unbounded ancestry floors with zero-run capital bounded by nine; ordinary-integer occurrence remains open."
tags: []
sources: []
created: 2026-10-29T04:20:00Z
updated: 2026-10-29T07:08:08Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/resonant_pumps

***

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/certificates|original-cylinder calculus]] supplies the native
ancestry interface used below. The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/tails|zero-run capital]] pays
translated zero pumps but fails to bound all native ancestry. Ternary
resonance gives an explicit family outside that bound and a formal code
whose capital is bounded while its ancestry floors are unbounded.

These are author-recorded arguments without independent verification.
The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/_index|complete boundedness consumer]] still requires
occurrence or coverage at one prescribed positive integer and a matching
clock bound. No positive divergent orbit or proof of boundedness is asserted.

## Native interface

Put r=9/8, A_0(Y)=(9Y+5)/8, A_1(Y)=(9Y+7)/8, representing native
110 and 101. The normalized source is Y=2g-5, with 8g'=9g+epsilon.
For an input P of length s, let

    g_s=r^s(g+a_P),
    a_P=P_P/9^s=sum_(i<s) epsilon_i 8^i/9^(i+1) in [0,1).

A native word V of length ell and j odds has multiplier 3^j/2^ell.
An inverse is integral on the full original cylinder when j is within
the input odd budget and its intercept has no ternary denominator.
Indeed at an actual input endpoint the inverse has a power-of-three
denominator, while its explicit original-source formula is dyadic, so
it is integral. Integer endpoints force every intermediate native parity.
Its positive endpoint then forces its integer predecessor to be positive.

The base bridge is

    S=0001111111110011,
    V=111111111101110001111011100011110111011100001100,
    T_V(Y+4)=A_S(Y).

For every n>=0 it gives

    T_(1^(2n)V)(2g/2^n-1)=A_(0^n S)(2g-5).             (1)

The initial zero macros make the predecessor integral on the whole
original cylinder. Its normalized floor is 2^n.

## A fixed-pole budget and its limits

Every bridge F(Y)=a(Y+5)-1 with j<=2t output odds, t input macros and
initial zero-run length b obeys a*2^b>=1. Consequently its normalized
floor is at most 2^b. To prove this, write its input as 0^b Q with Q
starting in 1 and length m. A_Q(-5) has reduced dyadic denominator
exponent K=3m-1. Write the output as 1^L W, W starting in 0; W has
length K. If W has h odds and e zeros, swapping 01 to 10 gives

    T_W(-1)>=3^h/2^K-2^(-(e-1))>=3^h/2^K-1.

But A_Q(-5)<=2r^m-7, so h<=2m-1. With d=2t-j>=0,

    a*2^b=2^(2m-h-1)(3/2)^d>=1.

The all-zero input cannot be a fixed-pole bridge since it sends -5 to
-5, whereas every native affine word sends -1 to at least -1.

At position u, a fixed-pole bill is r^-u/a-a_u, at most r^-u 2^b.
This is paid by the zero account opened at u. Thus all translated
fixed-pole bridges are bounded by the maximum zero-betting capital

    C_n=(9/5)r^-n(4+(9/4)^ell_n),       C_0=9.           (2)

Full ancestry is not dominated by this class. On input

    011000000000001111111110011

the native output

    111110100111111111111111111111111101110001111011100011110111011100001100

has inverse 3Y/512-833/512 and normalized floor 680/3. Its original
source residue is 283081407009358675337272 modulo
2417851639229258349412352. Every translated fixed-pole floor on this
input is at most 130936/729, strictly smaller. For positions 3,4,5
the full suffix ancestry bounds are respectively 256,128,64, each
decided by the exact finite oracle in 8724 nodes. At every other
position the initial-zero bound above is sufficient. Pulling every
bound back with r^-u and the exact a_u gives that maximum. Earlier
factor endpoints are covered because a history extends through the
remaining input with unchanged predecessor.

These three checks use the exact oracle retained in
`evidence/util/level_oracle.py`:
apply oracle(code[3:],256), oracle(code[4:],128), oracle(code[5:],64)
to the displayed input, requiring no cap and no crossing in each call.
The integer inputs are completely specified here; no cached output is
needed for the finite bound.

Thus even domination by a different translated fixed-pole history is
false. The inverse pole at g=0 in this witness is -53/32. It cannot be
discarded by normalizing every certificate to the pole -1.

## Resonant prefixes

For an integer s>=1 set

    L=2s,       K_L=1^L 0100,
    M=3^L=9^s, N=M+5*2^L.

The native word K_L has length L+4, L+1 odds and offset
3^(L+1)-2^L. Hence its inverse image of -1 is -N/M.
Take any binary prefix P of length s ending in 1. Choose n>=1 so that

    P_P = N 2^(s+n-4) modulo M.                        (3)

Negative exponents mean the inverse of 2 modulo M. Every factor is a
unit modulo 3, and 2 generates the unit group modulo 3^L, so such n
exist in an arithmetic progression with period 2*3^(L-1).
The primitive-root fact follows inductively from
v_3(4^(3^k)-1)=k+1, using the binomial expansion.

On the input H=P 0^n S, use output W=K_L 1^(2n-1)V. Exact affine
composition, using (1), gives the native predecessor as a function of
the original normalized source

    F(g)=u(g+a_P)-N/M,       u=2^(4-s-n).              (4)

Its output odd count equals 2|H|. Congruence (3) cancels the ternary
denominator in its intercept, so (4) is integral on the entire original
input cylinder. Positivity therefore forces

    g >= B_(s,n,P)
       = (1+N/M)2^(s+n-4)-a_P
       = r^-s R_s 2^n-a_P,
    R_s=(5+2(9/4)^s)/16.                              (5)

The usual translated zero-pump bill has R_s replaced by 1. The
amplification R_s tends to infinity. No unrelated CRT lift has entered:
the same prefix cylinder supplies the ternary cancellation and all
native guards of W.

For P=1^s the resonance simplifies to

    5*2^n = -16 modulo 9^s.                            (6)

This gives a particularly simple all-s family. Its least positive
resonances for s=1,...,8 are 2,8,224,4112,17234,332162,2103632,5292278;
adding any multiple of 2*3^(2s-1) preserves the condition. The source
floor construction uses the congruence, not a numerical trend in this list.

## Literal finite counterexamples to the capital envelopes

The original proposal B_t<=ceil(3+max C_n/8) already fails on
000001001111111110011: its full-cylinder native predecessor is g/8-1,
floor 16, while max C_n=404128/6561 gives ceiling 11. Its bridge is
obtained by inserting input 1/output 101 at the base bridge's
commuting state F(Y)=3Y+14; this changes its three unused initial zeros
to one. The output is 1^8 V' with

    V'=111101111111101110001111011100011110111011100001100.

The larger proposal B_t<=ceil(3+max C_n) also fails. Take s=6, L=12,
P=111001, n=4352. Then M=531441, N=551921, P_P=190961 and (3) holds.
The input has 4374 macros; W has 8767 native steps and 8748 odds,
exactly the input odd budget. Set

    D=(551921*2^4354-190961)/531441, an integer.

The native predecessor is (g-D)/2^4354 and its floor is

    D+2^4354=(1083362*2^4354-190961)/531441.

Its maximum capital is attained after the long zero run, at position
4361, and equals

    (9/5)[4(8/9)^4361+(8/9)^6 2^4355].

The floor exceeds its ceiling after adding 3. Its ratio to that capital
is greater than 1.1479. Exact affine arithmetic and every native step
at two lifts of the same original source residue verify this example.
For general s, the asymptotic ratio of (5) to the zero-run maximum is
(5/72)R_s, which is unbounded. Thus increasing the constant multiplying
max C_n cannot repair full capital domination.

## One code with bounded zero excess and unbounded ancestry

This is a formal code construction, which therefore cannot be the tape
of a positive integer. It is not an existence claim for a divergent orbit.

Let alpha=log2(r). For s=1,2,... choose n_s from (6), sufficiently large
that the following block can be placed after the preceding block. Put

    v_s=ceil((n_s+3)/alpha),      u_s=v_s-s.

Fill all unused positions with 1s and put 1^s 0^(n_s) S at u_s. Its
long zero run starts at v_s and has length n_s+3. Choose n_s so that
u_s is at least the previous endpoint; its unbounded progression allows
this. Each block ends in 11, so runs do not merge across blocks.

By the definition of v_s,

    1/r < r^-v_s 2^(n_s+3) <=1.                       (7)

Every long run has zero excess length-start*alpha at most zero. The only
other zero runs have length two and start at v_s+n_s+12, also with
negative excess. Formula (2) therefore gives C_n<=9 for all n, and
max C_n=9 because C_0=9.

At the original root, the bill from (5) is

    r^-v_s R_s 2^n_s-a_v_s > R_s/9-1.                 (8)

Since R_s tends to infinity, the full ancestry supremum is infinite.
Thus bounded zero-run excess does NOT imply bounded ancestry floors,
and no finite function of max C_n alone can bound them. This refutes
the qualitative capital barrier as well as all its fixed constants.

The placement can be checked without expanding huge words: rational
intervals for log(9/8) and log 2 from
2 sum z^(2k+1)/(2k+1), z=1/17 and 1/3, certify v_s; modular powering
certifies (6). The first twelve placements pass those exact checks.
Already s=9 gives root floor greater than 369201481/18874368>19, while
capital is at most 9. This is a compressed finite certificate supported
by the all-scale affine proof, not an extrapolated computation.

## What is not supplied

All resonant factors still contain long zero runs. Their universal
occurrence on all formal nonperiodic tapes is false: no-000 tapes avoid
them. Actual-integer occurrence and original-root charge remain open.
The construction supplies new original-source gain beyond fixed-pole
translation and disproves the proposed capital barrier; it supplies no
hard-factor construction in the original critical mechanical language,
no arbitrary-path coverage, no matching FAST_g and no exclusion of all
three native grammar targets.

The full fair-code tail H(M)->0 is also unresolved: a specifically
constructed exceptional code does not decide an almost-sure statement.
The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/phase_constraints|original-source phase calculation]]
shows that ordinary zero-run divisibility already excludes the constructed
code. At its resonant block, the paid ternary phase and dyadic guard force
g_v>=2^(n-4)(9^s+5), strictly above its ancestry floor. Its significance
here is the explicit
failure of the zero-capital barrier for native ancestry, not a claim to
have excluded every remaining difficult integer tape.
The 3x-1 and 5x+1 control cycles remain intact. The proof uses the native
3x+1 offsets and original integer cylinder; none of the controls is
mistaken for a strict divergent record path.


## Evidence and standing

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/evidence/_index|exact evidence]] reconstructs both capital
counterexamples, the three complete suffix decisions for fixed-pole
domination, and every original-cylinder parity in the literal resonant
witness. Its twelve compressed placements use rational logarithm bounds.
The all-scale conclusions depend on the displayed affine and placement
proofs, not on extrapolation from these finite tests. The witness words,
parameters and arithmetic are retained in `evidence/util/resonance.py`;
no private scratch file is required. All conclusions retain author standing.
