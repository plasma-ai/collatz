---
name: research/g0_cycles/paired_input_cylinders/window_lifts/separation_limits
desc: "Exact rotation content and a confined-word lower bound limit a specified prefix count without ruling out full-conductor arithmetic."
tags: []
sources: []
created: 2026-10-30T12:55:00Z
updated: 2026-10-30T12:55:00Z
---

# research/g0_cycles/paired_input_cylinders/window_lifts/separation_limits

These are author-recorded supporting arguments for the
[window-lift route](_index.md). They leave the whole paired branch open.
Use the block maps of L13062, with composition
$\tau_{uv}=Q_v\tau_u+P_u\tau_v$.

## Multi-arc identity and exact rotation content

Let $w=u_1b_1u_2b_2$ and $v=v_1b_1v_2b_2$, where each pair
$(u_i,v_i)$ has equal label counts. Put
$\delta_i=\tau_{u_i}-\tau_{v_i}$. Direct composition gives

$$\tau_w-\tau_v
 =Q_{b_2}\bigl(Q_{b_1u_2}\delta_1+P_{u_1b_1}\delta_2\bigr).$$

When $v$ is a rotation, $g=\gcd(D,\tau_w)$ divides the bracket.
Recutting the same comparison gives a unit-equivalent relation modulo
$g$. This recutting redundancy is not a bound on the content of all
comparisons of different rotations.

For a nonconstant cyclic block word, let $\tau_i$ be the translations
of its rotations. Then

$$\gcd(D,\tau_i-\tau_0\text{ for all }i)=\gcd(D,\tau_0).\tag{1}$$

Indeed, modulo the gcd on the left all $\tau_i$ equal $\tau_0$.
The transport relation
$p_i\tau_{i+1}=q_i\tau_i+t_iD$ implies divisibility of
$(p_i-q_i)\tau_0$. The values $p_i-q_i$ are $7,5,-17$;
any two distinct values are coprime. Hence that gcd divides $\tau_0$.
The reverse divisibility follows from rotation transport and
coprimality with every $p_i$.

Write $z_i=a_i/d$ in lowest terms. The same transport gives

$$\operatorname{den}(z_{i+1}-z_i)
  =\frac{d}{\gcd(d,p_i-q_i)}.\tag{2}$$

To see this, use
$p_i(a_{i+1}-a_i)=(q_i-p_i)a_i+t_i d$ and
$\gcd(a_i,d)=\gcd(p_i,d)=1$. Integral adjacent differences at two
unequal block types therefore force $d=1$. Thus exact rotation
differences retain ordinary admission. Replacing their word-dependent
values by spacing lower bounds discards information; a limit for the
latter is not a theorem ruling out all multi-arc arithmetic.

The [evidence](evidence/_index.md) checks (1)--(2) on all 9840 words
through eight blocks, and 2000 instances of the two-arc identity.
The guarded rational word $(21)^{17}1^7$ has $g=1$ and nonintegral
differences for every proper rotation; its minimum is above eleven.
It is a control for ordinary admission, not an ordinary cycle.

## The exact counting inequality and its convention

For distinct integer cycle states in an interval of length $\Delta$,
length-$L$ future cylinders give

$$B\le\sum_v\left(1+\left\lfloor\frac{\Delta}{2^{A(v)}}\right\rfloor\right).\tag{3}$$

If each factor's homogeneous drift is confined to width $W$, put
$c=\log_2 3-1$ and $\mu=2+2/c$. Since
$A(v)\ge\mu L-W/c$, (3) gives

$$B\le N_W(L)\left(1+\Delta 2^{-\mu L+W/c}\right).\tag{4}$$

A sampled transfer iteration is not a certified entropy or a uniform
bound for $N_W$. Nor would a value for its entropy establish a barrier
to every argument using exact cycle states.

The real-to-homogeneous bridge has a window-length error. For a segment
with $z_i\ge z_{\min}>0$,

$$\log_2(z_t/z_0)=S_t+E_t,\qquad
0\le E_t\le t\log_2\left(1+\frac5{81z_{\min}}\right).$$

Thus its width is at most the block-state logarithmic range plus
$L\log_2(1+5/(81z_{\min}))$. A whole-period error need not be
$O(1/z_{\min})$. The block maximum also differs from the maximum odd
row $M$: two preceding twos give
$z_{\max}\le(M-1)/32$, while $z_{\min}=(m-1)/18$.
These conventions must be paid before using (4).

## An explicit lower bound for the confined stopping count

Keep a homogeneous multiplier $h\in[1,81/64)$, starting at $6/5$.
If $h<32/27$, choose freely either pair 12 or 21 and multiply $h$
by $2187/2048$. Otherwise append 1 and multiply by $27/32$.
Both rules keep the macro-end multiplier in $[1,81/64)$. During a
pair, either choice keeps it in $[27/32,3/2)$. All resulting words
therefore have homogeneous drift range at most

$$W_0=\log_2(16/9).$$

After $n$ macro steps, let $r$ of them be freely chosen pairs. The
$2^r$ choices give distinct block words, each with

$$L=n+r,\qquad K=3n+4r,\qquad A=5n+6r.$$

The choice of which macro step is a pair does not depend on its
ordering, so the positions of all free choices are fixed. Boundedness
of $h$ gives

$$(4c-2)r-(2-3c)n=O(1),\qquad
A=e_0r+O(1),\qquad e_0=\frac{2+2c}{2-3c}<13<15.$$

The strict bound follows from $3^{41}<2^{65}$; the two drift signs
follow from $3^7>2^{11}$ and $3^3<2^5$. These are exact integer
comparisons, not numerical approximations to logarithms.

Let $T_W(H)$ count shortest block prefixes crossing dyadic mass $H$
whose homogeneous prefix range is at most $W$. For every $W\ge W_0$,
there is a constant $C>0$, independent of $H$, such that

$$T_W(H)\ge C2^{H/e_0}.$$

Stopping inside the last macro loses at most one free choice and
changes mass by at most eleven, proving the bound from the preceding
display. In particular $T_W(H)=O(2^{H/15})$ is false. This limits
an improvement of the specified single-prefix count to a power-15
height bound in this width regime. It does not limit additional
joint arithmetic, exact numerator values, or a separately proved
narrower oscillation condition.

All 512 choices at $n=13$ pass the exact strip test, as do three
choices each at $n=32,64,128,512,1024$. The first rational family is
not uniformly above block minimum eleven: its observed minimum is
about 8.43. No such guard is used or claimed for the counting argument.
