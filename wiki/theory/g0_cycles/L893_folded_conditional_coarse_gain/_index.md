---
name: theory/g0_cycles/L893_folded_conditional_coarse_gain
desc: |
  Explicit coarse norm decay for the actual conductor-folded central
  carry factors, uniform over every nonempty left restriction while the
  right factor stays full. A labelled signed operator bound retains the
  coarse addresses; no closing-residue estimate is asserted.
tags: []
sources: []
id: L893
statement: |
  Let A=2a>=32, 4/7<K/A<log_3(2), D=2^A-3^K>=2^(A-1),
  j=floor(K/2), alpha=3^(K-j), Nv=binom(a,K-j), and
  T(w)=2S(w)-3(2^a-3^weight(w)) for length-a binary words,
  where S(w)=sum_(i:w_i=1) 2^i 3^(sum_(h>i)w_h).
  For any nonempty subset U of length-a weight-j words, put
  f(u)=alpha*T(u) mod D and g(v)=-2^a*T(v) mod D, with residues
  in [0,D). For integers w=2^t>=2 and m>=1 with L0=w*2^m>2D,
  let mu_U be the law of floor(f(u)/w)/2^m and nu the law of
  floor(((-g(v)) mod L0)/w)/2^m, with u uniform on U and v
  uniform on all length-a weight-(K-j) words. Use circle convolution
  and the counting Lq norm. Set J=floor(Smax/D)+1, where
  Smax=2^(A-K)(3^K-2^K). For every finite q>1, q'=q/(q-1),
  max(mu_U*nu)<=2wJ/(|U|Nv), and
  ||mu_U*nu||q/||mu_U||q <=(2wJ/Nv)^(1/q')
  <[6w(a+1)2^(-3A/40)]^(1/q'). If A>=1024 and w<=A,
  this ratio is at most 2^(-A/(20q')). More generally, the
  labelled operator K_theta h(z)=Nv^(-1) sum_(u,v:z(u,v)=z)
  h(u)theta(u,v), with |theta(u,v)|<=1 and
  z(u,v)=(floor(f(u)/w)+floor(((-g(v)) mod L0)/w)) mod 2^m,
  obeys ||K_theta h||q <=(2wJ/Nv)^(1/q')||h||q for every
  complex function h on U, both norms being counting norms.
status: proved
tier: 0
lean: Collatz.L893.claim
depends_on: [L889]
created: 2026-10-21T01:19:07Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L893_folded_conditional_coarse_gain

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L893_folded_conditional_coarse_gain/_proof|_proof]]: Integer preimage counting after the genuine conductor fold gives
a coarse convolution bound and a signed labelled operator norm,
with explicit uniform decay for polynomial terminal widths.

***

**Standing.** Plasma AI's author-recorded argument, tier 0. The proof
is elementary and invokes no external inverse theorem. It bounds the
actual folded coarse convolution, rather than a silently substituted
unfolded law. Its norm estimate does not locate an atom at residue zero.
The declaration named in the `lean:` field, `Collatz.L893.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

**Dependency role.**
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889 supplies
the carry injectivity, support maximum and central right-factor count]]
used in the proof. The arbitrary left restriction can be a singleton;
all right words, including repetitions when the two halves concatenate,
remain present. Arbitrary right restrictions are not covered by the
displayed uniform exponential rate.

The [_proof.md](_proof.md) gives the integer preimage count, the signed
operator estimate and the explicit threshold. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain|source
comparison]] explains why the proposed small-loss inverse-theorem cover
stops at its norm-flat root. This is a failure of that construction to
move its located burden, not a contradiction to the inverse theorem.

The research owner's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|finite
evidence]] tests the folded bins, integer lifts, signed kernels and
threshold inequalities. The infinite statement rests on the proof.

## Roadmap

The stated norm and operator estimates are complete at author standing.
The signed zero-residue projection needed by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|cycle
sketch]] remains open.
