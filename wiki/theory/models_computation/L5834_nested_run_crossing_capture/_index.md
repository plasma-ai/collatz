---
name: theory/models_computation/L5834_nested_run_crossing_capture
desc: "An actual reserve crossing captures an even-parameter packet family meeting every compatible binary cylinder, including two arbitrarily long odd runs."
tags: []
sources: []
id: L5834
statement: |
  Let S(n)=(3n+1)/2 for odd n, 3n/4 for n=0 mod4, and (n-2)/4
  for n=2 mod4. Write its branches o,u,p and its guarded inverses
  P(y)=4y+2, U(y)=4y/3 for 3|y, and V(y)=(2y-1)/3 for y=2 mod3.
  Words act left to right. If r=249 mod1458 and r>=249, n=12*8^r-3
  has the inverse certificate PVPVVUVVVVV directly from n to
  m=(16384n-9795)/19683, with 0<=m<n and S^11(m)=n.
  If r=2302755 mod28697814 and r>=2302755,
  n=12*8^r-3 has the certificate consisting of forward (ou)^5
  followed by inverse PVPPUVVVPPVPUVVVU V^17. Its endpoint is
  m=(268435456n+61238967)/387420489, a nonnegative integer below n,
  and S^34(m)=S^10(n).
  In particular the respective certificates apply when r=2^h-1 and
  h=70 mod486, h>=70, or h=1257892 mod9565938, h>=1257892.
  Each h progression meets every even residue class modulo every power of 2 in arbitrarily large
  positive h. For every s>=1 it contains arbitrarily large h for
  which the literal post-packet word from 12*9^r-3 begins
  op o^(h+2) u o^s. Thus an arbitrarily long first and second odd
  run can coexist with either stated actual capture. The complementary
  positive h and universal original coverage are not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:05:00Z
updated: 2026-10-27T17:05:09Z
---

# theory/models_computation/L5834_nested_run_crossing_capture

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5834_nested_run_crossing_capture/_proof|_proof]]: An exact crossing through a depleted ternary reserve and its intersections with nested binary long-run conditions.

[[theory/models_computation/L5834_nested_run_crossing_capture/evidence/_index|evidence/]]: Literal affine and guard checks, a large integer certificate, exponent CRT, nested odd runs, and control cycles.

***

In both families the first division beyond the reserve is illegal on
the negative shadow and legal on the actual integer. The certificates
therefore retain information that a uniform shadow head cannot supply.
Their 11 and 34 inverse edges are independent of the later run lengths.

This is a complementary mechanism to
[[theory/models_computation/L5833_symbolic_odd_run_capture/_index|the symbolic odd-run compiler]],
whose local tail hypotheses are not automatic. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture argument]]
must preserve both mechanisms and the complete remaining inverse frontier.

## Standing and verification

Author-recorded proof, tier 0. No convergence assumption is used to establish
the local common-future identity. Run:

```sh
uv run --no-sync python wiki/theory/models_computation/L5834_nested_run_crossing_capture/evidence/main.py
```

The exponent-lift tests keep the double-exponential originals symbolic;
the proof supplies their positive integer guards. Actual integer
replays check the base r of each progression.

## Roadmap

The displayed capture and intersection assertions are proved. They do not
provide a terminating selection rule for the complement.
