---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/located_packets
desc: |
  An exact dyadic embedding of the full-conductor closing correlation,
  and a packet inequality charging flat branches, separated addresses,
  and exceptional overlap. The required arithmetic supplier is open.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/located_packets

***

**Standing.** Author derivation by Plasma AI, tier 0. The inequalities
below are elementary. Their quantitative arithmetic input is not proved.
The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/_index|sketch]]
does not claim the actual-phase estimate or a cycle exclusion.

## Located laws and the dyadic embedding

Use the literal carry

\[
 S(w)=\sum_{i:w_i=1}2^i3^{\sum_{h>i}w_h},\qquad
 T(w)=2S(w)-3(2^{|w|}-3^{|w|_1}).
\]

For `A=a+b`, total weight `K`, and first weight `j`, set

\[
 \begin{split}
 D&=2^A-3^K>0,\\
 \alpha_j&=3^{K-j},\quad \beta=2^a,\\
 \Delta_u&=2^a-3^j,\quad\Delta_v=2^b-3^{K-j},\\
 p_j&=\binom aj\binom b{K-j}/\binom AK.
 \end{split}                                                     \tag{1}
\]

For uniform independent half-words conditional on `j`, let `f_j` and
`g_j` be the probability laws of

\[
 x=\alpha_j(2S(u)-3\Delta_u)\pmod D,\qquad
 y=-\beta(2S(v)-3\Delta_v)\pmod D,                         \tag{2}
\]

represented in `{0,...,D-1}`. These definitions retain both dilations,
the reflection, and both local conductor terms. In particular,

\[
 D=\alpha_j\Delta_u+\beta\Delta_v,\qquad
 T(uv)=\alpha_jT(u)+\beta T(v).                           \tag{3}
\]

Thus `x=y` is precisely the actual zero-residue event, since `D` is
odd and divides `T(uv)` if and only if it divides `S(uv)`.
No translation of either law is allowed without translating this event.

Let `U=2^M` be the least power of two at least `D`. Embed the representatives
in `{0,...,U-1}`, with zero mass on `{D,...,U-1}`. Equality modulo `U`
of these representatives is equality as integers, hence equality modulo
`D`. Equivalently the value at zero of the cyclic convolution of `f_j`
with the reflection of `g_j` on `Z/U Z` is their overlap in (2).
This is an exact embedding **after** reduction modulo `D`; replacing `D`
by `U` in (2) would not be justified. On the commissioned even
positive deep strip, with `A>=2`,
`2^(A-1)<=D<2^A`, the strict inequality `D>2^(A-1)` holds because `D`
is odd, and `M=A`.

Let `P_s` be the common dyadic partition of `{0,...,U-1}` into intervals
of size `n_s=U/2^s`. Define

\[
 Q_s=D\sum_jp_j\sum_{I\in P_s}\frac{f_j(I)g_j(I)}{n_s}.
                                                                  \tag{4}
\]

The endpoints are

\[
 Q_0=D/U\le1,\qquad Q_M=D H(A,K)/\binom AK=1+R_{A,K}.       \tag{5}
\]

All fibers and all words, including repetitions, are counted. Conditional
independence is used before closure only. Formula (4) also applies to a
single fiber, with its weight set to one and its own normalization.

## A packet inequality with an explicit exception charge

Refine from level `s` to `s+t<=M`, with `B=2^t`. For a paired node `(j,I)`
with `f_j(I)g_j(I)>0`, write

\[
 a_c=f_j(I_c)/f_j(I),\qquad b_c=g_j(I_c)/g_j(I),\qquad
 q_{j,I}=D p_j f_j(I)g_j(I)/n_s.                          \tag{6}
\]

Here `I_c`, `0<=c<B`, are the **same located children** for both laws.
The packet contributes exactly

\[
 \sum_c q_{j,I_c}=q_{j,I}\,B\sum_c a_cb_c.                \tag{7}
\]

Fix `1<=L<=B`. Divide the paired nodes into disjoint classes:

- **Separated:** the two child supports are disjoint. Their contribution
  to (7) is zero.
- **Flat:** at least one of the two conditional vectors has every entry
  at most `L/B`, or the quadratic test below holds. Its multiplier in
  (7) is at most `L`.
- **Exceptional:** all remaining paired nodes. Their multiplier is at
  most `B`.

For a direct quadratic alternative define

\[
 v(a)=B\sum_c a_c^2-1,\qquad v(b)=B\sum_c b_c^2-1.
\]

Expanding about the uniform vector and applying Cauchy--Schwarz gives

\[
 B\sum_c a_cb_c
 =1+B\sum_c(a_c-B^{-1})(b_c-B^{-1})
 \le1+\sqrt{v(a)v(b)}.
\]

Thus `v(a)v(b)<=(L-1)^2` is another sufficient flatness test.
This gives a direct conditional `L^2` interface without changing the
sign-sensitive address comparison in the separated class.

