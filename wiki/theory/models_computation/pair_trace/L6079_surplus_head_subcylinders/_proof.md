---
name: theory/models_computation/pair_trace/L6079_surplus_head_subcylinders/_proof
desc: "Proof with full integer guards and the exact scope of the construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6079_surplus_head_subcylinders/_proof

***

Use the first shadow F(x)=(x-15)/4 from
[[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_index|the macro construction]]. Fix s>=2 and U_s,N,O as in the
statement. The next six bits 110110 license positivity and integrality of
this shadow. Let x0=T^N(n0), b0=(x0-15)/4. Every source in the binary
cylinder has

```text
n=n0+2^(N+6)*tau,  b=b0+16*3^O*tau.
```

Since the last original block is 101, x0=2 modulo 3 and b0=2 modulo 3.

## Consume the fixed digits, then expose the surplus

Starting from b modulo 3^O, construct O inverse odd packets. At a nonzero
residue r modulo 3^p, choose e=0 or 1 so that 2^e*r=2 modulo 3.
The next odd predecessor is (2^(e+1)*r-1)/3. If it is zero modulo three
and another digit remains, increase e by two. The predecessor changes to
four times its old value plus one, so it is then nonzero modulo three.
Thus each packet uses at most three inverse even steps, and the recursion
can consume all O digits. It determines a full word v0, count O and length
M, independently of tau. Its predecessor is

```text
2^M*b-C_v0=3^O*y0(tau),
y0(tau)=y00+2^(M+4)*tau.
```

The entire guard forces all parities. At tau=0 its endpoint is positive,
so y00 is positive as well. No denominator is dropped after a packet.

Set Delta=M-N-2 and K=2*max(Delta,0)+4. The coefficient 2^(M+4) is
invertible modulo 3^K. Select

```text
tau=-(y00+1)*(2^(M+4))^(-1) modulo 3^K.
```

Then 3^K divides y0+1, and the additional K inverse odd steps give

```text
a=2^K*(y0+1)/3^K-1,
full head=1^K v0,  full odd count=O+K,
rho=2^Delta*(2/3)^K<1/2.
```

For Delta>=0, rho=(16/81)*(8/9)^Delta. For Delta<0, rho<=16/81.
As y0+1 is a positive multiple of 3^K, a>=2^K-1>0. The exact positive
endpoint guard includes all 3^(O+K), so every incoming parity is licensed.

## Smaller than the same original source

The formal negative comparison from the late-head argument applies as an
identity, without its denominator bound. With beta=-11/2 and the complete
head V, put alpha=(2^|V|*beta-C_V)/3^O(V)<0. Then

```text
a=alpha+rho*(n+4669/729).
```

Every source with the initial three 110 blocks is 507 modulo 512 and at
least 507. Hence a<rho*(n+4669/729)<n. This holds already for the least
nonnegative selected tau and for every larger member of its class.
Since 0<n0<2^(N+6), its least selected source satisfies
n<2^(N+6)*3^K.

If the original endpoint subsequently has an infinite {110,110101} macro
itinerary, the literal shadow has completion ratio 1/4. The incoming clock
then gives L(a)=rho*L(n), retaining the entire original prehistory.
No such infinite integer continuation is asserted for the finite witnesses.

## The retained long witness and its exact scope

The witness data contain the original word, the entire incoming word, the
positive source, donor, endpoint and ternary coordinate. Large integers are
stored in hexadecimal. At s=2500 they have

```text
N=7509, O=5006;
base M=11794, Delta=4283, K=8570;
full M=20364, full P=13576;
source bits=21097, donor bits=20367, endpoint bits=21520.
```

The checker regenerates these integers and replays every actual parity.
It checks 2^20364*b-C_V=3^13576*a and 0<a<n. The comparison alpha
has denominator exactly 3^8576, beyond the r<=6 regime of
[[theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/_index|the count-bounded obstruction]]. The smaller cases s=2,12,25
are retained too.

For a fixed original n, the value of tau is already given. A base head can
use at most k=nu_3(y0(n)+1) consecutive surplus odd steps, and improvement
requires 2^(M-N-2)*(2/3)^k<1. Choosing tau by CRT proves existence
of covered sources, not coverage of this given source. That missing
selection statement is open. The endpoint b is a new shadow source; the
construction is not a head into the original endpoint T^N(n).
