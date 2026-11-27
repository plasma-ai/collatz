---
name: theory/models_computation/recursive_capture/L5854_guarded_run_interchange
desc: "Exact constant-offset interchanges capture unbounded packets and delayed stems, including nested exponent cylinders."
tags: []
sources: []
id: L5854
statement: |
  For the literal S-index map, use chronological o,u,p and inverses
  P(x)=4x+2, U(x)=4x/3 on 3|x, V(x)=(2x-1)/3 on x=2 mod3.
  Use w=x+1 for affine companions and counts a=#o+#u,b=#o+2#u+2#p.
  Let n=q*8^r-3, q,r positive integers, k>=1, and let B,D be finite words
  beginning with u or p. Suppose the packet exit q*9^r-3 has literal
  prefix p o^k B. If D(0)=B(0), d=a_B-a_D, t>=0,
  C(-2)=-3^t*2^(d-t-2), and k+d-t>=0, set h=C o^(k+d-t) D.
  Put da=a_C-t, db=b_C+d-t-2, ell=ceil(da/2).
  When r>=max(1,ell), the inverse of h followed by (UV)^(r-ell) is literal
  and gives (m+3)/(n+3)=2^(db-3ell)*3^(2ell-da); a ratio below one
  certifies capture by a nonnegative integer m<n with the original n unchanged.
  In particular B=p, h=opu o^(k-1)u, k>=1 gives m=(n-3)/2;
  B=uoppu, C=up,D=uoouop,k>=2 gives price 3/8;
  B=upppppu,C=pou,D=ppooupoop,k>=3 gives price 1/8.
  These three rules also pay an earlier literal oouu stem from
  N=(64q*8^r-237)/81 when q*8^r=210 mod243.
  For q=1 and r=2^h*v with v odd the half-price rule applies whenever
  (-1)^h*v=1 mod4. For r=2^h and h=43 mod128 the 3/8 rule applies.
  The retained binary-depth16 catalogue certifies 8859 of 16384 h classes
  for h>=14, leaving 7525 unclassified; it makes no assertion of full coverage.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T05:02:06Z
---

# theory/models_computation/recursive_capture/L5854_guarded_run_interchange

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5854_guarded_run_interchange/_proof|_proof]]: Exact argument and scope for L5854.

[[theory/models_computation/recursive_capture/L5854_guarded_run_interchange/evidence/_index|evidence/]]: Executable author checks for L5854.

***

The [proof](_proof.md) supplies the exact argument. Standing is
author-recorded, tier 0; no independent review or formal verification is claimed.

The literal affine identities preserve one original index. Their symbolic run counters terminate, while occurrence of a suitable suffix remains a separate question.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/_index|recursive construction]] distinguishes this
result from universal capture and outer termination. The
[[theory/models_computation/recursive_capture/L5854_guarded_run_interchange/evidence/_index|executable evidence]] states its exact finite domains.

## Roadmap

The stated result has no remaining author proof gap. The outer capture
construction remains open; this result supplies only the interface stated above.
