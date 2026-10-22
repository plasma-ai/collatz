---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/phase_interface
desc: |
  Exact joint quotient-remainder and centered phase interfaces for the
  central balanced factor. A coarse norm controls its quotient marginal;
  the literal closing mask needs the compatible binary addresses and
  their signed correlation, which remain open.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/phase_interface

***

This page states precisely what the
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|central
coarse envelope]] preserves and what it does not estimate. Its identities
are author-recorded. No signed contraction is assumed.

For `A=2a`, `j=floor(K/2)`, `alpha=3^(K-j)`, `beta=2^a`,
take independent uniform half-words of weights `j,K-j` and a global
conductor `D=2^A-3^K>0`. For `1<=t<=a`, set `W=2^t` and

\[
 R=\alpha S(u)\bmod W,\qquad
 Z=\left\lfloor\frac{\alpha S(u)}W\right\rfloor
       +2^{a-t}S(v),\qquad J_t(r,z)=\Pr(R=r,Z=z).        \tag{1}
\]

Then `S(uv)=WZ+R` exactly. In particular the central signed quantity
and its exact Fourier form are

\[
 \begin{split}
 Q_c&=D\sum_{r,z}J_t(r,z){\bf1}_{D\mid Wz+r},\\
 &=\sum_{h=0}^{D-1}\sum_{r,z}J_t(r,z)e_D(h(Wz+r)).       \tag{2}
 \end{split}
\]

The norm estimate controls only `m_t(z)=sum_r J_t(r,z)`.
Equation (2) states the missing consumption step: its test function
depends on both coordinates. It is not the zero bin of `m_t` and
does not use a circle of circumference `2^M` in place of `D`.

To keep the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/centered_pairs|literal
centered pair law]], label each entry by the two ordered half profiles,
their final bits when a half has odd length, and the binary orientations.
For `Delta_u=2^a-3^j`, `Delta_v=2^a-3^(K-j)`,

\[
 T(uv)=\alpha T(u)+\beta T(v)=2WZ+2R-3D,
 \qquad D=\alpha\Delta_u+\beta\Delta_v.                \tag{3}
\]

Thus a centered-phase construction uses the exact kernel
`e_D(h(2Wz+2r-3D))`, with the actual ordered centers and increments
in the table. It must evaluate both child phases at the global `D`.
Dropping one local-conductor offset, replacing signs by magnitudes,
or permitting zero orientations changes the object.

## Why conditioning and decorrelation are different operations

At the half-length window `t=a`,
[[theory/g0_cycles/L890_dyadic_carry_address_covariance/_index|L890]]
shows that `r` determines the entire first half. The conditional
quotient law is simply a translate of the right carry law. An
application of a positive convolution inverse theorem after this
conditioning has a singleton first factor; the unconditional norm
gain does not survive as a gain relative to the right factor.

Let `Nu,Nv` be the two half-word counts and
`J0(r,z)=m_a(z)/Nu` on the actual remainder support. L890 proves

\[
 \|J_a-J_0\|_2^2
  =\frac{1-N_v\|m_a\|_2^2}{N_uN_v}.                    \tag{4}
\]

This is the exact energy of the omitted dependence. In particular a
strong marginal gain can coexist with covariance energy almost as
large as the whole joint energy.

For the literal mask `L_D(r,z)=1_(D divides 2^a z+r)`, the
exact split is

\[
 \frac{Q_c}D
 =\frac1{N_u}\sum_z m_a(z)
       \#\{r\in\operatorname{supp}R:D\mid2^az+r\}
    +\langle J_a-J_0,L_D\rangle.                       \tag{5}
\]

When `D>2^a`, the displayed cardinality is at most one. Formula (5)
is a signed covariance interface a phase estimate can consume. A
bound on the absolute covariance energy is not enough; its projection
onto this particular mask has to be estimated with its sign. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/supplier_tests|incompatible-prefix
witness]] has a positive first term and an exactly cancelling second
term. Omitting the latter introduces a spurious closing residue.

At a smaller `t`, conditioning on the low remainder freezes just the
first `t` bits. The unexposed suffix remains a fixed-weight uniform
law, as L890 states. This supplies a family of exact interfaces rather
than a universal assertion of conditional smoothing. Every later
coarsening must retain its own remainder carry or pay the explicit
comparison in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/loss_recurrence|loss
recurrence]].

## Located branching on the common residue partition

There is a second exact interface which keeps common child addresses.
Let

\[
 f=\operatorname{law}(\alpha T(u)\bmod D),\qquad
 g=\operatorname{law}(-\beta T(v)\bmod D),
\]

