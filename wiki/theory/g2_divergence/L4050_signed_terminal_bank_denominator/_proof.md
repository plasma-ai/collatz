---
name: theory/g2_divergence/L4050_signed_terminal_bank_denominator/_proof
title: Proof of the exact bank and denominator cost
desc: Affine conjugation gives the telescope; a unique smallest three-adic valuation prevents cancellation.
tags: []
sources: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# Proof of the exact bank and denominator cost

***

All logarithms used for height are base two. For a reduced rational p/q,
q positive, write H(p/q)=max(|p|,q). A positive P5 history uses
f_d(z)=(3^d z+2^d)/2^(d+1), with d=v_2(z) in {2,3}, and counts only blocks
whose departure and terminal anchors both lie in D. The exit block is
excluded. For a formal word the affine data are defined without assuming
any particular realizer.

## Affine and run identities

Direct composition gives

```text
2^T y = 3^O Z + E,
E(wd) = 3^d E(w) + 2^(T(w)+d).
```

For d=2,3 one has c_d=3^d-2^(d+1) and h_d=2^d. Therefore

```text
F_d(f_d(y)) = (3^d/2^(d+1))*F_d(y).
```

Substituting the affine formula and U=1+22Z/7 gives

```text
U - A(w,d) = 22*2^T*F_d(y)/(7*c_d*3^O).                 (1)
```

The preceding eigenfunction identity proves that A(wd,d)=A(w,d).
At the same prefix, changing from depth two to depth three gives

```text
A(w,3)-A(w,2)
  = (22/7)*(4-8/11)*2^T/3^O
  = (72/7)*2^T/3^O.                                    (2)
```

Reversing the change reverses the sign. At the empty prefix the targets
are -81/7 and -9/7. Summing (2), with every switch and its sign retained,
proves the telescope. No endpoint or limit has been removed.

## Uniform real interval

Write P=2^T/3^O and S=E/3^O. At a block d let
r_d=2^(d+1)/3^d and v_d=h_d/c_d. Then

```text
P_new = r_d P,
S_new = S + v_d(1-r_d)P,
v_2=4, v_3=8/11, and 0<r_d<1.
```

Consequently S+v_d P at any prefix, with any current depth d, is a convex
combination of numbers from {4,8/11}: the preceding block weights are
P_before(1-r_block), and the terminal weight is P. The weights are positive
and sum to one. It follows that

```text
8/11 <= S+v_d P <= 4,
-81/7 <= A(w,d)=1-(22/7)(S+v_d P) <= -9/7.              (3)
```

In an actual positive integer history F_d(y)>0, and (1) and (3) give the
stated positive terminal interval. This term is of the same real size as U;
it cannot be set equal to zero in a cumulative identity.

## Exact denominator after a switch

The summand in (2) at odd count O has valuation v_3=2-O. Odd counts at
successive switches strictly increase by at least two. The initial target
has valuation four or two. The first switch has O>=2, so its summand has
strictly smaller valuation than the initial target; each later switch has
strictly smaller valuation than every earlier term. In a nonarchimedean sum
with a unique term of least valuation, the sum has that valuation. Hence

```text
v_3(A_after_switch) = 2-O.                              (4)
```

Every summand's reduced denominator divides 7*3^(O-2), as do all preceding
summands and the initial target. Equation (4) prevents cancellation of any
of the 3^(O-2) factor. The only remaining choice is whether the factor seven
cancels. This proves both denominator possibilities.

Since |A|>=9/7>1, its height is |numerator(A)|. Multiplying the denominator
bounds by 9/7 and 81/7 respectively gives

```text
(9/7)*3^(O-2) <= H(A) <= 81*3^(O-2).                   (5)
```

In particular log_2 H(A)=(O-2)log_2 3+O(1), with absolute constants.
Regrouping signed switch terms leaves this same rational number and cannot
save an unbounded fraction of its previous base-three height. This is a
statement about this sum; it imposes no restriction on a new nonlinear form.

## Independence and switch precision

A negative rational multiplicatively dependent with 3 must be -3^r for an
integer r, by unique factorization of rational numbers. The only such numbers
in (3) are -3 and -9. Their 3-adic valuations are positive, whereas (4) is
nonpositive. The initial targets are visibly independent of 3 as well.
Constancy within a run completes the independence assertion for every target.

At a switch from depth two to three, the anchor y has v_2(y)=3, so
v_2(F_2(y))=v_2(y+4)=2. At a switch from three to two, y has depth two, so
v_2(F_3(y))=v_2(11y+8)=2. All factors in the denominator of (1) are odd,
and 22 has valuation one. Thus the old target has precision T+3 exactly,
and the new one has precision T+1+v_2(F_new(y)).

The same reasoning holds at the last D anchor. Including its change of depth
changes the target and endpoint term together; it does not append the next
block. This resolves the endpoint convention without an infinite history.

## Integrality and scope

The affine and denominator statements hold formally. Their positive-endpoint
interpretation uses one ordinary positive integer Z throughout its actual
history. In the family Z=7(3^(3a+2)-1)/22, U is the same power 3^(3a+2)
at every prefix. No density statement for varying a is used to construct a
fixed infinite realizer. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/controls|control equations]]
show separately where the endpoint can vanish for 3x-1 and which root
arithmetic fails to transport to 5x+1.
