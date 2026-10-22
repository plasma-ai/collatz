---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/rotation_band_filter
desc: |
  A literal rotation filter turns the folded coarse closing band into
  the exact zero event after logarithmically many steps. Its signed
  parity recurrence has complete losses. An actual central word survives
  four consecutive steps with probability one, refuting a local half-loss.
tags: []
sources: []
created: 2026-10-21T01:19:07Z
updated: 2026-10-21T01:19:07Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/rotation_band_filter

***

This author-recorded construction by Plasma AI tests an address-sensitive
replacement for the source cover that
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain|stops
at its whole norm-flat root]]. It gives an exact finite filter and a
signed recurrence on the original word labels. It does not establish
a contracting estimate for the closing count.

## Literal residuals under rotation

For a fixed word `W=b_0...b_(A-1)` of weight `K>=1`, let
`D=2^A-3^K>0`. For its rotation `rot_i W`, define `e_i`
to be the unique integer in `[-(D-1)/2,(D-1)/2]` satisfying

\[
 e_i=2S(\operatorname{rot}_iW)\pmod D.
\]

The centered carry has the same residue. The literal rotation identity
from the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
route]] gives

\[
                  2e_{i+1}=3^{b_i}e_i\pmod D.         \tag{1}
\]

Fix an integer `R>=1` with `D>5R`. If `|e_i|<=R`, the next
residual is also in this band if and only if

\[
          e_i\text{ is even},\qquad
                    3^{b_i}|e_i|\le2R.               \tag{2}
\]

When it survives, `e_(i+1)=3^(b_i)e_i/2` as an ordinary
integer. To prove this, for an even residual that integer has
absolute value at most `3R/2<D/2`, so it is the canonical
representative. For an odd residual, every solution of (1) has
least absolute value at least `(D-3R)/2>R`. Thus odd residuals
leave the band; there is no replacement of a binary bit by a
continuous or ternary orientation.

Let `t=ceil(log_2(R+1))`. Any path surviving through `t`
rotations has `2^t|e_0`, since every multiplier by three is odd.
But `|e_0|<=R<2^t`, so `e_0=0`. Conversely zero survives
every rotation. This proves exact zero detection, rather than
an asymptotic avoidance probability.

## Applying the filter to the actual flat charge

Use the central product and source variables `z,r,w,M,L0` from
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain|the
folded joint table]]. Let

\[
 G_0=\{z=0\text{ or }z=M-1\},\qquad R=2w-1,
 \qquad t=\log_2(2w).
\]

Here `w` is dyadic and assume `D>5R`. The original unpadded
difference `f-g` of every pair in `G0` lies in
`[-w,2w-2]`, by the quotient/remainder calculation. It therefore
equals its symmetric conductor residual `e0`. Also every closing
pair belongs to `G0`.

For `0<=i<=t`, define `Gi` by retaining `G0` and all the
conditions `|e_h|<=R` for `1<=h<=i`. Always evaluate these
conditions on the same original pair `u,v` and its word `uv`.
The input law remains the independent product at its original cut.
It is not replaced by a fresh central law after rotation or after
conditioning on survival. Put `P_i=Pr(G_i)`. Then

\[
       P_0=P_{F,G},\qquad
       G_t=\{D\mid S(uv)\},\qquad Q_c=D P_t.          \tag{3}
\]

For the polynomial width in the full cover and `A>=1024`,
all hypotheses above hold and `t<=1+log_2 A`. No singleton
state, repeated word or probability remainder is omitted.

## Signed parity recurrence and complete errors

Define the signed conditional parity mass and the boundary escape mass
on the original product by

\[
 M_i=\mathbb E[\mathbf1_{G_i}(-1)^{e_i}],\qquad
 B_i=\Pr(G_i,\ e_i\text{ even},\ 3^{b_i}|e_i|>2R).
\]

The symbol `M_i` here is a signed mass, unrelated to the source
grid size `M`. Formula (2) proves the exact recurrence

\[
 P_{i+1}=\tfrac12P_i+\tfrac12M_i-B_i,\qquad
 Q_c=\frac D{2^t}
       \left[P_0+\sum_{i=0}^{t-1}2^i(M_i-2B_i)\right]. \tag{4}
\]

It retains the literal parity character of the residual, the initial
binary bits and their ordered products. A phase estimate can consume
these signed `M_i` together with the nonnegative boundary charges;
separate marginal norms do not determine their signs.

The complete conditional error accounting is also explicit. If a
proved estimate on these same survivor sets has

\[
 P_{i+1}\le\gamma_iP_i+\epsilon_i,
                  \qquad\gamma_i,\epsilon_i\ge0,
\]

then

\[
 Q_c\le D P_0\prod_{i=0}^{t-1}\gamma_i
       +D\sum_{i=0}^{t-1}\epsilon_i
                       \prod_{j=i+1}^{t-1}\gamma_j.   \tag{5}
\]