using representatives `0,...,D-1`. For a partition `P` into integer
intervals define

\[
 Q_c(P)=D\sum_{I\in P}\frac{f(I)g(I)}{|I|}.             \tag{6}
\]

The one-interval partition gives one; the singleton partition gives
`Qc`. If `I` splits into nonempty intervals `I0,I1`, put
`r=|I0|/|I|`. Expanding the two products proves the exact increment

\[
 \Delta Q_c(P)
 =D\sum_{I\in P}
 \frac{[f(I_0)-rf(I)][g(I_0)-rg(I)]}
      {|I|r(1-r)}.                                    \tag{7}
\]

In the full hypergeometric mixture, sum the same expression with its
unchanged `p_j`; the central rotation cover permits using the single
central version and paying `Ap`. Each bracket in (7) uses the same
literal child interval. Separate regular branching profiles which
forget which child is `I0` do not determine the sign.

For the central `(22,13)` fiber, the first split at `floor(D/2)`
has `f(I0)=115/231`, `g(I0)=5/11` and
`r=1299990/2599981`. Formula (7) is positive, equal to
`337963600375/858845447505738`. Thus restricting to the central
fiber does not repair a universal nonpositive-increment assertion.
This is a control on the interface, not a replacement for a signed
aggregate argument.

## What the coarse envelope gives this interface

Here is a direct, fully normalized transfer of the held norm bound
to (6). It also quantifies why that unsigned transfer is insufficient.
Use a coarse window `W=2^t<D` and let every interval of `P` have
size between `wmin` and `wmax<=W`. Write `sminus,splus` for the
minimum and maximum central full carries, given explicitly by

\[
 \begin{split}
 s_-&=\alpha(3^j-2^j)+2^a(3^{K-j}-2^{K-j}),\\
 s_+&=\alpha2^{a-j}(3^j-2^j)
       +2^a2^{a-(K-j)}(3^{K-j}-2^{K-j}).
 \end{split}
\]

Let `Lambda` be the number of integers in the interval

\[
 \left[\frac{2s_--(w_{\max}-1)}D,
       \frac{2s_++(w_{\max}-1)}D\right].                \tag{8}
\]

All wrapping is counted in this integer set. If the two residue
representatives lie in the same `I`, their difference has absolute
value at most `wmax-1` and is congruent to `2S(uv)` modulo `D`.
Hence `|2S-lD|<=wmax-1` for one of these `Lambda` integers `l`.
Each corresponding real `S` interval has length at most `W-1`,
so meets at most two width-`W` bins. Holder's inequality and (4)
of the sketch therefore give

