---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections
title: "Joint arithmetic corrections and their limits"
desc: "Source-dependent quotient identities, geometric barriers and the exact unpaid unit selector."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:43:23Z
---

# Joint arithmetic corrections and their limits

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/balanced_slack|balanced_slack]]: A sharp rational height bound leaves the compatible-path congruence open.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/_index|evidence/]]: Exact finite reductions, source quotient certificates, full phase bounds and native controls.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/exchange_corrections|exchange_corrections]]: Wronskian increments retain the old divisor but leave arithmetic, placement and final height coupled.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/neutral_insertions|neutral_insertions]]: The unit interval barrier and a native tail certificate separate closure from offset transfer.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/quotient_seeds|quotient_seeds]]: Complete deterministic basins defeat two greedy policies and their unrestricted scheduling repair.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/source_piece_circuits|source_piece_circuits]]: Formal old-divisor identities have exact source-label certificates and an unavoidable height barrier.

***

The target is L526: the only positive ordinary shortcut 3x+1 cycle is
{1,2}. The proposed universal source supplier is equivalent to that
statement by the descent consumer and vacuity, not a weaker keystone.
Every new argument here is author-recorded and unexamined. The general
supplier remains open; the tested repairs below do not supply it.

## Complete argument and standing

1. Suppose a nonterminal unit cycle exists and choose one of least complete
   maximum M. Keep its complete word w, all integer labels x_i,
   Q=2^p, A=3^k, D=Q-A>0, and S_i=D*x_i. Its excess E=2k-p is positive.
   The qualified [[theory/models_computation/L12779_unit_cycle_modulus_above_height/_index|bound M<D]]
   is available with its L9583/L328 power-separation premise.
2. Retain n complete source windings and insert blocks u_s at cuts c_s.
   If block s has data (A_s,S_s,Q_s), put
   H_s=(Q_s-A_s)x_(c_s)-S_s and
   C_s=2^c_s*3^(source ones after c_s)*product_(t<s)Q_t*product_(t>s)A_t.
   The [signed identity](../signed_insertions.md) is
   D_prime*(x_0-y)=N=sum_s C_s H_s, with
   D_prime=Q^n*product Q_s-A^n*product A_s.
   For an integral unit source, full output integrality is D_prime|N.
3. With a copies of K=11 and b copies of J=01, set R=a+b. The output
   type is (np+2R,nk+R+a), with positive excess nE+2a. Choose
   a=tE/2,b=t(p-k),R=tp/2 when these are integers to obtain
   D_prime=Q^(n+t)-A^(n+t)=D*H_(n+t).
   The exact split is D|N and H_(n+t)|(N/D), not two unrelated residues.
4. **[GAP 1]:** construct actual source-dependent positions jointly paying
   D_prime|N, every phase in (0,M), literal parity and source advancement.
   The capped carry graph decodes such outputs but does not prove that one
   exists. The [exchange calculus](exchange_corrections.md),
   [source-piece circuits](source_piece_circuits.md),
   [neutral insertions](neutral_insertions.md) and
   [quotient seeds](quotient_seeds.md) record tested constructions and their
   exact failures. None gives this missing nonemptiness input.
5. If such an output exists, it is an ordinary nonterminal cycle below M.
   [[theory/models_computation/L9606_signed_splice_normal_form/_index|L9606]]
   expresses it using the actual maximum arc, full divisor and every phase
   cap. [[theory/models_computation/L9605_terminal_word_completion/_index|L9605]]
   separately charges the canonical ordinary terminating seed and every
   prefix maximum. The lower complete maximum contradicts the choice of M.
   The least period need not increase or equal the displayed length.
6. The parallel [fixed-divisor zero-fiber route](../zero_fibers.md) would
   instead prove f_(p,k)^(2^p-3^k)(0)<p for D>0,p<2k. A primitive unit
   cycle supplies p zero rotations. **[GAP 2]:** bound the coupled children
   absolutely while retaining the original D. The
   [balanced height and slack formula](balanced_slack.md) proves an order
   estimate, but supplies no full-D congruence estimate on these children.

## Consequence of the tested repairs

[[theory/models_computation/L12778_affine_complement_height_barrier/_index|Complement replacement]]
excludes every positive piece circuit that becomes an identity whenever the
complete source becomes an affine identity. This covers arbitrary
conjugators and choices of cuts in the formal-identity construction, not
merely the finite family that suggested it.

The modulus-specific repair escapes that hypothesis, but
[[theory/models_computation/L12779_unit_cycle_modulus_above_height/_index|M<D and integer interval injectivity]]
exclude all insertions individually neutral at their actual entries.
A successful joint circuit would therefore need non-neutral pieces and
arithmetic valid for the actual unit source beyond a universal affine
identity, as well as full final divisibility and the complete height cap.
This describes the missing input; it is not a construction of one.

The recovered offset-235 periodic tail is an explicit lower native output
with a valid embedding. Its entire family 1(01)^(h-1) has conductor
2^(2h-1)-3^h>=5 for h>=3, so it cannot transmit to unit offset. Neither a
native tail nor its repeated display resolves [GAP 1]. No concrete
unrefuted supplier is furnished by these repairs. This is a failure of
these constructions, not a refutation of L526 or a theorem that all joint
source-specific corrections fail.

## Controls and integrality

The terminal unit cycle, rational unit 19/5 and 5/7, and all four native
3x-1 and 5x+1 cycles remain in the [exact evidence](evidence/_index.md).
Formal affine comparisons use no integrality and therefore only obstruct
a method. The unit modulus theorem uses D|S to remove its finite exceptions
and integer endpoints to exploit an interval shorter than D. The sparse
exchange theorem rotates two full zero words, rather than a difference
congruence. These are explicit uses of one ordinary source.

Native D|dS, rational caps, repeated-target cancellation, separate residue
solutions and small parity-class seeds do not replace full ordinary unit
closure or pay its whole-height cost. All retained numerical assertions and
witnesses are reconstructed from retained mathematical inputs.
