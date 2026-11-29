---
name: theory/g0_cycles/L8670_grouped_literal_descent
desc: "L8670: Common odd grouped forcing, coprime to the reduced denominator, yields a shorter literal integer cycle from the same shared values."
id: L8670
statement: >-
  Let a positive odd integer cycle satisfy m x_i+c=2^e_i x_(i+1),
  with m>=3 odd, c odd, e_i>=1, K vertices, E=sum e_i and
  g=gcd(K,E)>1. Set k=K/g, e=E/g, S_i=sum_(j<i)e_j,
  r_i=ie mod k, h_i=(ie-kS_i-r_i)/k, w_i=2^(-h_i),
  F_r=sum_(r_i=r)w_i and L_r=sum_(r_i=r)w_i x_i.
  If F_r=A 2^v_r for one positive odd A and integers v_r,
  define r=je mod k, r'=(j+1)e mod k,
  b_j=floor((j+1)e/k)-floor(je/k)+v_r'-v_r and y_j=L_r/F_r.
  Then b_j>=1, sum b_j=e, min x<=y_j<=max x and
  m y_j+c=2^b_j y_(j+1). If gcd(A,2^e-m^k)=1, all y_j are
  positive odd integers, so they give a literal recurrent component
  with at most k<K odd vertices and no smaller minimum. In particular
  a minimum-odd-period positive unit countercycle of minimum at least
  five cannot satisfy these common-odd-part and coprimality hypotheses.
status: proved
tier: 0
lean: Collatz.L8670.claim
depends_on: []
created: 2026-10-28T08:32:06Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L8670_grouped_literal_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8670_grouped_literal_descent/_proof|_proof]]: Summing the original matched rows gives positive exponents and a denominator intersection that forces integer weighted averages.

***

The [proof](_proof.md) averages only the original matched rows. The
integer conclusion uses two different denominator restrictions on those
same averages. It does not follow from an integral matching chosen later.

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L8670.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. This is a conditional descent construction. It does not prove universal availability of its hypotheses.
The least-period premise is needed for the stated countercycle exclusion.

## How to verify

Read the exact coefficient and denominator arguments and run the
[[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/_index|grouped-row
and native-control evidence]]. The finite censuses are examples and
scope tests, not the proof for arbitrary lengths.

## Roadmap

The construction is complete. The
[[research/g0_cycles/shared_integer_values/cyclic_algebra/grouped_values|grouped-value
approach]] retains an explicit differing-odd-part profile that cannot be
handled by phasewise dyadic renormalization.
