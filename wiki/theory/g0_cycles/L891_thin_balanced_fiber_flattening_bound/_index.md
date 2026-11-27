---
name: theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound
desc: |
  An actual nonsingleton balanced fiber in every cell (24n,14n) has
  only 12n atoms in one factor. At an exponential coarse window its
  convolution can gain at most that polynomial factor, refuting a
  uniform exponential gain over all nonsingleton fibers.
tags: []
sources: []
id: L891
statement: |
  For each integer n>=1 take A=24n, K=14n, a=b=12n, j=2n+1,
  alpha=3^(12n-1), W=2^(12n), and M=33n. For independent uniform
  half-words u,v of weights 2n+1,12n-1 define X=floor(alpha*S(u)/W),
  Y=S(v), where S is the literal shortcut carry. Both factors are
  nonsingleton, X is uniform on binom(12n,2n+1) distinct atoms, Y is
  uniform on 12n atoms, and floor(S(uv)/W)=X+Y. After division by
  2^(21n), both factors and their sum lie in [0,1), without wrapping.
  The conductor D=2^(24n)-3^(14n) exceeds 2^(24n-1), and K/A=7/12.
  For every 1<q<infinity, q'=q/(q-1),
  ||law(X+Y)||_q >= (12n)^(-1/q')*||law(X)||_q.
  Hence no fixed epsilon>0 and starting n can make the bound
  ||law(X+Y)||_q <= 2^(-epsilon*21n)*||law(X)||_q hold on this
  entire family, even when 21n is required to be a multiple of any
  prescribed integer block length. For example it fails whenever
  n>=max(16,ceil((4/(21*epsilon*q'))^2)).
status: proved
tier: 0
lean: Collatz.L891.claim
depends_on: []
created: 2026-10-20T23:19:32Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound/_proof|_proof]]: A direct positivity inequality for convolution, together with the
exact coarse normalization of an entropy-thin balanced fiber,
rules out any uniform exponential gain on that family.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0, in
[the proof](_proof.md). The declaration named in the `lean:` field,
`Collatz.L891.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). This refutes the proposed uniform
fiber gain; it does not refute Shmerkin's inverse theorem or a
central-fiber gain.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|conditional
flattening sketch]] replaces this failed uniform premise using the
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|rotation
cover by an entropy-rich central fiber]]. The thin fiber is an actual
positive-mass part of the unconditioned word law. Merely ignoring it
would not be a legitimate total-count argument.

**Source boundary.** The source's exponentially small extraction
threshold can retain a singleton from the polynomial-size right factor.
No contradiction to its structured alternative is available from a
claim that both original factors are nonsingletons. The result here
is elementary and consumes no unverified source proof.

**Evidence.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|exact
finite driver]] checks the first member and the parameter inequalities.
The all-`n` lower bound rests on the proof.

## Roadmap

The counterfamily and its quantitative lower bound are proved at author
standing. A replacement using only the central fiber must still prove
the required phase estimate; this counterfamily makes no claim about it.
