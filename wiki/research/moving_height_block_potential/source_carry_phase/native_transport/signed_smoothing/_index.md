---
name: research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing
desc: |
  Exact center allocation and terminal cancellation reduce native moment payment to signed weighted norms; uniform arithmetic bounds remain open.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T14:18:50Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing

[[research/moving_height_block_potential/source_carry_phase/native_transport/_index|..]]

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/band_transfer|band_transfer]]: Exact least residues and source-multiplicity transfer preserve native height guards; suffix, small-carry and mixed-window shortcuts fail while uniform signed interval-count bounds remain open.

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|evidence/]]: Re-runnable exact center payments, terminal carry and spectral counterexamples, native band and prefix-transfer tests, and control replay.

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/finite_checks|finite_checks]]: Exact complete-core center and terminal payments, high-cell expansion, and their precise finite scope.

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/spectral_limits|spectral_limits]]: Exact native isotropy and admission failures delimit spectral shortcuts while leaving the actual signed weighted norm open.

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/terminal_potential|terminal_potential]]: A uniform terminal-count region contracts both moment and full-carry potentials; an actual integer word refutes a stronger universal cutoff.

[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/walsh_payment|walsh_payment]]: A precise square-root bound for every actual label's Walsh coefficients would pay the native p reveal debt for all heights at least4200.

***

The exact allocation and terminal reduction are recorded by
[[theory/models_computation/moving_height_blocks/L12657_center_terminal_transport/_index|L12657]].
[[theory/models_computation/moving_height_blocks/L12658_conditional_walsh_payment/_index|L12658 records the conditional character implication]],
[[theory/models_computation/moving_height_blocks/L12659_terminal_carry_count_envelope/_index|L12659 the uniform carried count region]],
[[theory/models_computation/moving_height_blocks/L12660_finite_center_terminal_payments/_index|L12660 the exact finite payments]], and
[[theory/models_computation/moving_height_blocks/L12661_native_isotropic_fourth_moment/_index|L12661 the refuted isotropic shortcut]].
All five have author standing, tier0, at their stated scopes.

## Native fields and purpose

Use the unchanged core, moments, and original-source carries of
[[research/moving_height_block_potential/source_carry_phase/native_transport/_index|the native source-exchange construction]].
The arguments here are author-recorded. They prove allocation and conditional
reductions, not an all-height native moment bound, HIGH, later block
estimates, TAIL, D16, or convergence.

For odd x in [2^h,2^(h+1)), the first raw block ends at y after t odd
operations and A halvings, with A first exceeding h. Let k count ones in
its first h shortcut bits, so k=t or t-1. Put
H=floor(log2(3^t x/2^A)), epsilon=2^-44. The core A_h retains exactly

    100k<99h, (1+epsilon)3^(k+1)>2^(h+1),
    (1+epsilon)3^t>=2^A, H>=h.

After the forced odd step from y, reveal its actual proper bits b_r,
with w_r their first r one-count. Put s=33/64, p=33/32,
q=3^s, v=2^s, lambda=(1+q)/(2v), a=q/(2v-1),
delta=(q-1)/(q+1), and

    M_r=a lambda^(H-r)[3^(t+w_r)/2^(A+r)]^s,
    d_r^p=M_r-M_(r-1)=delta M_(r-1)(2b_r-1).

Freeze at the original's H. Retain 2^AA n=3^T x+CC throughout.
Immediately after the forced bit,
T=t+1, AA=A+1, CC=3C+2^A, R=CC/3^T, Z=2^AA/3^T.
Zero and one transfers are (R,2Z) and (R+Z/3,2Z/3). Define
V=R^(1/32)+6000Z^(1/32), Y_r=M_r V_r and d_r^Y=Y_r-Y_(r-1).
The full affine count T differs from the moment count t+w_r.

The separate allowances are
L_p=2^(h-1)lambda^(2h)/2 and L_Y=18002*2^(h-1)lambda^(2h).
No second-bit law is assumed for these fixed originals.

## Exact center allocation

Let d_i be any finite real signed field. Write p_i=(d_i)_+,
n_i=(-d_i)_+, and let K_ci>=0 have column sums one. Centers need not
carry source mass. Set A_c=sum_i K_ci p_i, B_c=sum_i K_ci n_i.
For A_c B_c>0 send from supplier j to demand i through center c

    f_ijc=p_i K_ci n_j K_cj/max(A_c,B_c),

