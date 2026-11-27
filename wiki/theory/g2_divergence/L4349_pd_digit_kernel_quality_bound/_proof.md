---
name: theory/g2_divergence/L4349_pd_digit_kernel_quality_bound/_proof
title: Proof of the complete digit-window bound
desc: |
  Explicit full-kernel formulas, the high-precision exceptional class and a sharp cheap-row family.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of the complete digit-window bound

***

**Verification record.** Complete author argument, tier 0; no independent
review or Lean verification is asserted.

The shifted shortcut map is E(y)=3y/2 for even y and C(y)=(y+1)/2 for
odd y. Prefix pairs P_j=(a_j,E_j) satisfy P_j(y)=2^j y_j. For an
integer coefficient vector c on positions 0,...,H, put
F_i=sum_j c_j P_(j+i) and B=sum_j |c_j|. Require F_0(y)=0 and
its leading coefficient s odd. If F_1(y)!=0, write g for its full odd
content, N=v2(F_1(y)), and Q=2^N*g/norm1(F_1). No dyadic support
weights are imposed in this theorem.

For K=3 modulo 6, 2^(K+4)=2 modulo 9, so y is integral; it is even
with v2(y)=1. Its first four states have the ECCE branches and reach
2^K+1 at time four. The next K contracting states have the form
2^j+1 with j>=1, and the exit is 2. The subsequent cycle is 2,3.
Every positive depth on the full orbit is therefore one. In particular
3d_j-2j<=3d_0, which proves the global pd assertion. Also
2^K<y<2^(K+1), so its binary length is H=K+1.

## The complete original kernel

For K=3 mod 6, K>=3, take the ordinary positive integer

    y_K=(16*2^K-2)/9,       H=K+1.

Its exact word begins E C C E C^K and reaches 2 at time K+4, then follows
the 2,3 cycle. Every positive depth on this entire orbit is one. In
particular time zero is globally pd of depth one, not a finite-parity
assertion. Its H-bit digit root has cost O(K). The first long-C return is
already ECCE, with exit w=(3y_K+6)/8.
The complete weighted first-return floor in the scalar-selection argument
is 2w/9, which grows exponentially in K.

We now keep all original coefficients on P_0,...,P_H, not just the digit
root or its carries. Let c=(c_0,...,c_H) be any initial evaluated zero row
whose leading coordinate s is odd, and let B=sum |c_j|. Put D=sum_(j>=4)c_j.
The complete prefix pairs on this window are

    P_0=(1,0), P_1=(3,0), P_2=(3,2), P_3=(3,6),
    P_j=(9,2^j+2), 4<=j<=H+1.

Thus F_0=s(1,-y_K), and direct substitution gives the full first output

    F_1=(A,-2s*y_K+r),
    A=s+2c_0+6c_3,
    r=2(c_1+c_2)+6c_3-2D,
    alpha=A-2s.

The quantities s,A,alpha are odd, and

    |A|<=9B, |r|<=6B, |alpha|<=9B,
    9F_1(y_K)=2^(K+4)*alpha+Delta,
    Delta=9r-2alpha, |Delta|<=72B.                       (P7)

If 6B<y_K, then |alpha*y_K+r|>=y_K-6B>0. Thus every such cheap
genuine root first fails at shift one. In particular forcing a second
evaluated zero in this same full window costs at least y_K/6.

Suppose also 3B<y_K and 72B<2^K. Let g be the full odd content of F_1.

* If Delta!=0, its smaller valuation controls (P7), so

      v2(F_1(y_K))=v2(Delta),
      Q <= 648 B^2/(2y_K-6B).                           (P8)

  This uses g<=|A|<=9B and the actual two-coordinate norm, not merely
  the evaluated failure.

* If Delta=0, then 9r=2(A-2s). Moreover

      9(-2s*y_K+r)=-32s*2^K+2A.

  Since g is odd and divides both coordinates, g divides s. Also

      |A|+|-2s*y_K+r|
        >= (7/9)|A|+|s|*(2y_K-4/9),
      Q <= 2^(K+4)/(2y_K-4/9) < 5.                    (P9)

  The precision is exactly K+4. This is the high-precision exceptional
  case, kept with its numerical content rather than discarded.