\[
 Q_c(P)\le\frac D{w_{\min}}
       (2\Lambda)^{1/q'}\|m_t\|_q
 \le\frac D{w_{\min}}
       \left(\frac{2\Lambda W}{N_uN_v}\right)^{1/q'}.  \tag{9}
\]

There is also the direct integer-count version

\[
 Q_c(P)\le\frac{D\Lambda w_{\max}}
                    {w_{\min}N_uN_v},                \tag{10}
\]

because each interval in `S` contains at most `wmax` integer carries.
Invalid or empty bands contribute zero. This proves the exact
connection of the analytic bound to the proposed located overlap;
it uses both dilations, the centered sign, common intervals, and the
global conductor.

For a balanced integer partition at a width between `W/2` and `W`,
one has `wmax/wmin<=2`. Nevertheless, whenever `Lambda>=1`, the
right side of (10) is at least `D/(Nu*Nv)`. After the rotation
factor `Ap`, it is at least `A D/binom(A,K)`. In the deep strip
this exceeds `A*2^(A/100-1)`, so this unsigned bound cannot imply
the required eventual estimate with `eta<1/100`. This is a limitation
of the displayed upper envelope, not a lower bound for the actual
overlap (6).

The same numerical issue afflicts (9) when `Nu*Nv>=W`: its right
side is also at least `D/(Nu*Nv)` for `Lambda>=1` and
`wmin<=W`. The central hypotheses and quarter-length window ensure
`Nu*Nv>=W`. A partition with no bands would instead be a genuine
zero certificate; no such universal certificate is supplied here.

The next ingredient must control the signed refinements (7), or a
different located binary-address certificate, rather than take their
absolute values. Norms bound the energies of the two branching
deviations, but their product in (7) retains an open sign correlation.

## Conditional gain with a protected prefix

The whole-half remainder obstruction does not prevent a useful estimate
after a shorter prefix has been exposed.
[[theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_index|L892]]
keeps any prefix `p` of length `t<=floor(A/8)` with its actual
remainder `r` and exact weight `pi_p=Np/Nu`. In its notation
`h=floor(A/16)`, `V=2^h` and

\[
 K_p(e,z)=\Pr(E=e,Z_p=z\mid p),\qquad
 m_p(z)=\sum_e K_p(e,z),\qquad
 S=r+2^t(VZ_p+E).                                    \tag{11}
\]

All `2^t` prefixes are present, and the conditional law before
closure is the product of the uniform suffix and right-half laws.
For every such prefix, L892 supplies

\[
 \|m_p\|_q\le\left(\frac V{N_pN_v}\right)^{1/q'}
 \le(a+1)^{1/q'}2^{-A/(8q')}
       \min(\|\operatorname{law}(X_p)\|_q,
            \|\operatorname{law}(Y_p)\|_q).             \tag{12}
\]

At `A>=128` the relative factor is at most `2^(-A/(16q'))`.
The common dyadic normalization is `2^(M-t-h)`, with
`M=ceil(11A/8)`; both factors and their sum have no wrap.

Two aggregate square-norm bounds follow without discarding addresses:

\[
 \sum_p\pi_p\|m_p\|_2^2\le\frac{2^tV}{N_uN_v},\qquad
 \sum_p\pi_p^2\|m_p\|_2^2\le\frac V{N_uN_v}.           \tag{13}
\]

For the first, substitute `pi_p=Np/Nu` in the first bound of
(12), leaving one equal contribution per prefix. For the second,
use `sum_p Np=Nu`. The second quantity is the squared norm of
the joint coarse law of the literal remainder `r` and the common
quotient coordinate `z`. Thus it retains more information than
a one-dimensional quotient norm.

The exact signed consumption equation is

\[
 Q_c=D\sum_p\pi_p\sum_{e,z}K_p(e,z)
            {\bf1}_{D\mid r+2^t(Vz+e)}.               \tag{14}
\]

For a centered Fourier argument the entry has phase
`e_D(h0*(2r+2^(t+1)*(Vz+e)-3D))` at frequency `h0`, with
the ordered half profiles and binary orientations unchanged. The
residual `E` determines the next `h` actual bits of the suffix.
Equations (12)-(13) do not allow it to be independent of `Zp`.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/supplier_tests|protected-prefix
(40,24) witness]] refutes that replacement at exactly this scale:
the conditional product marginals give one false target mass
`4/(15*Np*Nv)` although its true joint mass is zero.
The attempted full-half conditioning is therefore replaced by
a precise range of partial exposure, rather than by an assertion
that conditional smoothing persists at every depth.

The local recurrence can use (12) while its hypotheses hold, carrying
`p,r,c` and the global conductor in its state. Later exposure can
reach a singleton suffix, and the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/loss_recurrence|whole-tree
accounting]] then applies with local gain one and the exact address.
No uniform terminal signed estimate is supplied. This is the
remaining gap between the explicit conditional gain and (14).

## Composition and open obligation

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/full_pair_cover|translated-grid
alternative]] supplies a conditional full cross-pair cover with both
translation pullbacks, actual conductor folding before padding and a located remainder
charge. At a terminal physical mesh `w`, its normalized overlap
needs an additional factor `w` to bound exact closing incidence.
The preserved singleton pair in `(6,3)` makes that factor sharp.
Polynomial `w` absorbs it in the consumer's polynomial prefactor;
an exponential `w` must spend its exponent. This alternative uses
folded residue laws, so (12) cannot be inserted into it without a
separate transfer theorem.

The replacement has three usable, proved inputs: the central count
cover `Q<=ApQc`, the coarse envelope at quarter-length scale,
and the conditional gain (12) with the aggregate bounds (13).
It supplies exact tables (1), (11), masks (2), (14) and centered data.
A signed argument proving `Qc<=C(A+K)^d2^(eta A)` on the specified
deep strip, `eta<1/100`, would compose with the cover and repetition
consumer. No primitive-word qualification is allowed.

The missing argument is not an unspecified change of phase: it is a
bound on the signed refinements (7), on the signed projection in
(5) together with its explicit first term, or on the residual address
aggregate (14), for these exact tables.
Equations (9)-(10) are the proved coarse input and display the loss
that such an argument must overcome. No desired bound follows from
(4) or from the coarse envelope alone. This page gives a quantitative
interface and tested obstructions to replacements, not a proof of
the remaining signed estimate.