and otherwise send zero. Its demand row sum through c is
p_i K_ci min(1,B_c/A_c), hence its total row sum is at most p_i.
Similarly each supplier column uses at most n_j. Total flow through c
is min(A_c,B_c). Thus the residual demand is exactly

    R_K=sum_c(Kd)_c^+,       (sum_i d_i)_+<=R_K.     (CT)

For any further column-stochastic P,
sum(PKd)_+<=sum(Kd)_+, since (Pg)_+<=P(g_+) pointwise.
This is simultaneous allocation for unequal capacities, with no donor reused.

The [[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_index|exact source inversion and carry exchange]]
give one original for every length-h word with w_0=1. Zero-extend each
actual d_r to all such words: unadmitted words and depths r>H have zero
capacity. On each full slice with k ones, let K exchange uniformly a one
and a zero among positions1,...,h-1. Its degree is (k-1)(h-k);
on degree-zero slices use the identity. It is symmetric stochastic even
though the admitted subgraph need not be regular.

    CENTER_(mode,m)=sum_r sum_w(K^m d_r^mode)(w)_+

bounds the whole-core positive reveal debt P_mode. Flow partners differ
by at most2m exchanges, so m=2 permits radius four. Formal centers supply
no extra capacity. CENTER_(p,2)<=L_p and CENTER_(Y,2)<=L_Y remain open
uniformly in h.

## Telescope before transport

Each original gives terminal capacities

    g_p=M_H-M_0, g_Y=Y_H-Y_0, G_mode=sum_Ah g_mode.

Finite telescoping yields G_mode=sum_r sum_Ah d_r^mode. The
[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|terminal p-moment inequality]]
and the
[[theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_index|initial full-carry norm]]
give, with c_p=1/[2(1-2^(-1-s))],

    sum F^p<=c_p^-1(I_p+G_p),
    sum F^p<=3^(1/32)c_p^-1(J_0+G_Y).

Here F is the unchanged auxiliary homogeneous terminal payoff of the
native moment construction, I_p=sum M_0 and J_0=sum Y_0.
The first odd operation contributes1/3 to R, which never decreases,
so V>=3^(-1/32) throughout. This gives the carried terminal inequality
from F^p<=c_p^-1 M_H. The
[[research/moving_height_block_potential/source_carry_phase/carry_moments|carried normalization with constant50000]]
supplies its stated55000 height threshold.
Consequently G_p<=L_p implies its p-moment bound and HIGH for h>=4200;
G_Y<=L_Y implies its carried bound and HIGH for h>=55000. The intermediate
height ranges beginning at71 remain unpaid. These are weaker sufficient
inputs than P_p<=L_p or P_Y<=L_Y, and need not imply them.

Apply CT to g, using each original's terminal capacity once. Then

    (G_mode)_+<=TC_(mode,m):=sum_w(K^m g_mode)(w)_+
                   <=CENTER_(mode,m).             (TC)

The last inequality is (sum_r K^m d_r)_+<=sum_r(K^m d_r)_+.
No causal supermartingale is asserted. Times may cancel because the
consumer requires only a terminal sum. None of the paired originals
becomes another's continuation.

## The exact remaining norm

On slice k let N_k=binom(h-1,k-1), D_k=sum g and f_k=g-D_k/N_k.
Cauchy-Schwarz and orthogonality to the constant field give

    TC_(mode,2)
      <=(1/2)sum_k[D_k+sqrt(D_k^2+N_k||K^2 f_k||_2^2)]. (TN)

If D_k<0, its summand is also at most
N_k||K^2 f_k||_2^2/(4|D_k|), by rationalizing the radical.
Positive slice means are an unavoidable floor. A uniform native bound
on (TN) or TC is open for each mode. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/terminal_potential|terminal-count envelope]]
pays one region but supplies no density or covariance theorem. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/spectral_limits|native spectral counterexample]]
rules out replacing this field by an isotropic trace average without proof.

## Verification and controls

The written allocation and telescoping arguments are complete at author
standing. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/finite_checks|finite center checks]]
certify their stated finite payments only. All-height TC, the separate
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/walsh_payment|conditional character input]],
later AW, and pointwise TAIL are distinct open obligations.

Transport and telescoping alone exclude none of the control cycles.
The minus map fails the whole consumer's ordinary convergence base and
has negative carry in place of R>0. The5x+1 initial moment rate exceeds
one. Native controls3x-1 at5,17 and5x+1 at13,17,27 remain unpaid.
Eventual unspecified original boundary descent is equivalent to convergence;
D16 is a stronger sufficient test of unknown necessity.