For example, an upper bound `M_i-2B_i<=a_i` in (4) gives
`gamma_i=1/2`, `epsilon_i=a_i/2` whenever `a_i>=0`.
The additive charge has its later product, not just the number of
levels. No such upper bounds with the required final size are proved
here. A negative upper bound may instead be retained directly in
the signed formula (4).

On the actual original labels, the coefficient
`theta_i(u,v)=1_(G_i)(-1)^(e_i)` has modulus at most one.
It can be inserted in L893's signed kernel, and `B_i` is another
labelled mask on that same product. Thus the analytic and phase
objects share their exact addresses. Summing the kernel to get
`M_i`, however, still needs a signed estimate: taking absolute
values in the norm inequality loses (4)'s cancellation. The
construction supplies no quantitative bound of the form required
by the total-count consumer merely by making this interface explicit.

## An actual failure of one-half retention

A tempting local bound is `P_(i+1)<=P_i/2`, suggested by the
even-residual condition in (2). The next bit of a located residual
need not be unbiased, even though the unconditioned factors flatten.
The following exact central product supplies a counterexample.

Take `A=24`, `K=14`, `a=12`, `j=7`, `w=16`,
`D=11994247`, `R=31`, `t=5`, and `L0=2^25`.
There are `N=binom(12,7)^2=627264` original pairs. Exactly one
belongs to `G0`, namely

\[
          u=101010011110,\qquad v=000111110011.
\]

Its literal data are

\[
\begin{split}
 S(u)&=11317,\quad S(v)=20312,\quad S(uv)=9D+8,\\
 f&=992868,\quad g=992852,\quad (z,r)=(0,16),\\
 (e_0,\ldots,e_5)&=(16,24,12,18,9,-5997110).
\end{split}                                                    \tag{6}
\]

The counts of `G0,...,G5` are `(1,1,1,1,1,0)`. Thus four
successive conditional retention probabilities are one, before the
last is zero. All `B_i` vanish; the signed masses are
`M_0=...=M_3=1/N` and `M_4=-1/N`. Equation (4)'s numerator
cancels exactly as

\[
                    1+(1+2+4+8)-16=0.                \tag{7}
\]

This is inside the positive deep-conductor strip. The source
convolution has squared norm ratio
`||mu*nu||2^2/||mu||2^2=53863/27599616`, but its entire
two-bin charge is the one incompatible address `(0,16)`.
Its closing entries in (6) of `folded_root_gain.md` are empty.
The finite grid is a diagnostic and does not invoke the asymptotic
source theorem. This counterexample refutes the unrestricted local
one-half assertion; it does not refute an eventual estimate with
additional hypotheses or a controlled aggregate error.

The witness and the full specified central product are checked from
literal words by the local
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|evidence]].
The general filtering identity is proved above and does not depend
on the finite enumeration.

## Post-mortem and what remains

There is an exact way to group the delayed cancellations. For the original
word let `k_h=sum_(j<h)b_j` and

\[
 c_i=\min_{0\le h\le i}\frac{2^h}{3^{k_h}}.
\]

For every `0<=i<=t`, the survivor predicate is exactly

\[
 G_i=G_0\cap\{2^i\mid e_0,\ |e_0|\le R c_i\}.       \tag{8}
\]

Necessity follows by iterating (2): all surviving residuals are the
ordinary integers `3^(k_h)e0/2^h`, and all stay in the band.
Conversely the divisibility in (8) makes every one of these integers
integral. Its other inequality places every one in the band. They obey
the modular rotation recurrence and are the unique symmetric
representatives there, proving sufficiency. No independent choice of
their binary digits is involved.

Thus a group of stages reads a joint statistic of the actual prefix and
initial residual: a divisibility condition and the maximum of the
prefix growth factors. Grouping (4) by the initial word gives weight
zero to every escaping word and weight `2^t` to every closing word.
This performs the delayed cancellation exactly, but gives no decrease
of the weight on a closing word. The row-capacity norm bound alone
still does not estimate that located survivor set. In particular, (8)
is not a newly easier sufficient hypothesis for the closing count.

Rotation supplies a real discrete filter: nonzero residuals in a
small band have a finite escape time. The attempted contraction
fails because conditioning on a located band can pin their low
binary digits. The witness forces four positive parity masses and
one later negative mass; suppressing the positives is false, while
suppressing the final negative loses its exact cancellation.

The filter therefore replaces the missing atom mask by a short,
fully defined signed parity computation, not by independent fresh
bits. It is an identity and a constructed interface, not yet an
easier sufficient phase hypothesis or a solution of the hard link.
The live next question is whether the joint address operator can
control the aggregate in (4), or a different packet construction
can control the corresponding located charge. A useful estimate
must include every survivor, including repetitions, and pay (5)'s
full errors. No such estimate is supplied here.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/conditioned_syracuse_test|fixed-sum
source test]] examines a different supplier for grouped cancellation.
Its geometric marginal cannot be substituted after fixing the length.
The corresponding
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/renewal_operator|length-generating
operator]] retains that information and the literal zero target, but
its proved contraction remains too weak for the count consumer.
