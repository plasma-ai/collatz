---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/coupled_carry
desc: |
  Exact coupled-insertion coordinates and integer carry states. On
  isolated-zero sources, termwise nonnegative retained contributions
  fail for all shift sizes. A signed zero-debt transport merely
  relabels a copied suffix; genuinely signed returns remain possible.
tags: []
sources: []
created: 2026-10-21T12:07:34Z
updated: 2026-10-21T12:07:34Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/coupled_carry

These are complete author-recorded algebraic statements and scoped policy
obstructions for the [inverse-join sketch](_index.md). No source-availability
theorem is asserted.

## Chronological endpoint coordinates

The first word letter acts first. For a source prefix `w` of length `N`,
with `O` ones at `a_0<...<a_(O-1)`, define

\[
 C_w=\sum_{j=0}^{O-1}2^{a_j}3^{O-1-j},\qquad
 2^N x_N=3^O n+C_w.                                         \tag{1}
\]

For any binary word `v` of length `M` and count `P`, the **full** test at
this same actual endpoint is

\[
 Z=2^M x_N-C_v,\qquad 3^P\mid Z,\qquad 0<Z<3^P n.            \tag{2}
\]

Then `m=Z/3^P`. If the endpoint equation is integral, reducing it modulo
two forces the first parity of `m`; dividing gives the suffix equation.
Induction proves the entire word actual. The integer shortcut map preserves
the nonpositive integers, so a positive endpoint also forces `m>0`.
This proves positivity for the **integer** candidate, not for a rational
formal predecessor. Formula (2) covers decreased counts and shorter words
without interpreting a negative power as an integer modulus.

For the two-insertion construction put `M=N+h`, `P=O+2`, initially with
`h>=0`. Insert before retained indices `1<=p<q<=O-1`. These are two
distinct actual source zero locations, in distinct gaps: require

\[
 a_p-a_{p-1}\geq2,\qquad a_q-a_{q-1}\geq2.
\]

Choose the source zeros `a_(p-1)+1` and `a_(q-1)+1`; a gap may contain
further zeros. Move every retained
odd time to `b_j=a_j+s_j`, with no uniform bound on the integers `s_j`.
Insert new ones at `c_1,c_2`, in the corresponding gaps between retained
letters. Precisely, all positions are in `[0,M)`, the `b_j` increase, and

\[
 b_{p-1}<c_1<b_p,\qquad b_{q-1}<c_2<b_q.
                                                               \tag{3}
\]

All other positions are zero. This permits adaptive changes of every
intervening even gap, including changes after the second insertion. The
insertion index is tied to the source zero, not necessarily to its unchanged
ordinary time. Requiring `c_i=b_(p_i-1)+1` is an optional stricter policy;
the obstruction below does not need it.

Let `tau_j` be `0,1,2` respectively before `p`, from `p` through `q-1`,
and from `q` onward. Then

\[
 C_v=\sum_j 2^{b_j}3^{O+1-j-\tau_j}
       +2^{c_1}3^{O+1-p}+2^{c_2}3^{O-q}.                    \tag{4}
\]

The two inserted odd indices are `p` and `q+1`. Define

\[
 t=\frac{C_v-2^hC_w}{3^O},\qquad
 m=\frac{2^h n-t}{9}.                                      \tag{5}
\]

For the original word `v`, integrality requires both `t` integral and
`t=2^h n mod 9`. The one original-seed interval is

\[
 (2^h-9)n<t<2^h n.                                         \tag{6}
\]

No source lift is chosen in (5): `n` and `x_N` are fixed. The
[integer-tail construction](integer_tail.md) gives a different actual
word from the first guard alone under its stated gain conditions.

## A complete integer carry recurrence

Set

\[
 \begin{split}
 D_j&=3^{2-\tau_j}2^{b_j}-2^{a_j+h},\\
 B_j&=D_j+3\,2^{c_1}\mathbf1_{j=p-1}
                    +2^{c_2}\mathbf1_{j=q-1}.
 \end{split}                                               \tag{7}
\]

Equation (4) gives exactly

\[
 t=\sum_{j=0}^{O-1}\frac{B_j}{3^{j+1}},\qquad
 R_0=t,\quad R_{j+1}=3R_j-B_j,\quad R_O=0.                 \tag{8}
\]

Thus the first ternary guard is equivalent to an integer initial `R_0`
whose integer recurrence ends at zero. Backwards,
`R_j=sum_(i>=j) B_i/3^(i-j+1)`. These identities retain the insertion
terms and their shifted count indices; dropping either term changes the
guard.

There is an actual-value interpretation when the full original candidate
is integral. Let `u_j=x_(a_j)` and let `y_j` be the candidate value at
time `b_j`. Subtracting the two prefix equations yields

\[
 R_j=2^{a_j+h}u_j-3^{2-\tau_j}2^{b_j}y_j.                  \tag{9}
\]

The state may be negative while both paths remain positive. H2 bounds
source depths, not this signed difference or the alternative values `y_j`.
The full original budget is still `R_0=2^h n-9m`; it is not renewed at
either insertion.

## The termwise-positive policy fails with unbounded shifts

**Scoped proposition.** Suppose `w` starts with one, has no consecutive
zeros, and has two interior zero gaps as in (3). For every `h>=0` and
every admissible choice of all retained and inserted positions, the
conditions

