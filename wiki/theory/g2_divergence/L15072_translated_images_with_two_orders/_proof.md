---
name: theory/g2_divergence/L15072_translated_images_with_two_orders/_proof
desc: |
  Use the logarithm of the multiplier for the common
  profile. The origin of the interval cancels from every
  signed combination in both choices of pair order.
tags: []
sources: []
created: 2026-12-25T01:26:07Z
updated: 2026-12-25T01:26:07Z
---

# theory/g2_divergence/L15072_translated_images_with_two_orders/_proof

***

For [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
## The translated family

Use binary logarithms. Count just endpoints, writing
$N(k,m)$ for their maximum and $\alpha$ for the infimum
of their upper exponents. Since
$N(k,m)\le I(k,m)\le(km+1)N(k,m)$, this is the exponent
in the statement. Suppose $\alpha\ge0.906311$.

Use the extraction in L14043, “First crossing of a multiplier.”
It needs only $\alpha>0$. In detail, write
$L_r=3^{J_r}2^{-r}$ and $W_r=T^r x/L_r$.
On an interval realizing the maximum take one start per
distinct endpoint. At the first crossing of
$L_r\le2^{-\nu m}$ for $0<\nu<1$, group starts by $r,J_r$.
For positive integral $H$ and $r\le Hm$ the identity
$$
        W_r=x+\frac13\sum_{i<r,\ T^ix\ {\rm odd}}1/L_i
$$
shows that the image diameter in a group is at most
$2^{(1-\nu)m}+Hm$. This uses $L_r/L_i\le1$ and holds
for both signs. Cover the images by an interval of
$2^{m'}$ consecutive integers with
$m'=\lceil(1-\nu/2)m\rceil$. Choose $k'$ with
$$
  (1-\nu/2)\limsup_l l^{-1}\log N(k',l)<\alpha .
$$
For $k>H+k'$ each group has at most $N(k',m')$ members
since equality after a common suffix persists. These
polynomially many groups have upper exponent below $\alpha$.

At fixed $H,\nu$ take $k$ large and choose arbitrarily large
$m$ realizing the upper exponent up to an arbitrarily small
error. After discarding these groups the linear interpolants
of $(r/m,\log L_r/m)$ stay above $-\nu$ on $[0,H]$.
All have Lipschitz constant one. Take a largest family in one
of finitely many uniform balls of radius $\nu$. Pass to
$H\to\infty,\nu\downarrow0$ sufficiently slowly and use
compactness on each bounded interval. On the resulting
$2^{(\alpha+o(1))m}$ starts
$$
 \log L_r=mF(r/m)+o(m),\qquad W_r=x+O(2^{o(m)})
$$
uniformly on compact time intervals. The second conclusion
follows from the exact sum. Here $F(0)=0,F\ge0$ and
$-v\le F(t+v)-F(t)\le(\log 3-1)v$.

## The inputs at contacts

Apply L14098 §§2–5 to this same profile and family.
We check why the hypotheses used there survive the
translation. Each fixed finite choice of windows admits
common odd counts at all boundaries, losing only $o(m)$
bits. The window increments and rounded symbols of L13886
(M2)–(M5) use only the low residues and the fixed counts.
Parity periods hold on either sign of the integers.
No translation of the parity alphabet is needed for
a correction schedule here.

For (M6) and (M7) take a difference of two paths or a
difference of differences and write $U_i$ for the signed
combination of the sites at $r_i$. Its coefficients sum
to zero. Thus
$$
 X_i=U_i/L_{r_i}=\sum_p\eta_p(x_p-b)+O(2^{o(m)}),
 \qquad |X_i|\le 2^{m+o(m)}.
$$
The interval origin has canceled before clearing any
denominators. Each agreeing residue of width $B_i$ gives
$2^{B_i}\mid U_i$. Hence
$|X_i|_2|X_i|_3\le2^{-r_i-B_i}3^{J_{r_i}}$. Multiplication
by $3^{\max_i J_{r_i}}$ preserves the product over the
three places and gives height $2^{O(m)}$. The real
differences between positions use just the increments.
In a dimension reduction solve for the last participating
coordinate. Keep it, delete its immediate surviving predecessor
$i$ and merge their groups. Write $\iota$ for the first index
of the last participant's group before this merger. In the
notation of L14043, $g(u)=\inf_{w\ge u}F(w)$ and
$u_i=t_i+b_i$. The increase in the normalized logarithm
of the product bound is at most
$$
 t_i+b_i+g(u_i)-(\log_2 3)J_{r_\iota}/m+o(1)\le o(1),
$$
since $t_\iota\ge u_i$ and $F(t_\iota)\ge g(u_i)$.
Here the saved ternary bound is that of $\iota$, even
when several earlier mergers have taken place. These are precisely the bounds used in the separation
and completion arguments.

## Counting on the same family

With one zero for a difference of two members, equality
at that position forces $|x-x'|\le2^{o(m)}$. This suffices
for the multiplicity loss when selecting the projected
family in L14098 §4. In §3 agreement propagates back to
time zero and determines the start itself. The final
residue controls the last increment. In the first matching
of §4 the $\lfloor2m/k\rfloor$ fixed low bits at the
first late start $v$, or the late zeros, complete the
early increments. In the second matching the first rule
bounds the discrepancy at the terminal residue $\mathsf G$
of width $L+2/k$ by $2^{\epsilon m+o(m)}$ without observing
it. The other two rules force $U_{\mathsf G}=0$. This
residue is after the late windows. Its base value costs
one alphabet factor on the left side of the graph, and
the denominator of the matching estimate includes that
alphabet as well. All of these
estimates concern the signed $U_i$. The initial residue
is charged once in the graph count. Thus the two matchings
and the change of order use no other height estimate.

Consequently (3)–(6) and the scalar elimination in §5 of
L14098 apply with this $\alpha$. Under the contradiction
hypothesis they give an upper bound below $0.9063094$,
which contradicts that hypothesis. The unconditional
conclusion is $\alpha<0.906311$.