The first two classes may be certified by any sufficient tests; taking
separated nodes first makes the classes unambiguous. Let `Z_s` and `E_s`
be the sums of `q_{j,I}` over the separated and exceptional classes.
Then

\[
 \boxed{Q_{s+t}\le L(Q_s-Z_s)+(B-L)E_s.}                 \tag{8}
\]

This follows by summing (7); there is no factor for the number of nodes
or fibers. Unlike an absolute Fourier estimate, the zero contribution
uses the actual reflection and addresses. Unlike a scalar interval
relaxation, each support still consists of genuine binary words.

For example, take `0<=z_s<=1` and `epsilon_s,e_s>=0`. If a separate
arithmetic argument proves

\[
 Z_s\ge z_sQ_s,\qquad E_s\le\epsilon_sQ_s+e_s,
                                                                  \tag{9}
\]

then

\[
 Q_{s+t}\le c_sQ_s+(B-L)e_s,\qquad
 c_s=L(1-z_s)+(B-L)\epsilon_s.                           \tag{10}
\]

For consecutive packets numbered `r=0,...,m-1`, with respective
`B_r,L_r,c_r,e_r`, iteration gives

\[
 Q_{s_m}\le Q_0\prod_{r<m}c_r+
    \sum_{r<m}(B_r-L_r)e_r\prod_{r<k<m}c_k.              \tag{11}
\]

Every exceptional contribution pays the later multipliers. Neither
the number of balanced merges nor the number of exceptional profiles
can replace this weighted sum.

One explicit sufficient input would be a fixed packet size `t`,
`e_s=0`, and `c_s<=2^(t/200)` on every full packet. The final fewer
than `t` levels cost at most `2^t` by (7). On the deep strip this gives

\[
 1+R_{A,K}\le 2^t 2^{A/200},                             \tag{12}
\]

so the repetition consumer could take `C=2^t`, `d=0`, `eta=1/200`.
This numerical example specifies an input, not an arithmetic theorem.
More generally (11), including its additive terms, must fit the
consumer's polynomial times `2^(eta A)` budget with `eta<1/100`.
A per-packet factor `C_0` costs exponent `log2(C_0)/t`; it is not a
single global constant.

## The interface a flattening argument would have to supply

Flatness in (8) concerns the **conditional child vector at a located
node**, through its maximum or its quadratic deviation from uniformity.
An unconditional norm is not this input. A usable output must identify the
valid weights `j`, the full conductor and representatives (2), the
packet scales, and the cells to which its bounds apply. For the
exceptional set `\mathcal E_s`, the elementary estimate

\[
 E_s\le D\left(\sum_{(j,I)\in\mathcal E_s}
                  \frac{p_j f_j(I)^2}{n_s}\right)^{1/2}
          \left(\sum_{(j,I)\in\mathcal E_s}
                  \frac{p_j g_j(I)^2}{n_s}\right)^{1/2}  \tag{13}
\]

is one possible interface to located coarse energy estimates. It is
Cauchy--Schwarz on the indexed nodes. A small exceptional **probability**
alone is not (9) or (13). The normalization `D` and the factor `1/n_s`
cannot be omitted.

The claims-checked, proof-unverified
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|dyadic
inverse theorem]] provides a reason to investigate regular branching
and full-branch alternatives. Its extracted subsets do not cover the
whole law automatically. A decomposition or iteration must retain the
discarded masses and supply (9) or (13) with the required losses.
It must also compare the actual addresses in the structured alternative;
norms and branching numbers alone do not certify separation.

The embedding above allows dyadic bookkeeping without changing the
original modulus. It does not remove the folding map in (2). Any
translations used in extracting subsets must carry their induced target
shift into the address comparison. Distinct translated grids require
their common refinement or a proved incidence bound, with its factor
charged in (11). No source proof step, numerical source constant, or
Theorem 5.1 is used here.

## What the finite tests decide

[[theory/g0_cycles/L897_located_overlap_not_monotone/_index|L897]]
refutes unconditional nonincrease of the conductor-partition version
of (4), including the central even-weight fiber. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/nonlinear_overlap|nonlinear
overlap test]] also gives actual isolated pairs which stay together
through several dyadic scales. On those nodes the packet multiplier
can be `B`, so a zero-exception flat-or-separated assertion is false
at those scales. This does not disprove a bounded global sum in (11),
larger adaptive packets, or a certificate that carries those discrete
addresses until they separate.

The next discriminating question is whether the arithmetic of (2)
forces enough **located separation across packets**, while the
flattening argument bounds the remaining coarse energies. That input
would be stronger and more local than the terminal estimate, and is
independently testable from half-laws before closing words are counted.
It is presently open. Equations (7) or (11) by themselves do not
advance the unconditional phase bound.