Consequently, for any budgets B_K=o(sqrt(y_K)), the supremum of Q on the
complete genuine initial kernel at those budgets has limsup at most 9/2.
This includes arbitrary odd initial multipliers, every expanding relation,
every carry, and all cancellations within this entire H+1-column support.
It is not a bound on still larger supports.

The upper limit is attained asymptotically by explicit cheap rows. The
C positions t below H partition the binary digits of y_K: write

    y_K=sum_t b_t 2^t, 0<=b_t<2^(t_next-t),

with t_next=H at the end.
Define the digit root by R_0=1, adding b_t at position t and subtracting
b_t at position t+1. Each P_(t+1)-P_t=(0,2^t) on C, so R gives
(1,-y_K). Here t=1,2,4,5,...,H-1, its first two digit blocks are
b_1=1,b_2=3, and all later blocks are binary. Hence its price is O(K),
and direct shifting gives (-15,-2y_K-12).
Let U_0=(-3,1,0,...) and U_3=(0,0,0,-3,1,0,...)
be the two expanding relations, and let V=(0,-2,3,-1,0,...) be the first
carry. The row

    c=3R-3U_0-U_3-7V

has complete first output

    F_1=(33,-6y_K+6),  g=3,
    Q=2^(K+4)/(2y_K+9) -> 9/2.                         (P10)

Its full gcd is exactly three: an additional factor eleven would require
y_K=1 mod 11, incompatible with 9y_K+2=2^(K+4).
Its coefficient price is O(K) (the retained cases have B=K+40).
For the unmodified digit root, F_1=(-15,-2y_K-12) and its precision is
one; its Q tends to zero. Thus merely choosing more complete formal
relations does improve that particular root, but the entire sub-square-root
price class still has the bounded envelope (P8)-(P9). This is why the test
retains the full kernel rather than reporting the first cheap-root failure
as a universal obstruction.

**Standing: proved, with an exact positive-integer counterfamily to the
unqualified cheap-root-to-useful-height or cheap-root-to-long-delay bridge.**
The sources y_K vary and converge. They refute only a local assertion
based on pd depth, ordinary digit integrality, support H and cheap original
coefficients. They do not refute a DIV-conditioned same-fixed-seed supplier.
The causal feature is the long contracting tail ending at 2. Excluding or
replacing that feature on one hypothetical DIV source is still a necessary
part of a useful repair.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/evidence/_index|The finite evidence]] reconstructs the entire tails,
both displayed rows and the control formulas. The inequalities above,
rather than the finite samples, cover every coefficient vector.

## Controls and the precise delay obstruction

For E(y)=py/2 with odd multiplier p and C(y)=(y+beta)/2 with
beta in {-1,1}, the same finite-window
calculation, on an actual E C C E C^K word, is

    P_j=(p^2,beta*(2^j+6p-16)), j>=4 inside the C run,
    A=s+(p-1)*(c_0+p*c_3),
    r=beta*[2(c_1+c_2)+6(p-2)c_3-(6p-16)D],
    p^2 F_1(y)=2^(K+4)*(w-beta)*(A-2s)
                      +p^2*r-beta*(6p-16)*(A-2s).     (P11)

The signed test uses p=3,beta=-1,y=1138,K=7,w=4, and the native quinary
test p=5,beta=1,y=62914,K=15,w=4, with y=1 mod 3 retained. The latter's
digit root costs 9 but has Q=2/125833. The signed fixed point z=0 has
identically vanishing prefix evaluations; it is explicitly excluded from
the nonzero consumer. Nothing in (P7)-(P11) imports real convergence for
integer nonvanishing or silently keeps the ternary growth coefficient at
multiplier five.

Postponing the first failure within the same full H-bit window
has a quantitative obstruction: F_0(y)=F_1(y)=0 with odd s implies
B>=y/6 by (P7). Adding the
expanding relations is therefore not a cheap way to manufacture that
missing delay. A longer support could behave differently, and is not
excluded. Likewise, on a DIV source the end of each such C run must tend
to infinity; the bounded-exit family above supplies no estimate once its
H-bit support must include later orbit structure. These are explicit limits
of this test, not reasons to discard the higher-delay route.
