---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization
desc: |
  Exact signed repetend and carry dictionary, its identification with the
  tape forecast, and a controlled four-class localization experiment.
  Ten thousand disjoint observed excursions per class show no replicated
  low-layer signal. This rejects the tested finite heuristic only.
tags: []
sources: []
created: 2026-10-27T10:28:19Z
updated: 2026-10-27T10:28:19Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/arithmetic|arithmetic]]: Direct affine proof of the signed repetend predictor, exact unread-seed
quotient, full-word realization, layer decomposition, phase maxima and
resonant Fourier coefficient.

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/evidence/_index|evidence/]]: Reproducible exact signed-predictor calibration, phase maxima and
four-class experiment. Retains all 40,000 seeds, exact endpoints,
selection counts and algorithms; recomputes both permutation nulls.

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/repetend_localization/experiment|experiment]]: Deterministic first-exit experiment with 10,000 disjoint observed
excursions per class, exact residue features, conditioned block nulls,
signed correlations, corrected joint information and finite scope.

***

The tested low-layer localization heuristic has no detectable signal. Among
10,000 retained excursions in each of four classes, every pooled correlation
of the next parity with layers 0 through 6, and their joint information,
lies within both prescribed permutation nulls. Individual sampling cells
have isolated fluctuations which do not replicate. The carry bit and its
joint information with the low layers also lie within these nulls.

This is a finite experimental conclusion. It does not exclude every digital
proof, establish independence, or prove that the bias resides in one omitted
coordinate. The full predictor is an exact XOR; information can be present
only in a combination of coordinates. The construction supplies no supported
new infinite-tail exclusion beyond the existing forecast dictionary.

The arithmetic and computation are author-recorded. No independent review,
verification-tier promotion, or proof of a Collatz target is claimed.

## Exact construction

For the shortcut map

\[
 T_a(x)=\frac{a^{w}x+w}{2},\qquad w=x\bmod2,\quad a\in\{3,5\},
\]

let \(K_t\) count odd steps before time \(t\), and let \(\tau_j\) be
the time of the \(j\)-th odd step. Define

\[
 u_j(k)=[2^{-k}]_{a^j},\quad
 S_t=\sum_{j=1}^{K_t}\frac{u_j(t-\tau_j)}{a^j},\quad
 N_t=\lfloor S_t\rfloor,\quad
 E_t=\sum_{j=1}^{K_t}(u_j(t-\tau_j)\bmod2).
\]

Brackets mean the least nonnegative residue. All empty sums are zero.
The exact identities, including negative integers and zero, are

\[
 a^{K_t}\{S_t\}=[x_t]_{a^{K_t}},\qquad
 \left\lfloor\frac{x_t}{a^{K_t}}\right\rfloor
       =\left\lfloor\frac{n}{2^t}\right\rfloor,
\]

\[
 w_t=(N_t+E_t+\lfloor n/2^t\rfloor)\bmod2,\qquad
 N_{t+1}=\left\lfloor\frac{N_t+E_t+w_t}{2}\right\rfloor.
\]

In particular \(p_t=(N_t+E_t)\bmod2\), computed from the strict past,
is exactly the parity of the genuine time-\(t\) iterate of the least
binary cylinder representative. It is the same forecast as the
[[research/spine_potential/g1_tower_kill_l527/leads/tape_bit_dictionary/_index|tape-bit dictionary]],
at every clock, with no further indicator. The
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking dictionary]]
already identifies eventual tracking with finite nonnegative seed support.
The [arithmetic derivation](arithmetic.md) proves the identities directly,
without using these records as premises.

A word is eventually fixed under \(p\) exactly when its whole word is the
parity word of a nonnegative ordinary integer. It is eventually anti-fixed
exactly when its whole word is the parity word of a negative ordinary
integer. For nonnegative \(n\), \(2^t>n\) suffices for the fixed tail;
for negative \(n\), \(2^t\geq |n|\) suffices for the anti-fixed tail.
The positive normalized horizon is exactly the bitlength of \(n\), with
bitlength zero for the zero seed.
Negative seeds need not be anti-fixed earlier: \(n=-5,t=2\) gives
\(x_t=-10,K_t=2\), and \(w_t=p_t=0\). The floor in the carry recursion
is essential on an anti-fixed tail.

## The low layers

Write each residue in base \(a\). Since \(a\) is odd,

\[
 E_t\bmod2=\bigoplus_{i=0}^{K_t-1} L_i(t),\qquad
 L_i(t)=\bigoplus_{j=i+1}^{K_t}g_i(t-\tau_j),\qquad
 g_i(k)=\left\lfloor\frac{[2^{-k}]_{a^{i+1}}}{a^i}\right\rfloor\bmod2.
\]

The lag period is \(2\cdot3^i\) in base 3 and \(4\cdot5^i\) in base 5.
Layer \(i\) omits the first \(i\) odd times. The carry is not a layer.
The experiment computes residues by modular halving, independently of the
current parity, and low layers by a separate exact lag-mask calculation.
Literal modular inverses and rational sums validate that calculation.

The [experiment](experiment.md) gives the deterministic selection, merger
exclusion, nulls, sample counts and results. The effect is tested on ordinary
integer seeds, not on arbitrary word ensembles or rational forcing.

## What remains

For \(a=3\), an eventual fixed word has
\(R_t=3^{K_t}\{S_t\}=x_t\) eventually. The statement

> For every eventual fixed word, \(R_t\) does not tend to infinity

is therefore exactly the positive-integer nondivergence target. This is the
remaining infinite-tail statement, not a strictly weaker next theorem. The
finite localization data give no basis for replacing it by a prohibition on
any of the seven tested low layers.

The sign is indispensable in a drift formulation. The negative cycles at
\(-1,-5,-17\) have respective lengths \(1,3,11\) and odd counts
\(1,2,7\), with \(3^K>2^A\) in all three cases. Thus bounded anti-fixed
tails can have drift tending to positive infinity. For base 5 the growth
threshold is \(\log_5 2<1/2\); a near-balanced output would not exclude
divergence there. The size statement above needs no imported theorem
identifying size divergence with drift divergence.

The
[[research/spine_potential/g1_tower_kill_l527/routes/event_stream_cap/_index|event-stream record]]
shows why a supply-bit argument dies after its integer-seed supply vanishes;
it also retains the sign qualification of its distinct pin normalization.
That obstruction does not forbid every theorem about the live residue or
carry. Likewise, the finite-profile freedom recorded on the tape-bit page
does not construct one finite integer realizing an arbitrary infinite tail.
The present null result adds only a finite test of the proposed localization.

A new attack would have to supply an arithmetic constraint on the infinite
joint carry and layer sequence along one fixed tail. Marginal cancellation
and finite mutual information do not supply it. The experiment gives no
specific such constraint to promote as a new route.

## Evidence

The [entry point](evidence/main.py) regenerates the selected excursions,
compares the retained exact seed tables, recomputes features and both nulls,
and checks the stated finite verdict. It also checks the signed dictionary,
the old-layer maxima through six levels and the Fourier calibration described
in [the arithmetic account](arithmetic.md). Its quick mode has reduced sample
coverage and does not certify the full experimental verdict.
