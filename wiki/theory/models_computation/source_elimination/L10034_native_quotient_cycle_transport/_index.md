---
name: theory/models_computation/source_elimination/L10034_native_quotient_cycle_transport
desc: "Actual quotient donors transported through the binary drain."
tags: []
sources: []
id: "L10034"
statement: "For an L5511 original n=2^M/3^23+c, M=N+36 and c=(17*2^30-5*3^23)/3^23, let k>=1,u>=0,v be integers, r=2^u*n mod3^k, m=(2^u*n-r)/3^k+v>0, and z=(2^u*c-r)/3^k+v. If the native rational center z reaches an integer cycle at clock s0<=M+u, with b0 odd letters, cycle length ell, cycle odd count o, and M+u-s0=ell*l+h, 0<=h<ell, then T^(M+u)(m)=3^B+z_h, where z_h is the cycle value h steps after entry and B=b0+l*o+the odd count of the first h cycle positions-k-23, provided B>=0. For the cycle -5,-7,-10 put sigma(-5)=1,sigma(-7)=2,sigma(-10)=3. Its relative defect E=3b0-2s0-sigma(z_s0)-(3k-2u)=3d+e, 0<=e<3, gives the terminal 3^(A+d)-c_e with (c_0,c_1,c_2)=(10,7,5). Canonical normalization retains price Q=(m/2^q+1)*(2/3)^a, q=v2(m), a=v3(m/2^q+1), and changes a raw donor clock s>=q to s-q+a. If 0<m<n then Q<R=n+1."
status: "proved"
tier: 0
depends_on: ["L5511"]
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:49:27Z
---

# theory/models_computation/source_elimination/L10034_native_quotient_cycle_transport

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10034_native_quotient_cycle_transport/_proof|_proof]]: Actual quotient donors transported through the binary drain.

***

For an L5511 original n=2^M/3^23+c, M=N+36 and c=(17*2^30-5*3^23)/3^23, let k>=1,u>=0,v be integers, r=2^u*n mod3^k, m=(2^u*n-r)/3^k+v>0, and z=(2^u*c-r)/3^k+v. If the native rational center z reaches an integer cycle at clock s0<=M+u, with b0 odd letters, cycle length ell, cycle odd count o, and M+u-s0=ell*l+h, 0<=h<ell, then T^(M+u)(m)=3^B+z_h, where z_h is the cycle value h steps after entry and B=b0+l*o+the odd count of the first h cycle positions-k-23, provided B>=0. For the cycle -5,-7,-10 put sigma(-5)=1,sigma(-7)=2,sigma(-10)=3. Its relative defect E=3b0-2s0-sigma(z_s0)-(3k-2u)=3d+e, 0<=e<3, gives the terminal 3^(A+d)-c_e with (c_0,c_1,c_2)=(10,7,5). Canonical normalization retains price Q=(m/2^q+1)*(2/3)^a, q=v2(m), a=v3(m/2^q+1), and changes a raw donor clock s>=q to s-q+a. If 0<m<n then Q<R=n+1.

The [_proof](_proof.md) gives the argument. Standing is author-recorded, tier 0; no independent verification or kernel construction is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the positive original family and its native terminal entrance]].

**Research use.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/_index|Native transfer and selection]] explains how this result changes the local selector and what remains open.

## How to verify

Read the proof and run the shared exact checks from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/main.py
```

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/_index|The evidence contract]] distinguishes complete finite reductions and retained witness checks from the universal prose arguments.

## Roadmap

The stated local result is closed at author scope. Universal original-price payment remains open in the linked research sketch.