\[
 D_j\geq0\quad\hbox{for all }j
 \quad\hbox{and}\quad 3^O\mid C_v-2^hC_w                 \tag{10}
\]

are incompatible. There is no displacement bound. Neither source
realizability nor a restriction on `n mod 9` is used. End insertions without
a following retained source odd are outside the stated domain.

The attraction of (10) was that it makes `t>=0` automatic, hence supplies
the height condition in the same-time integer-tail construction. The
failure is at the growing ternary guard, before that consumer can fire.

**Proof.** The assumptions make every `B_j` nonnegative. An integral `t`
makes every `R_j` an integer. From phase two onward, `D_j>=0` says
`s_j>=h`. The last source odd is at least `N-2`, so its candidate shift
is at most `h+1`. At that last index, divisibility by three forces the
relative shift to be even; it must be zero. Thus `s_(O-1)=h` and
`R_(O-1)=0`.

Induct backwards to index `q`. With the next shift equal to `h`, order
and the source gap of at most two again give `h<=s_j<=h+1`. The same
modulo-three calculation gives `s_j=h`, `R_j=0`. In particular

\[
 b_q=a_q+h,\qquad R_q=0.                                   \tag{11}
\]

Write `a=a_(q-1)`, so `a_q=a+2`. In phase one, nonnegativity gives
`s_(q-1)>=h-1`; fitting the insertion gives `s_(q-1)<=h`. The only
possibilities for `(s_(q-1),c_2-a)` are

\[
 (h-1,h),\quad(h-1,h+1),\quad(h,h+1).
\]

The numerators `B_(q-1)+R_q`, divided by `2^(a+h-1)`, are respectively
`3,5,8`. Here `a>=1`, since `q>=2`. Only the first is divisible by
three, so the sole surviving state is

\[
 s_{q-1}=h-1,\qquad R_{q-1}=2^{a_{q-1}+h-1}.               \tag{12}
\]

Suppose this state is reached at `j+1` while `p<=j<q-1`. If the source
gap is one, order and nonnegativity force `s_j=h-1`, and (8) gives
`R_j=2^(a_j+h-1)` again. If the gap is two, reduction modulo three gives

\[
 B_j+R_{j+1}\equiv -2^{a_j+h}+2^{a_j+h+1}
                  =2^{a_j+h}\not\equiv0\pmod3,
\]

regardless of the allowed shift. Thus there can be no intervening source
zero. Even if all intervening gaps are one, the first insertion's source
gap is two. At `j=p-1` its retained term is `9*2^(b_j)` and its
insertion term is `3*2^(c_1)`, both zero modulo three. The same displayed
nonzero residue is unavoidable. This contradicts integrality of `R_j`.

**Post-mortem.** Coupling the insertions does not let the earlier one
repair this terminal phase: the first conductor failure occurs before its
position or magnitude can affect it modulo three. Increasing the shift
range cannot reopen (10). A viable gain must allow negative retained
contributions, a different insertion class, or source gaps outside this
isolated-zero case. This proposition does not show that the actual residual
has an isolated-zero tail, and it does not exclude such a residual tail.

## A signed cancellation that does not buy a later source event

There is an apparent way to repair the phase-one residue without bounding
shifts. Keep the terminal phase at `b_j=a_j+h` for `j>=q`, put
`c_2=a_(q-1)+h`, and prescribe

\[
 b_j=a_{j-1}+h\qquad(p\leq j<q).                            \tag{13}
\]

When these positions fit (3), (8) gives `R_j=2^(b_j)` for
`p<=j<q`. Indeed the last insertion cancels `-2^(a_(q-1)+h)`, and
each earlier step has `R_(j+1)=2^(a_j+h)`. At a source gap of two,
the shift in (13) is `h-2`, so a retained contribution is genuinely
negative. This does escape the sign restriction in (10).

But the retained positions in (13), followed by `c_2` and the terminal
positions, are precisely

\[
 a_{p-1}+h,\ a_p+h,\ldots,a_{q-2}+h,
 a_{q-1}+h,\ a_q+h,\ldots.
\]

Thus the candidate suffix starting at `b_p` is the original suffix
starting at `a_(p-1)`, shifted by `h`. Its actual letters do not depend
on which later source zero is called the second insertion. This
zero-debt prescription supplies no new candidate when that label is moved
to a later H2 site. The entire arithmetic obligation is in the earlier
head. This conclusion is an identity, not an inference from a failed scan.

More generally write `R_j=2^(b_j)+E_j` in the phase-one interval.
For `p<=j<q-1`, where no insertion charge is present, this gives

\[
 3E_j=E_{j+1}+2^{b_{j+1}}-2^{a_j+h}.                       \tag{14}
\]

The cancellation (13) sets this new debt to zero. A genuine future-dependent
operation must allow a nonzero excursion, or also change the terminal
phase. The [39-step family](integer_tail.md) does both: with `p=4,q=6`
its state `R_6=-512`, and retained contributions at indices `12` through
`24` are negative. Its shifts reach `-6`, so it is outside the old
`D=2` control as well.

**Post-mortem.** Zero-debt transport was an attempt to solve, rather than
ignore, the intervening ternary guards. It solves them by moving labels
along the same word. Retrying it at larger separation is not a new source
test. The useful successor is the nonzero signed recurrence (8), with
the original height budget consumed by integer-tail extraction. No theorem
here forces such a return from the H2 cone.
