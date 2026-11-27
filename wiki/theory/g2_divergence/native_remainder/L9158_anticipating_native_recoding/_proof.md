---
name: theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_proof
title: Proof of L9158
desc: A 17/32 affine recoding with a symbol-dependent intercept is a literal smaller H2 output; an arbitrarily shrinking uniformly bounded family would exclude the binary language.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Proof of L9158

The source recurrence is
$128z_{i+1}=243z_i+c_{s_i}$ with $c_0=172,c_1=136$.
Set $\alpha=17/32$, $\beta_0=-15/8$, and $\beta_1=-5/4$.
The output deposit for a transition $ab$ is
$E_{ab}=\alpha c_a+128\beta_b-243\beta_a$:

| Transition | Deposit | Native word |
| --- | --- | --- |
| 00 | 307 | 0111110 |
| 01 | 387 | 0111011 |
| 10 | 136 | 1110110 |
| 11 | 216 | 1110011 |

The source residues $92+128a$ and $40+128a$ give
$W_i=47+68a$ and $W_i=20+68a$. These are positive integers, and
$W_0<r$. The affine identity gives
$128W_{i+1}=243W_i+E_{s_i s_{i+1}}$.

For a specified seven-bit native word, the input is uniquely determined
modulo $128$ by its endpoint-integrality equation, since the multiplier
numerator $243$ is odd. Thus the integral endpoints above prove that
each displayed word is the actual native word of $W_i$, not a formal
choice of branch. Induction follows the single original $W_0$ forever.

The positive deposits imply $W_i\ge\lambda^iW_0$. Within any block all
values are at least $W_i/128$, so the whole orbit diverges. The longest
one-run, including transitions between the four words, is five.
For $d(t)=v_2(S^t(W_0))$ this gives
$D(t)=\sup_{h\ge0}(3d(t+h)-2h)\le15$.
If pd times, defined by $D(t)=3d(t)$, ceased, the envelope recurrence
$D(t)=\max(3d(t),D(t+1)-2)$ would force $D(t+1)=D(t)+2$
forever. Hence bounded $D$ gives cofinal pd times.

The first four letters are 0111 when $s_i=0$ and 1110 when $s_i=1$.
Their affine formulas directly give
$$
S^4(W_i)=\frac{17z_{i+1}-76}{36}.
$$
Where $A_i=(17z_i-76)/36$ is integral, the same cylinder calculation
gives $W_i=S^3(A_i)$, using 110 or 011 according to $s_i$.
Thus this construction reaches the guarded recoding's tail; it does
not furnish a closed class on which to iterate strict descent.

## The shrinking-family implication

Consider a recoding with slope $\alpha=A/128^d$ and intercept
$\beta(w)=B(w)/128^d$ on the $2^d$ future states. Every edge
$w\to w'$ must satisfy
$$
E=\alpha c_{w_0}+128\beta(w')-243\beta(w),
$$
with $E$ among the 21 deposits of seven-bit five-one words. Integrality
on its full source cylinder is
$$
B(w)\equiv-A r_w\pmod{128^d},
$$
where $r_w$ is that cylinder's source residue.

A finite-state intercept is bounded. Evaluate the identities on the
bounded negative real coding of any infinite binary tape. The source
coding lies in $[-172/115,-136/115]$. The output deposits range from
96 to 729, so its bounded real coding lies in
$[-729/115,-96/115]$. Unwinding the recurrence, with the bounded
intercept remainder tending to zero, gives
$\beta(w)=W_{\rm real}-\alpha z_{\rm real}$.
For $0<\alpha<1$ these intervals imply $-7<\beta(w)<1$ on
every state. Every state has an infinite continuation, so none is omitted.

If a fixed positive infinite ordinary source existed, its $z_i$ would
diverge. For any one of the hypothesized recodings the resulting integral
$W_i=\alpha z_i+\beta(w_i)$ would therefore tend to positive infinity.
The same endpoint-integrality argument makes it a literal native orbit.
But $S$ preserves the nonpositive integers and fixes 1, so it must start
at $W_0\ge2$. Choosing a recoding with $\alpha r<1$ instead gives
$W_0=\alpha r+\beta(w_0)<2$, a contradiction.

The explicit source price is therefore $\alpha<1/r$. The recoding family
that would pay it is unproved. A smaller H2 output alone does not prove
the restricted binary exclusion: it need not remain in the binary class.
Applying this construction to a globally least H2 original would contradict
minimality if that original were binary from time zero. No such extraction
from arbitrary H2 has been established.

## Finite controls

The three retained source prefixes give initial outputs
$246479$, $303912$, and $22665207862531512372327359$.
The evidence verifies their literal words. The complete stated search with
one-symbol intercepts also finds other guarded phases; it is not a
classification of arbitrary transducers.

For the bounded-state equations above, exact period filters followed by
full state consistency exclude every scale
$0<A/128^d<17/32$ for $1\le d\le5$.
There are $0,0,0,10,1577$ surviving candidates after the period filters,
and all fail exact arc consistency. This finite result gives no uniform
floor in $d$; the
[[theory/g2_divergence/native_remainder/L9159_finite_period_scale_barrier/_index|finite-period barrier]]
explains why a fixed finite set of periodic tests cannot supply one.

The smaller-output construction uses the ternary deposits and genuine
positive integer cylinders. It does not assert an ordinary realization of
every infinite binary tape. Signed and plus-five substitutions do not
preserve these deposit equations and initial price.
