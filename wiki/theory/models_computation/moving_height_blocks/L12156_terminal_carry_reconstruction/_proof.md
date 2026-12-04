---
name: theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_proof
desc: |
  Exact argument and scoped mathematical limitations.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T05:45:00Z
---

# theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_proof

***

Use the shortcut map T(n)=(a*n+sigma)/2 on odd n and n/2 on even n,
where a is any odd integer at least 3 and sigma is +1 or -1.
The explicit uniform splits below specialize to a=3 and a=5. All words here come from the same positive integer unless an
explicitly stated relaxation is being tested.

Consider h shortcut steps with total odd count k, retaining the original
starting integer x. Fix an actual prefix of length m and odd count j; let
v=T^m(x). Fix a terminal segment of length ell and odd count d. The
deleted middle has length M=h-m-ell and odd count e=k-j-d,
with M>=0 and 0<=e<=M. Let C_s be the
unsigned affine carry of the specified terminal segment. It is computed by
C_next=a*C+2^i at an odd position i and by leaving C unchanged at an even
position. Thus the terminal map is

    z = (a^d*u + sigma*C_s)/2^ell.

For any middle word with e odd positions i_1<...<i_e in {0,...,M-1},
its unsigned normalized carry is

    D = sum_{r=1}^e a^(e-r) 2^(i_r-M).

Each coefficient is positive. Placing every odd position as early or as
late as possible therefore gives the exact extreme bounds

    D_min = (a^e-2^e)/[(a-2)2^M],
    D_max = (a^e-2^e)/[(a-2)2^e].                     (TG1)

Both extremes are attained among binary words of that length and count;
they need not be attained for the specified v. When e=0 both are zero.
The true endpoint lies in the interval with endpoints

    L + sigma*(a^d/2^ell)*D_min,
    L + sigma*(a^d/2^ell)*D_max,

    L = [a^(e+d)*v + sigma*C_s*2^M]/2^(M+ell).       (TG2)

Moreover, integrality of the state u immediately before the terminal
segment gives

    z = sigma*2^(-ell)*C_s mod a^d.                  (TG3)

The inverse in (TG3) exists because a is odd. If

    D_max-D_min < 2^ell,                             (TG4)

the interval in (TG2) has length less than a^d. It contains at most one
integer satisfying (TG3). For an actual word it contains its endpoint,
so that endpoint is recovered exactly. This also works for d=0, with
modulus 1. There is no continuity assumption about a later block.

The recovery is explicit. Write R for the residue in (TG3), q=a^d, and
I_low,I_high for the sorted endpoints of (TG2). Compute

    l = ceil((I_low-R)/q), u = floor((I_high-R)/q).

An actual word satisfying (TG4) has l=u and z=R+q*l. If x was the original
source of the h steps, its entire signed carry is then recovered as
2^h*z-a^k*x. A retained prefix is evaluated from x; it is not a new source
threshold.

**Standing: author-recorded.** The hypotheses include native
realizability. The carry recognizer below makes that hypothesis explicit.

## A uniform split at every height

For a=3, let n=h-m and choose ell=ceil(3n/8). Then M<=5n/8. Since
3^5<2^8,

    (3/2)^M < 2^ell  for n>0,
    D_max-D_min <= (3/2)^e-1 <= (3/2)^M-1 < 2^ell.

The zero-length case is immediate. Consequently a native h-step endpoint
is exactly determined by the original integer, its total odd count, its
retained prefix and at most ceil(3(h-m)/8) terminal parities. This is valid
for both 3x+1 and 3x-1. It deletes at least floor(5(h-m)/8) middle bits
from the path description. The original integer still retains all its
information; this is not an entropy or randomness claim.

For a=5, ell=ceil(3n/5) suffices by 5^2<2^5 and (TG1). This is a control
identity, not a descent certificate. The sharper count-dependent test
(TG4) often permits fewer terminal bits than either uniform bound.

This is an unbounded transfer theorem covering every native count class,
not just a finite fitted panel. Its price is conditioning on a terminal
segment and retaining the native middle-word condition. It does not make
the conditional source multiplicities uniform.

## The discontinuity family is repaired with a short terminal segment

For the native core family x=2^(3r+1)-5, r>=24, take h=3r, k=2r,
P=9^r. Its shortcut word is (110)^r, z=2P-5, and

    B(x)=(3P-7)/4, t=2r+1, A=3r+3.

Without any prefix, the omitted carry at the integer endpoint is

    C_h/2^h = 5[(9/8)^r-1],

which grows without bound. It cannot be discarded on the strength of
small normalized source carry. Set s=ceil(2r/7) and retain only the last
s periods (ell=3s, d=2s). The middle has e=2(r-s). Now

    D_max=(9/4)^(r-s)-1 < 8^s=2^ell,

because 9^5<2^16 and s>=2r/7. Thus (TG4) holds and the residue modulo
9^s recovers z exactly. The retained fraction tends to 2/7 of the word,
instead of retaining all but one period as in the ordinary-integer
rounding repair. All original first-block core and source-survival guards
remain valid for r>=24. No assertion about its second-through-sixteenth
boundary descent is added.

## Exact carry recognition

Define the finite carry language

    C_(M,e)={sum_{r=1}^e a^(e-r)2^i_r:
                  0<=i_1<...<i_e<M}.

For a candidate z, undo the known terminal segment to obtain

    u=(2^ell*z-sigma*C_s)/a^d,
    C_req=sigma*(2^M*u-a^e*v).

The complete missing condition is C_req in C_(M,e). It has an exact
greedy recognizer. For r=1,...,e, take i_r=v2(C_req), require that these
positions strictly increase and remain below M, and subtract
a^(e-r)*2^i_r. Reject a nonpositive remainder before all e terms have been
read, or a negative subtraction, and require final remainder zero. With
e=0, accept exactly carry zero.

Proof: in a valid carry, the least occupied power of two is unique and
has odd coefficient a^(e-1), so its valuation reveals i_1. Subtracting
that term gives the identical problem with one fewer term. Conversely,
successful subtraction constructs exactly the required representation.
For example, carry 6 is rejected at length 3 and count 2: the first subtraction is 6, leaving zero while one more odd term is required.

Carry membership and the affine identity also certify native parity
realizability, not just an arbitrary rational interpolation. At each first
bit, the parity of the affine identity forces v even for a proposed zero
bit and odd for a proposed one bit. Dividing by two gives the shorter
identity. Induction realizes the proposed word from the same integer v.
The same argument verifies the terminal segment after its integral inverse.
For the native maps here every intermediate value stays positive.

The language has the exact disjoint recursion

    C_(M,e) = 2*C_(M-1,e)
              union [a^(e-1)+2*C_(M-1,e-1)],

where C_(M,0)={0}, and C_(M,e) is empty if e<0 or e>M.
The displayed recursion is used for 1<=e<=M. The branches have opposite
parity. This can be used as a deterministic transfer recursion; it does
not authorize assigning either branch fresh probability 1/2 after earlier
guards. Population estimates must keep its carry membership or an actually
proved payment for removing it.

**Standing: author-recorded.** Together, the interval,
congruence and carry recognizer give an exact source-preserving local
transfer. They do not establish contraction of its weighted population.

**Verification record.** Complete author argument with exact finite replay, without independent review. All unproved population comparisons remain explicitly open.
