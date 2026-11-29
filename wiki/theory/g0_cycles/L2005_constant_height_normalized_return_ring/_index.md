---
name: theory/g0_cycles/L2005_constant_height_normalized_return_ring
desc: "A joint-conductor normalization and a complete one-coordinate integrality criterion for constant-height odd-reversal sources."
tags: []
sources: []
id: L2005
statement: |
  Let alpha be a positive integer word of length t and total a, let H>=1,
  and choose an odd number r of reversal positions, with alpha_i>H there.
  Form w=e+f by e_i=f_i=alpha_i at normal positions and
  (e_i,f_i)=(alpha_i+s_i H,alpha_i-s_i H) at reversals, where s starts
  at +1 and flips at each reversal. Assume D=2^a-3^t>0; set M=2^a+3^t,
  B=2^H, C=B^2-1, G=gcd(B+1,D)gcd(B-1,M), F=C/G.
  Let x_i=rho(rotation_i(w))/(DM), with rho(w)=sum_j 3^(len(w)-1-j)
  2^(sum_(k<j)w_k). Orient the paired values as (l_i,sigma_i)=(x_i,x_(i+t))
  for s_i=+1, and interchange them for s_i=-1. Partition alpha cyclically
  into runs starting after one reversal and ending with the next. On run k
  write q_k for its length, A_k for its total, E_k=A_k-H, R_k=rho(run k),
  and c_k=(l_k-sigma_k)/(F 2^E_k) at its start.
  Then G=gcd(C,2^a+B3^t), every c_k is positive with numerator and
  denominator prime to six, and
  2^(A_k+A_(k+1))c_(k+1)=3^(q_(k-1)+q_k)c_(k-1)+G R_k.
  The inverse values are sigma_k=(2^E_k c_k+3^q_(k-1)c_(k-1))/G and
  l_k=(2^(E_k+2H)c_k+3^q_(k-1)c_(k-1))/G.
  Every c_k has exactly the common reduced denominator of all x_i.
  Consequently one integral c_k is equivalent to every x_i being a
  positive ordinary odd integer. For an integral source, F divides every
  paired difference and v_2(l_k-sigma_k)=E_k at each run start.
status: proved
tier: 0
lean: Collatz.L2005.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L2005_constant_height_normalized_return_ring

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_proof|_proof]]: Positive swap coordinates, joint-conductor divisibility, and the exact inverse of the cyclic return ring.

***

The [proof](_proof.md) keeps the sum and difference of the same source.
Its inverse congruences are automatic once a normalized return is integral;
they are not a second unresolved condition.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L2005.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. This is an exact
reformulation of source integrality in this family, not an exclusion of such
sources. It makes no claim that the remaining integrality problem is strictly
weaker than a cycle-exclusion target.

**Evidence.** The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|shared exact evidence]]
checks 500 source identities and 3,999 return rings, including the
forcing-59 control. These finite tests supplement the algebraic proof.

## Roadmap

The stated identities and equivalence are complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|The consuming sketch]]
asks for a forcing-one obstruction to integral return rings at unbounded
reversal count; this claim does not supply it.
