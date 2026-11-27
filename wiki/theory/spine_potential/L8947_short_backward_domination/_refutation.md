---
name: theory/spine_potential/L8947_short_backward_domination/_refutation
desc: "Refuted domination by the square-summable short backward envelope, with an exact infinite all-odd counterfamily. Proof scope and boundary accounting."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8947_short_backward_domination/_refutation

***

Write c=sqrt(32/27) and S_a=sum_(r=0)^a c^r. In the coordinate z=x+1,
odd steps multiply z by 3/2 and even steps send z to (z+1)/2<=z.
Every path with o odd steps ending at y therefore has
n+1>=(y+1)(2/3)^o. Under 3^o<=y, this implies n+1>=y^kappa,
where kappa=log_3 2>5/8. Positive carry and the source majorant give

```text
F_0(y)<=13*2^(1/4)y^(1/4-11kappa/8)
       <=13*2^(1/4)y^(-39/64).
```

Thus F_0 is square summable. Nevertheless, for every J>=1,

```text
F_0(3^J-1)=(3*2^J-1)^(-5/4)(3^(J-1)/2^J)^(1/4).       (1)
```

The source 3*2^J-2 has one even step followed by J-1 odd steps and
attains (1). We verify the upper bound over all inverse words, including
arbitrarily long even waits. Such a word has o<=J-1 odd steps and
t=o+e total steps. Apply the same guarded inverse word to -1. The
difference from the inverse image of 3^J-1 starts at 3^J and is still
divisible by three before each odd inverse. Hence every odd division
remains integral, with the same parity guard. The final value is -b,
b>=1, and

```text
n=2^t 3^(J-o)-b,     T_-^t(b)=1.
```

Here T_- is the native positive 3x-1 shortcut. Its odd steps do not
decrease a positive integer, so b<=2^e. If b=1, its forward path is
all odd; then n+1 is divisible by three and u(n)=0. Otherwise b>1.
Set a=v_2(n+1). Since 0<b-1<2^e<=2^t,

```text
a=v_2(b-1),     e>=a+1.
```

Let A_*=3*2^(J-1) and A=2^o3^(J-o)>=A_*. Then

```text
n+1>=2^e(A-1)+1 >= (4/5)2^(e-1)(2A_*-1).
```

The last inequality follows from A_*>=3. Also
3^o/2^(o+e) divided by 3^(J-1)/2^J is at most 2^(1-e).
The stream value divided by (1) is therefore at most

```text
(5/4)^(5/4) S_a(c) 2^(-3(e-1)/2).                     (2)
```

For a>=1 use S_a(c)<=(1+c)^a, e>=a+1 and c<10/9.
The worst a=1 bound is strictly below one because
5^5*19^4<4^5*9^4*64; higher a decrease the bound further.
For a=0,e>=2 it is also below one. In the remaining case e=1,
b=2, the value increases with o and is maximal at o=J-1. This proves
(1). Only the specified inverse tree of the native-minus fixed point
1 has been used, not a convergence assertion about that control map.

The original all-odd source a_J=2^J-1 reaches 3^J-1 at time J, with

```text
val(a_J,J)/F_0(3^J-1)
   =3^(1/4)(3-2^(-J))^(5/4)S_J(c) -> infinity.
```

Since K dominates this stream, no finite C works. The exact inverse
checker tests the displayed maximizer through J=128; those finite tests
supplement the argument and are not its infinite warrant.
