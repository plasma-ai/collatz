---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/atom_scale_controls
desc: |
  The exact atom-scale requirement for a central conditional supplier,
  its complete conditional implication, and positive, negative and
  affine-map controls. Coarse norm estimates alone do not meet it.
tags: []
sources: []
created: 2026-10-21T00:11:47Z
updated: 2026-10-21T00:11:47Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/atom_scale_controls

***

This is Plasma AI's author-recorded scope accounting for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|conditional
flattening sketch]]. No signed closing bound is proved here.

## The required units

Let `N=binom(A,K)`, `D=2^A-3^K>0`, and let `H` count
**all** words whose actual carry is divisible by `D`, including
repetitions. The exact normalization is

\[
 Q=D\frac HN,\qquad Q_c=D\frac{H_c}{N_uN_v},\qquad
 p=\frac{N_uN_v}{N},\qquad pQ_c\le Q\le ApQ_c.        \tag{1}
\]

The last comparison is L889's rotation cover. It does not condition
the independent product law on closure. In the positive deep strip,
the common route proves `N<2^(99A/100)` and `D>=2^(A-1)`.
Hence one surviving word costs

\[
 Q\ge \frac DN>2^{A/100-1}.                            \tag{2}
\]

A usable bound is `Q<=C(A+K)^d 2^(eta A)`, with numerical
constants and `eta<1/100`, on every sufficiently large even cell
in that strip. In probability units it implies

\[
 \frac HN\le2C(A+K)^d2^{-(1-\eta)A}.                  \tag{3}
\]

The threshold in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|repetition
consumer]] makes this strictly smaller than `1/N`, so integrality
gives `H=0`. Repeating any hypothetical nontrivial positive cycle
reaches those even deep cells without changing its starting integer.
Primitive-only counts, discarded repeated words, or a fixed positive
unclassified mass cannot be substituted in (1).

This also rules out a residue-uniform version of the desired estimate
on the very same cells. Every word occupies some residue, so

\[
 \max_r D\Pr(S=r\bmod D)\ge D/N.
\]

For every fixed `C,d,eta<1/100`, this contradicts the proposed
upper bound at sufficiently large admissible cells; for example
`(A,K)=(10n,6n)`, `n>=3`, supplies such a sequence. The sought estimate
must distinguish the actual zero residue. A norm invariant under all
residue translations cannot, by itself, supply that distinction.

## What the conditional full cover would supply

Use the exact folded factors, source shifts, complete cross-pair weights
and notation of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/full_pair_cover|full
pair cover]]. Suppose its qualified source conclusion holds with
`q=2`, `delta=1/400`, `b>=400`, and threshold `ell0`.
Take `w=2^floor(log_2 A)`. If one common choice of all the
source rectangles and translations satisfies its aggregate one-child
inequality with `Gamma_s<=B^delta`, then the structured contribution
obeys

\[
 Q_{\rm structured}\le C_0 A2^{A/200}
       +4w\sum_s e_s\prod_{u>s}g_u,
 \qquad C_0=4\,2^{b/400+1}.                            \tag{4}
\]

This includes the terminal factor `w` and every additive incidence
error. Define the total error charge

\[
 E=4w\sum_s e_s\prod_{u>s}g_u+D F_{\rm flat}+D b_d.   \tag{5}
\]

All generic remainder mass is multiplied by `D`, with no mesh-width
divisor. Completing the cover makes `b_d=0`; it does not erase the
norm-flat part. Suppose, additionally, that the **same** cover obeys

\[
 E\le C_1(A+K)^r2^{\zeta A},\qquad
 C_1\ge0,\quad r\in\mathbb Z_{\ge0},\quad
 0\le\zeta<1/100.                                    \tag{6}
\]

Then (1), (4) and (6) prove the exact consumer input with

\[
 C=C_0+C_1,\quad d=1+\max(1,r),\quad
 \eta=\max(1/200,\zeta),\quad
 A_{\rm start}=\max(32,2b(\ell_0+1)),                 \tag{7}
\]

enlarging `A_start` to any threshold needed in (6). These are
explicit constants in the named premises, not supplied numerical values.
The source theorem gives no arithmetic estimate of the aggregate
one-child incidence, no charge (6), and no usable numerical `b,ell0`
in this reading. These remain open. The direct coarse gains L889 and
L892 concern different, unfolded laws and do not imply either premise.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain|actual
folded estimate L893]] further determines this construction's large
root: for `A>=max(1024,2b(ell0+1))`, every valid source
`epsilon` puts it in the flat branch. Then the structured sum and
unclassified remainder are zero, and (5) is simply `E=D P_(F,G)`.
Equations (4)-(7) remain valid conditional bookkeeping, but their
structured estimate carries no mass in that specialization. A bound
for the whole located root charge, or the exact signed address
projection in the rotation filter, is still owed.

## Literal controls and fences

For an odd integer `d`, write `T_d(x)=(3x+d)/2` for odd `x`
and `T_d(x)=x/2` for even `x`. Composition along a word gives

\[
 2^A T_d^A(x)=3^Kx+dS(w),\qquad Dx=dS(w).              \tag{8}
\]

The second equality is the necessary closing equation. All tests below
also run the literal map, so none treats that equation alone as a
sufficiency assertion for an arbitrary prescribed word.

- For `d=1`, the positive cycle through `1` has word `10`.
  Its repetitions have ratio `K/A=1/2`, outside the required strip,
  although they eventually have `D>=2^(A-1)`. At `(6,3)`, the
  carries `37,74` remain, `H=2`, and `Q=37/10`. The coarse
  envelope and full cover retain both words; neither claims their
  absence. The located terminal singleton control has `f=g=12`
  and conditional `Q=37` at width 8.
- For `d=1`, literal iteration from `-17` gives an 11-step cycle
  of weight 7 with `D=-139` and `S=2363`. For `d=-1`, the
  reflected orbit starts at `17`, has the same binary word and
  satisfies `D*17=-2363`. Even repetitions remain negative in
  conductor, with ratio `7/11>log_3 2`; they never enter the
  consumer's positive strip. Thus the `3x-1` twin is retained,
  not excluded by the proposed implication.
- A change of affine offset need not preserve the closing residue
  test. For `d=5`, the actual positive orbit `1,4,2,1` has
  word `100`, `D=5` and `S=1`. It obeys `D|dS` while
  `D` does not divide `S`. Replacing (8) by the `d=1`
  condition would lose a real cycle. No claim is made for arbitrary
  `3x+d` laws or for invertibility of a changed multiplier `d`.

The centered offset used by the actual supplier is always
`T(w)=2S(w)-3D`, with both child offsets and dilations retained
before reduction. The balanced identity
`T(uv)=3^(K-j)T(u)+2^aT(v)` is checked on these controls,
including the negative-conductor twin. The map `d=-1` reflects
the actual carry and its centered coordinate; the positive-conductor
range, not a claimed sign of every Fourier term, distinguishes the
consumer's domain.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|finite
driver]] checks the positive repetitions for `1<=r<=8`, the
negative and reflected twins for `r=1,2,4,8`, their centered
composition identities, and the `d=5` control. These tests check
the stated fences and exact laws. No source regular extraction or
unproved aggregate estimate is evaluated on them; in particular there
is no evidence that the missing inequality passes a twin test outside
its asserted domain. That test remains an obligation for any proposed
arithmetic proof that broadens its hypotheses.
