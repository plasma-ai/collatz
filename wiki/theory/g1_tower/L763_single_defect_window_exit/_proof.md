---
name: theory/g1_tower/L763_single_defect_window_exit/_proof
desc: |
  Split at the changed bit, use the longer periodic segment,
  and combine its bounded real value with exact literal depth.
tags: []
sources: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# theory/g1_tower/L763_single_defect_window_exit/_proof

***

Use the notation of
[[theory/g1_tower/L763_single_defect_window_exit/_index|L763]].
If there is no changed bit, take t=0 and K=M. Otherwise
let j, with 0<=j<M-1, be its position. The coefficient
segments on its two sides have lengths

```text
K_left=j+1,   K_right=M-j-1,   K_left+K_right=M.
```

The right segment starts at coefficient j+1. Dividing
all of its coefficients by c_(j+1) removes the accumulated
factor caused by the changed bit. Its later ratios are
exactly those of the base periodic word with this phase.
The left segment has the unaltered ratios from the start.

Choose the longer segment, breaking a tie in favor of the
left one. Then K>=ceil(M/2). Its offset is zero or j+1;
in the latter case j+1<M/2. Thus t<=floor(M/2).

Let v_0,...,v_(p-1) be the base periodic choice word in
the selected phase, and h its number of ones. Put

```text
e_0=1,   e_(i+1)=2^v_i e_i,
A(z)=sum_(i<p)e_i z^i,   B(z)=1-2^h z^p.
```

The infinite periodic coefficient series is A/B, because
e_(i+p)=2^h e_i. It agrees with the selected normalized
segment through K coefficients, so B H_K-A is divisible
by z^K. The largest coefficient in A is at most 2^(p-1),
and B has height 2^h<=2^p. Its degree is p. For M>=8,
p=ceil(3M/8)<ceil(M/2)<=K.

For q in (0,1/4), the denominator B(q) is positive and
the real periodic series satisfies

```text
1/(1-q)<=A(q)/B(q)<=1/(1-2q)<2.                    (1)
```

Write u=2^d/D. Since a>d, q>u. Therefore
(1-u)/(1-q)>1, whereas (1-u)/(1-2q)<2. This proves
-2<xi<-1. In particular |xi+1|<1.

For a reduced rational y with exact depth d, its
denominator is odd and

```text
2^d<=|A_y+B_y|=B_y|y+1|.                           (2)
```

If xi=y and B_y<=2^d, equations (1) and (2) contradict
|xi+1|<1. The stated cleared form is a nonzero multiple
of y-xi, proving the literal exit.

Finally N(B)=1+2^(h-p)<=2 and
B(q)=1-2^h q^p>=1-(2q)^p>1/2. Since 1-2q>1/2,

```text
eta=B(q)(1-2q)/[N(B)(2q)^K]
    >1/[8(2q)^K]>2^(K-3).                          (3)
```

The construction replaces the original row and recentres
the literal seed when necessary. It does not assign the
original order M to a row with only K terms of contact.
