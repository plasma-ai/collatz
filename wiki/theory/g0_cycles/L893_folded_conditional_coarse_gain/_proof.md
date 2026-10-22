---
name: theory/g0_cycles/L893_folded_conditional_coarse_gain/_proof
desc: |
  Integer preimage counting after the genuine conductor fold gives
  a coarse convolution bound and a signed labelled operator norm,
  with explicit uniform decay for polynomial terminal widths.
tags: []
sources: []
created: 2026-10-21T01:19:07Z
updated: 2026-10-21T01:19:07Z
---

# theory/g0_cycles/L893_folded_conditional_coarse_gain/_proof

***

This is Plasma AI's author-recorded proof of
[[theory/g0_cycles/L893_folded_conditional_coarse_gain/_index|L893]].
All residues in the construction are formed at `D` before the padded
circle of length `L0` is introduced.

## Counting one coarse output

For `u` and `v` at the stated weights, concatenation and the centered
identity give

\[
 \alpha T(u)+2^aT(v)=2S(uv)-3D.
\]

Consequently `x=f(u)-g(v)` lies in `(-D,D)` and satisfies
`x=2S(uv) mod D`. The integer carries `S(uv)` are distinct as
the labelled pairs vary, even after restricting `u` to `U`.
For any fixed integer `x`, the possible carries occupy one residue
class modulo the odd integer `D` and lie in `[0,Smax]`. There are
at most `J=floor(Smax/D)+1` such carries and hence at most `J`
labelled pairs giving this `x`.

Write `M=2^m`, `y=(-g(v)) mod L0`, and decompose `f,y` into
quotients and remainders at width `w`. If their quotient sum is
`z mod M`, then

\[
 (f+y)\bmod L_0\in
       [wz,wz+2w-1)\bmod L_0.                         \tag{1}
\]

The interval in (1) contains `2w-1` integers, because the two
remainders sum to a value between zero and `2w-2`. Also
`f+y=x mod L0`. Reduction modulo `L0` is injective on the
integer interval `(-D,D)`, since `L0>2D`. Thus at most `2w-1`,
and in particular at most `2w`, values of `x` can produce one
coarse output `z`. A wrap of (1) does not double this count.

The number of labelled pairs at `z` is therefore at most `2wJ`.
The product law assigns each pair mass `1/(|U|Nv)`, proving

\[
 \max_z(\mu_U*\nu)(z)\le\frac{2wJ}{|U|N_v},\qquad
 \|\mu_U*\nu\|_q\le
       \left(\frac{2wJ}{|U|N_v}\right)^{1/q'}.          \tag{2}
\]

The source laws here use coordinates divided by `M` in `[0,1)`.
They have exactly the probabilities of the integer-grid laws; no
grid-volume factor is inserted. The convolution wraps modulo `M`
by design. This is genuine coarsening whenever `w>=2`.

There are at most `|U|` occupied bins in `mu_U`, so convexity
gives `||mu_U||q>=|U|^(-1/q')`. Dividing (2) proves the first
relative bound. It uses no lower bound on `|U|` and no regularity
or entropy assumption about the left restriction.

## Signed labels remain available

Let `d_z` be the number of pairs mapped to `z`; we just proved
`d_z<=2wJ`. For an arbitrary complex function `h` on `U` and
coefficients of modulus at most one, Holder's inequality on each row
gives

\[
 |K_\theta h(z)|^q\le
 \frac{d_z^{q-1}}{N_v^q}
       \sum_{u,v:z(u,v)=z}|h(u)|^q.
\]

Each left label occurs with exactly `Nv` right labels in the whole
output sum. Summing the last inequality over `z` proves

\[
 \|K_\theta h\|_q^q\le
       (2wJ/N_v)^{q-1}\sum_{u\in U}|h(u)|^q.          \tag{3}
\]

The norm on the right is on original word labels, not on a coarsened
signed law whose cancellations could conceal those labels. Both
dilations, affine offsets, fold indices and remainders may be retained
alongside the kernel. Discarding them is not part of this estimate.

## Uniform constants

The support and central entropy estimates in
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_proof|L889's proof]]
give

\[
 S_{\max}<2^{11A/8},\qquad
 N_v\ge\frac{2^{9A/20}}{a+1}.
\]

Since `D>=2^(A-1)`,

\[
 J<2^{3A/8+1}+1\le3\,2^{3A/8},\qquad
 \frac{2wJ}{N_v}<6w(a+1)2^{-3A/40}.                  \tag{4}
\]

For `A>=1024` and `w<=A`, the polynomial factor in (4) is at
most `2^(A/40)`. Indeed `6A(A/2+1)<=4A^2` for `A>=6`, and
`2+2log_2 A<=A/40` at 1024. The latter difference increases
afterward: using `ln 2>1/2`, its derivative is at least
`1/40-4/A>0`. Substitution in (4) proves the stated decay.

Every singleton left restriction is included. A singleton right factor
would change `Nv` and can remove the gain, so that change is not
licensed. No primitive-word restriction appears anywhere in the proof.

Finally, for the block-aligned grid
`m=b ceil((A+1-t)/b)` used in the source cover, `m<=A+b-t`.
If `A>=2b`, then `m<=3A/2`, and the same relative norm is
at most `2^(-m/(30q'))`. The source comparison uses this additional
range, while the claim's basic estimate allows any padded `m`.
