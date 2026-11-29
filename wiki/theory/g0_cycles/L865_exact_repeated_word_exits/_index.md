---
name: theory/g0_cycles/L865_exact_repeated_word_exits
desc: Exact repetition counts for shortcut parity words, including the zero-coordinate exception, and the residual valuation forced by a change of maximal run type.
tags: []
sources: []
id: L865
statement: |
  For the shortcut map T, let w be a binary word beginning with 1 and
  ending with 0, of length a and with k ones. Write its formal affine map
  as F_w(x)=(p*x+c)/q, where p=3^k, q=2^a, and put d=p-q and
  N_w(x)=d*x+c. For every odd integer x with N_w(x) nonzero, the first
  ar actual parities are w repeated r times and T^(ar)(x) is odd if and
  only if v_2(N_w(x)) >= ar+1. Thus the maximal number of complete copies
  with an odd endpoint is floor((v_2(N_w(x))-1)/a). At its exit y the
  residual valuation v_2(N_w(y)) lies in {1,...,a}, and
  N_w(y)=p^r*N_w(x)/q^r. If N_w(x)=0, x is an actual periodic point
  following w indefinitely. This exception is impossible when x>0 and
  p>q. If x>0, N_w(x) is nonzero and r complete copies with an odd
  endpoint are actual, then 2^(ar+1)<3^a*(x+1). In particular, two
  copies with 2^(2a+1)>=3^a*(x+1) force N_w(x)=0.
  For a maximal run type sigma=(k,e), set
  d_sigma=3^k-2^(k+e), c_sigma=3^k-2^k and
  N_sigma(x)=d_sigma*x+c_sigma. At a switch to a distinct type
  tau=(l,f), let D=d_sigma*c_tau-d_tau*c_sigma. Then
  d_sigma*N_tau(y)=d_tau*N_sigma(y)+D, and
  v_2(N_sigma(y))=v_2(D), where v_2(D)=min(k,l) if k differs
  from l, and v_2(D)=k+min(e,f) otherwise. The switch statement
  assumes finite exact runs and a finite maximal repetition of sigma.
status: proved
tier: 0
lean: Collatz.L865.claim
depends_on: []
created: 2026-10-21T04:42:46Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L865_exact_repeated_word_exits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L865_exact_repeated_word_exits/_proof|_proof]]: Affine-coordinate proof of maximal word repetitions and the exact binary depth at a run-type switch.

[[theory/g0_cycles/L865_exact_repeated_word_exits/evidence/_index|evidence/]]: Exact integer checks of maximal word repetitions, endpoint parity, raw-type determinants and signed cyclic controls.

***

**Conventions.** The shortcut map is $T(x)=x/2$ for even integers and
$T(x)=(3x+1)/2$ for odd integers, on either sign. A type $(k,e)$ means
exactly $k$ consecutive odd steps followed by exactly $e$ consecutive even
steps, with an odd endpoint; both integers are positive. Valuations of zero
are not assigned a finite value. Repetitions count copies of the specified
word, even when that word is itself a power.

**Significance.** This gives an exact accelerator for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|bounded-climb route]].
It identifies the entire maximal repetition, rather than only a sufficient
prefix, and retains the integer quotient through the switch. The switch
depth is a necessary guard; it does not bound the new valuation above.

**Scope.** The zero-coordinate clause is a characterization, not an
exclusion of positive periodic points. In particular, a contracting word
whose fixed point is a positive integer is not removed by this result.
No descent across switches or uniform bound on trajectory length is claimed.

**How to verify.** Read [_proof.md](_proof.md). From the repository root,
run `uv run --no-sync python wiki/theory/g0_cycles/L865_exact_repeated_word_exits/evidence/main.py`.
The executable compares the formulas with literal integer trajectories,
checks the one-bit endpoint boundary, and includes signed and cyclic controls.
Its finite checks supplement the proof; they are not a cycle exclusion.

**Standing.** Proved by Plasma AI at author tier 0. The declaration named in
the `lean:` field, `Collatz.L865.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent review is asserted, so the tier stays as recorded (tier 0).

## Roadmap

The stated accelerator is proved. The open
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/cyclic_returns|cross-switch and whole-word obligations]]
are separate from this claim.
