---
name: theory/g0_cycles/L11796_forcing_seven_boundary/_proof
desc: "The natural shared-value barycentre closes with forcing seven, and its unit repair loses integrality."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11796_forcing_seven_boundary/_proof

***

Use zero-based physical phases x_0=X,...,x_2k=X. Writing A_a and B_a for
the two displayed physical blocks, direct composition gives

    T_Aa(Y)=2P_a(Y)+1,       T_Ba(2Y+1)=P_a(Y).

There are an odd number of returns, so the first lap starts on the first
sheet and ends on the second: x_k=2X+1. The second lap returns to X.
The block exponent sums are a+7 and a+9; the first lap has one more
A block, hence sum e-1. The incoming exponent at x_k is1,
hence x_(k-1)=(4X+1)/3=B. Thus the proposed barycentre is an existing
source value. The final two physical exponents are1,5. With z=x_(2k-2),

    X=(9z+5)/64,        B=(3z+7)/16.

The actual path from B to z uses k-1 unit rows and exponent sum e-4:
the first half has sum e-1 and its final exponent is1; the last two
rows have sum6. Adding the displayed forcing-seven row makes counts(k,e).
Its composite numerator is C_B=(4C+D)/3. Replacing seven by one subtracts
exactly T=6*2^(e-4), yielding the stated literal unit word w. All its
exponents are positive. D>0 and its numerator is positive, so its unique
fixed point is positive rational.

On an ordinary source B is an actual odd integer and D|C_B. Since D is
odd and coprime to three, gcd(D,T)=1. Hence gcd(D,C_w)=1. Also e>=8
and D is5 or7 modulo8, so D>1. The repaired target therefore has reduced
denominator D and cannot be an ordinary integer cycle. At forcing c the
defect is6c*2^(e-4); the unit coprimality argument cannot be transferred
while suppressing c. No exclusion of the signed or changed-forcing controls
is asserted.

## Arbitrary terminal replacements

For an integer0<=r<k, keep the first r exponents of w and replace the remaining l=k-r with
any positive exponents of sum s=e-S_r. Composition gives

    C_new-C_B = 2^S_r (C_tail-F).

As D is odd, a numerator congruent to C_B modulo D requires D|C_tail-F.
For a positive-exponent unit word of length l and sum s,

    3^l-2^l <= C_tail <=
    3^(l-1)+2^(s-l+1)(3^(l-1)-2^(l-1)).

Indeed every proper prefix sum is at least its length and at most s minus
the remaining length. The simultaneous minimizer puts all excess in the
last exponent; the simultaneous maximizer puts it in the first. This
also proves the displayed formulas and covers l=1.

Under the strict bound in the statement, divisibility forces C_tail=F.
But F is the numerator of the old tail with final forcing seven.
Subtract its leading3^(l-1), then read the exact two-adic valuation to
recover the first exponent; the residual numerator is odd. Repeating
recovers the old tail exponents and ends at residual7. A unit numerator
of the same length ends at residual1. Thus equality is impossible.
This argument covers an arbitrary replacement tail, not only a bounded
number of changed exponents. Failure of the bound does not imply existence.

**Verification.** Author-recorded algebraic proof, with all canonical cuts
of the two retained rational calibrations and exact small-word checks in
the replay. It neither supplies a different global correction nor excludes
the original integer source. The corresponding finite applications are
recorded separately in L11797.
