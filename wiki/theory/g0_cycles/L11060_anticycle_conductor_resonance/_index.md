---
name: theory/g0_cycles/L11060_anticycle_conductor_resonance
desc: "A finite affine-factor criterion and its complete twenty-one-edge spectrum leave one positive conductor resonance for least-source descent."
tags: []
sources: []
id: L11060
statement: |
  Let n,b be positive integers and Q,sigma integers. Set
  C(S)=(3^n*S+Q)/2^b, c=2^b-3^n>0, F(S)=(3*S+sigma)/2,
  L=Q+sigma*c>0, and K be L with all factors 2 and 3 removed,
  retaining every other prime multiplicity. For a nonempty cyclic sequence of blocks
  C composed with F^l_j, l_j>=0, suppose all boundary S are positive
  integers and D=2^a-3^t>0 for its total length t and clock a.
  Set g=gcd(D,K). If a positive word w of length n and clock b satisfies
  g | rho(w)+c, where rho(w)=sum_i 3^(n-1-i)*2^(sum_(j<i)w_j),
  then replacing each block by l_j ones followed by w gives a positive
  ordinary odd unit cycle of period at most t. For the literal template
  of twenty-one edges in evidence/assets/template.json, n=21,b=36,sigma=5,
  Q=560836332719 and K=11*13*53*191*36791. Among divisors g of K,
  such words exist exactly when neither 1004872583 nor 372435293 divides g.
  If the periodic profile q with w_i=alpha_i+q_(i+1)-q_i must satisfy
  0<=q_i<=H_i, they exist exactly when neither 21449153 nor 7027081
  divides g. Consequently a globally least nonfixed primitive ordinary
  positive unit source formed from an odd number J of these reflected
  anticycles and Lf fixed edges must have Lf=4*J+1398020*k for an integer
  k>=1, and J>=2175321. The source in the forcing-251 control is not
  an ordinary unit source. No exclusion of the remaining positive
  resonant stratum or of arbitrary source words is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T02:35:00Z
updated: 2026-10-29T03:58:30Z
---

# theory/g0_cycles/L11060_anticycle_conductor_resonance

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_proof|_proof]]: Ordinary S pays a finite conductor factor; exact target spectra and prime orders isolate the unresolved positive resonance.

[[theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/_index|evidence/]]: Exact target spectra, literal signed paths and prime-order certificates for the twenty-one-edge conductor resonance.

***

The [_proof.md](_proof.md) proves the general conductor criterion, the
complete finite classification for one literal template, and the resulting
necessary resonance. The positive target is ordinary before leastness is
used. The two language suppliers in
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|L11059 provide successful unconditional template factors for comparison]];
they are not premises of this proof.

**Standing.** Author-recorded proof, tier 0, including a complete finite
target calculation. No independent review is claimed. The negative
calculation refutes a universal stationary-factor supplier on rational
full-U templates, including its box-free repair. It does not refute the
ordinary source-to-target implication.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter supplies the least-period descent context]].
The [research sketch](../../../research/g0_cycles/full_u_weighted_selection/target_admission.md)
distinguishes the boxed construction, an admitted box-free target, and the
still open ordinary-specific supplier on arbitrary paths.

## How to verify

Read the proof and run:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/main.py

The [evidence index](evidence/_index.md) describes the complete split-position
search and the exact retained certificates.

## Roadmap

The remaining template-specific case has
$L_f=4J+1398020k$, with $k\ge1$ and odd $J\ge2175321$.
[[theory/g0_cycles/L11062_two_state_half_targets/_index|Two affine state systems supply an ordinary half target for every order whose fixed-edge counts all lie in {4,5,6}]].
Outside that sublanguage the full ordinary S conductor and actual order
still have to supply the target or exclusion.
Visit-dependent corrections and order-dependent mixed forms are outside
the stationary-factor obstruction. There is no decomposition theorem
placing every ordinary source in this or either successful template.
