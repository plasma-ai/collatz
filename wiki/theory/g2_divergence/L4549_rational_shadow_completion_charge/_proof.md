---
name: theory/g2_divergence/L4549_rational_shadow_completion_charge/_proof
title: "Rational-shadow completion — argument"
desc: "Ternary denominator payment, literal odd ancestors, the exact smooth price and its finite counterexample."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# Rational-shadow completion — argument

***

Let x_t=T^t n, y_t=T^t((n-1)/2). Their actual same-clock relation is

    x_t+1=A_t(y_t+1)+C_t,
    A_t=2*3^k, k=O_x(t)-O_y(t), C_0=0.             (1)

Here O counts actual odd steps. With branch pair (input,companion), direct
substitution gives

    11: A'=A,   C'=3C/2;
    00: A'=A,   C'=(C+1-A)/2;
    10: A'=3A,  C'=3(C-A)/2;
    01: A'=A/3, C'=(C+1)/2.                        (2)

The identity in (1) also shows C has only a power-of-three denominator.
For xi=C_t-1<0 and D=v2(y_t+1),

    x_t-xi=A_t(y_t+1), v2(x_t-xi)=D+1.             (3)

A rational with odd denominator has an unambiguous parity in the 2-adic
integers. The parity-residue lemma for shortcut words now makes x_t and
xi agree for their first D+1 branches. Suppose the latter reaches -1
in r=s+e<=D+1 branches. The reduced denominator 3^j can lose a factor
of three only at an odd branch, so s>=j. Comparing affine endpoints gives

    x_(t+r)+1=(3^s/2^(s+e))(x_t-xi).               (4)

Define

    z+1=3^j(x_t-xi)/2^(e+j).                       (5)

The factor 3^j clears the odd denominator; (3) and r<=D+1 show that
D+1-e-j>=s-j>=0, so division by 2^(e+j) is integral. Moreover

    d(z)=D+1-e-j>=s-j.

The first s-j branches from z are therefore odd and, by (4), give exactly
x_(t+r). Positivity follows too: write z+1=2^a W with W positive odd.
If a>0 then z>=1. If a=0, necessarily s-j=0, so z=x_(t+r)>0.
Thus the source is one ordinary positive integer, not the rational shadow.

## Exact original charge and a separate clock merger

Let b_y=v3(y_t+1), and let phi(y_t) be its core after removing both
2 and 3. Formula (3) and (5) give

    Psi(z)=(phi(y_t), D+b_y+1+k-e).                 (6)

For example, the two valuations in (5) are D+1-e-j and b_y+k+j;
the latter is nonnegative because z+1 is an integer. The all-odd literal
path preserves Psi, so Psi(x_(t+r))=Psi(z). By
[[theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum/_index|L4547’s normalization]], this is an ordinary ancestor order in the same grand orbit.
To contradict an original minimum (u0,d0), it must be strictly smaller
than that pair. Local contraction of ordinary size is not this comparison.

Since r-1<=D, the companion takes r-1 odd steps. Dividing its centered
value by (4) gives

    y_(t+r-1)+1=3^q(x_(t+r)+1), q=e-k-1.            (7)

If q=0, the original half-source merges with n. The half-source already
has order (u(n),d(n)-1), whether or not z pays. For q!=0, this is a
centered coefficient relation only. No full-future conclusion follows.

## Literal counterexamples to two local shortcuts

At n=219, h=109, t=16 the actual pair is

    x=67, y=103, A=2/3, C=-4/3, xi=-7/3, D=3.

The rational shadow follows 1100 to -1; s=e=2 and j=1. The uncorrected
expression (x-xi)/2^e-1 is 49/3. Formula (5) gives z=25 and Tz=38=x_20.
This refutes only omission of the ternary correction when j>0.

For the original-price failure take

    n=5896667131, h=2948333565, (u0,d0)=(1474166783,2),
    input word 11011011011011011010110110101010.

At time 29 the actual values are

    x=12765580778, y=19148371171,
    A=2/3, C=-7/3, xi=-10/3, D=2.

The shadow word 010 reaches -1, so s=1,e=2,j=1. Formula (5) gives
z=x_32=4787092792 with Psi(z)=(4787092793,0)>(u0,d0), and (7) has
q=2 rather than zero. Every input Psi through time 32 respects the
original floor; its first violation occurs at 33. Exact replay to the
actual 1,2 tail proves

    sup_{h>=0}(3d(T^h n)-2h)=6.

In particular the initial time is pd: for h>0, the depth score
3d(T^h n)-2h is no greater than its value 3d(n)=6 at h=0. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/evidence/_index|retained evidence]] computes the entire finite prefix to 1 and uses the
explicit periodic tail for the infinite supremum. It does not infer a
complete envelope from an unbounded truncation.

This is a counterexample to the local completion-plus-observed-floor
implication. It is convergent and hence neither divergent nor a global
minimum of a divergent H2 set. The latter supplier remains open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/completion_limits|finite repairs]] additionally test longer delays and deeper bursts.

**Controls.** All formulas above use the positive 3x+1 centered coordinate
x+1 and actual literal orbits. They do not prove convergence, and remain
compatible with the signed cycle used as a negative shadow. A different
odd affine map requires its own centered coordinate and price calculation.
The native positive control tests for the proposed paid operations are
retained with L4548; no universal control-map commutation is asserted.
