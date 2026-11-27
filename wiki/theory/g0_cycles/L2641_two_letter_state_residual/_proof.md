---
name: theory/g0_cycles/L2641_two_letter_state_residual/_proof
desc: "A two-letter source determines its full interpolation residual from each actual state and constrains its period by a second exact order. Proof and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2641_two_letter_state_residual/_proof

***

## Source weights and the exact residual

Let both exponent letters 1 and 1+H occur, H>=2. Write

```text
B=2^H-1, D=2^A-3^K, E=abs(D)/gcd(abs(D),abs(b)),
S_i=sum_(j<i)e_j, W=sum_(e_i=1) 2^S_i*3^(K-1-i),
Q=E/gcd(E,W), J=B/Q.
```

The source consists of positive odd integers satisfying every literal row
3x_i+b=2^e_i*x_(i+1), with b odd and nonzero. Its one-place rotated word
has normalized height H on letter-one phases and zero on the other phases.
[[theory/g0_cycles/L2638_source_rotation_supplier/_index|The two-level
source-rotation identity]] therefore gives Q|B and the exact intermediate
criterion Q|2^h-1. The common modulus includes all prime powers. Since
E divides D and D is coprime to three, gcd(Q,3)=1.

Here is the additional state identity. If the initial letter is 1, the
rotation-height identity gives 2^H*x_0-x_1=b*B*W/D, and the actual row is
2x_1=3x_0+b. If the initial letter is 1+H, it instead gives
2^H*(x_0-x_1)=b*B*W/D and 2^(H+1)x_1=3x_0+b. Both cases yield

```text
b*W/D = ((2^(H+1)-3)*x_0-b)/(2*B).
```

The reduced positive denominator on the left is E/gcd(E,W)=Q.
The numerator on the right is even and is congruent to -(x_0+b) modulo
B. Since B is odd, reduction gives

```text
Q=B/gcd(B,x_0+b).
```

Every phase obeys 2(x_(i+1)+b)=3(x_i+b) modulo B. To justify dividing
by the phase gcd, note that for every prime dividing B except three,
multiplication by 3/2 preserves its truncated valuation in x_i+b.
For a power of three dividing B, periodicity forces that whole power
to divide x_i+b: otherwise the truncated valuation would strictly
increase each circuit. Thus gcd(B,x_i+b)=J is independent of i.
After division by J, (x_i+b)/J is a unit modulo Q, so iteration gives

```text
ord_Q(2*3^(-1)) | K.
```

Orders at modulus one are defined to be one. These identities are
consequences of one complete integer cycle. Neither an independently
chosen residue nor a rational orbit supplies the phase gcd.

## Literal interpolation and least-source consequences

For 0<h<H put r_i=h when e_i=1 and r_i=0 otherwise, and set
v_i=e_i+r_i-r_(i+1). Every v_i is positive. The full-prime-power criterion
above says that its target is integral exactly when Q|2^h-1. The
strict-convexity part of L2638 gives a strictly smaller maximum. Its
primitive period is at most K. For an ordinary nontrivial source A<2K,
the target cannot be the fixed odd state one, whose word has every letter
two. It therefore lowers original primitive-period/maximum rank.

Consequently a least nontrivial ordinary source with this alphabet must
have ord_Q(2)=H. For H=2, Q|3 and gcd(Q,3)=1 force Q=1, so h=1 works.
For H=6, Q|63 and gcd(Q,3)=1 force Q|7, so h=3 works. Both cases are
excluded without a restriction on the counts' gcd.

If gcd(K,A)=1 and A=K+H*n, then gcd(K,H)=1. The period condition forces
gcd(H,ord_Q(2/3))=1. A complete finite arithmetic lemma is enough here:
for each 2<=H<=29, enumerate all divisors Q of 2^H-1 that are coprime to
three and have ord_Q(2)=H. None has gcd(H,ord_Q(2/3))=1. The shared
evidence computes the full divisors and exact orders; it bounds H, not
the source period. Thus a least ordinary source with coprime counts
cannot have an alphabet {1,1+H} in this H range.

The limit is explicit. At H=30, Q=331 has ord_Q(2)=30 and
ord_Q(2/3)=11. The literal changed-forcing word (31,31,1^75) has
(K,A)=(77,137), Q=331 and forcing
526341684176528921673310337912784756839. It has no intermediate
integral target. This is not an ordinary countercycle.

Nor can Q be assumed to be a prime power. The word (1^17,13), with
forcing 19609181 and counts (18,30), has Q=35 and order 12, formed
from orders four and three modulo five and seven. All eleven
intermediate heights fail. Separate prime-power successes at different
heights do not yield a simultaneous height.

## Fixed-forcing normalization

Because J is odd, z_i=(x_i+b)/(2J) is an integer. Direct substitution
in each literal source row gives

```text
e_i=1:   z_i even, 2*z_(i+1)=3*z_i;
e_i=1+H: z_i odd, 2^(H+1)*z_(i+1)=3*z_i+b*Q.
```

The parity statements follow from integrality of z_(i+1) and the
oddness of bQ. For ordinary b=1 the high-row forcing is exactly Q;
clearing a rational source instead gives bQ. This distinction is
retained in the fixed-331 first test described in the
[[research/g0_cycles/trace_integrality/source_arithmetic/finite_tests|finite
domains and controls]]. The normalization is not itself an ordinary
target of lower rank. Arbitrarily many high rows remain open.
