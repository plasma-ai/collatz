---
name: theory/models_computation/L9897_composite_profile_dominance/_proof
desc: "Author proof with exact integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T12:42:04Z
---

# theory/models_computation/L9897_composite_profile_dominance/_proof

***

## Literal data and exact scopes

Use [[theory/models_computation/L9883_local_feature_circulation/_index|L9883's actual terminal state and valuations]]
and [[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893's complete-window histograms and odd-run lift]].
Let N^w_h(z) be the vector of complete width-w windows at top height h
in the binary words of z,floor(z/3),floor(z/9),...; absent coordinates
are zero. Let H be binary length, and let

```text
Lambda0=(q,v2(z),v2(z+1),v2(z+10)),
Lambda1=(Lambda0,v2(z+2),v3(z+1),z mod 3).
```

For odd u and k>=1, the source x=2^(k+1)u-2 reaches 3^k u-1 after
one halving and k odd steps. Optional further halvings are explicitly
replayed. Every interior is a positive unit above the halt.

| Input asset | Heights | Steps | Matched datum | Count widths | Gram widths, powers | Width-one bands |
|---|---|---|---|---|---|---|
| w_minimal.json | 183 -> 275 | 159 | Lambda0 | 1,2 | 1,2; p=0,1,2 | none beyond length one |
| w_strong.json | 1171 -> 1831 | 1131 | Lambda0 | 1,2,3 | 1,2,3; p=0,1,2 | lengths 1..6; p=0,1 |
| w_lookahead.json | 2246 -> 2889 | 1104 | Lambda1 | 1,2 | 1,2; p=0,1,2 | lengths 1..6; p=0,1 |
| w_deep.json | 1939 -> 2463 | 902 | Lambda1 and z mod 2^1000 | 1,2 | 1,2; p=0,1,2 | lengths 1..3; p=0,1 |

Each asset retains u,k and every required halving. The exact checker
reconstructs the integers, not just a reported feature vector. The strong
row additionally certifies all signed peaks at widths one and two,
p=0,1. No other row inherits that hull assertion.

There are two nested witnesses. Put r=2^(k+1)u-2,
x=(4r-2)/3 and y=(3^k u-1)/2^(s-1), using the retained u values.
The checker verifies integral unit x, the two-step entry x->r and the
following k+s steps, including all parity guards. Both have k=1000,
matched Lambda1 and residue modulo 2^1200, and matched current-run data
(k_current,s_current,v2(Delta_current))=(1,1,2). For a current run
n=2^(k_current+1)u_current-2 and s_current=v2(3^k_current u_current-1),
the displacement is Delta_current=(3^k_current-2^(k_current+s_current))
u_current+2^s_current-1. It is nonzero at these endpoints; the
[[theory/models_computation/L9902_returned_budget_data/_index|run-data result]]
explains its repeated-run transport separately.

The s=2 witness has heights 2243->2825 and 1004 steps; s=5 has
2245->2825 and 1007 steps. Both dominate complete counts at widths one
and two. For s=5, every Gram of a band of length 1,2,3 at window width
1,2,3, with p=0,1, has target-minus-source PSD. The s=2 asset records
both successful and failed band tests; only its true entries are covered.
No signed-peak hull is asserted for either nested witness.

## The certificates imply the obstruction

The Gram at power p is sum_(h>=2) h^p N_h N_h^T. Band Grams use the
concatenated consecutive height rows. Exact rational symmetric elimination
checks that each stated target-minus-source Gram is PSD. Thus every PSD
quadratic form on that vector has nondecreasing energy.

For a signed peak Z_(v,p)=max_(h>=2) h^p(v.N_h)^2, the strong asset
supplies, at every nonzero source row, a decomposition

```text
N_h(x)=sum_j lambda_j sigma_j rho_j N_(h_j)(y),
lambda_j>=0, sum_j lambda_j<=1, sigma_j in {-1,1},
rho_j=1 if p=0; rho_j^2 h<=h_j if p=1.
```

The triangle inequality bounds the absolute linear functional at x by
the target maximum; multiplying by sqrt(h) for p=1 and then squaring
proves Z_(v,p)(x)<=Z_(v,p)(y) for every real v. The checker verifies
every rational coefficient and row identity. It makes no numerical
optimization assumption.

Now fix one witness and one function Phi of its certified coordinates,
nondecreasing in each, with arbitrary dependence on its matched local
datum. All coordinates and H increase weakly, and the local datum is
equal. Consequently Phi(x)<=Phi(y). Strict descent on the actual
nonempty path would give Phi(x)>Phi(y), a contradiction. For a fixed
finite lexicographic tuple, every endpoint coordinate increases weakly,
so the same contradiction holds. The odd-run lift agrees with its raw
function at these even endpoints, so it is covered as well.

## Limits that cannot be removed from the theorem

A finite correction depending arbitrarily on H may be nonzero at a
source height. The witness then need not obstruct it. The result covers
corrections vanishing at both endpoints, for example support strictly
below the chosen source height. The four retained count-dominance links
with heights 1171->1816->2840->4463->7035 extend the finite examples;
they are separate literal paths, not one orbit and not an infinite
cofinal-witness theorem. Uniform witnesses above every prescribed cutoff
remain unproved.

The weighted square proof does not apply to max_h h Psi(v.N_h) for
arbitrary even convex Psi. It controls Psi(sqrt(h)*v.N_h), and p=0
controls ordinary even convex Psi. For the distinction, take the source
(h,N)=(100,(5,0)) and targets (2,(5,0)), (100,(5,5)), (200,(4,0)).
The p=0 and p=1 symmetric hulls and p=0,1,2 Gram dominance hold, but
v=(1,-1), Psi(t)=t^4 gives 62500 at the source and target maximum
51200. This is an abstract counterexample to the inference, not a
claimed literal-triangle witness.

All conclusions use the same integer pair for every consumed coordinate.
They do not combine the strong witness's hull with the deep witness's
residue. A depth-1000 match does not prove that every rank needs more
than H parity bits: the first H parities already determine a height-H
integer. Growing-profile nonlinear functions are not automatically within
fixed finite-DFA count obstructions. The four control cycles remain
obstructions to strict descent for any total proposed rank.
