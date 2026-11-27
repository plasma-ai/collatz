---
name: research/spine_potential/late_source_green/packet_envelope/defect_accounting
desc: "Exact signed defect telescoping, pointwise additive finiteness, and the stronger whole-packet repair."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/late_source_green/packet_envelope/defect_accounting

***

Let f=F^4 and a(x) be as in
[[theory/spine_potential/L8948_eligible_packet_retirement/_index|the eligible first-exit construction]].
Set d(x)=a(x)f(x)-f(Tx) and e(x)=max(0,d(x)). Every actual finite
path x_0,...,x_t has the exact boundary identity

```text
lambda_t(x_0)f(x_0)-f(x_t)
 =sum_(i=0)^(t-1)lambda_(t-i-1)(x_(i+1))*d(x_i).        (1)
```

Induction proves (1); f(x_t) is the outgoing boundary and is not
dropped. Replacing d by e defines C_0=0,
C_(i+1)=a(x_i)C_i+e(x_i), which dominates the signed left side.
Let B(y) be the supremum of these positive charges over all finite
actual paths ending at y. Since u<=F<=K and K propagates, the full
maximum closure of F is exactly K. Thus

```text
K(y)^4<=f(y)+B(y).                                    (2)
```

The open additive sufficient estimate is B(y)<=C(y+1)^(4/5). It is
stronger than necessary: positive-part replacement discards cancellations
and can overspend. Its failure would not refute a K-growth bound.

## Pointwise finiteness does not give the required growth

The complete packet-birth tail in L8948 implies sum_(x in D)e(x)/Tx
is finite. Indeed e(x)<r_x and w(z)/z is bounded for positive z.
On a path with distinct vertices, positive carry in every suffix gives

```text
C_t<=y sum_(x in D)e(x)/Tx.
```

If the final endpoint lies on a cycle, each repeated edge's contributions
form a geometric series with that actual positive cycle's coefficient
rho_y<1. Noncycle prefixes use the preceding bound; repeated cycle
contributions add at most the same global sum times y/(1-rho_y).
Thus B(y) is pointwise finite. There is no uniform bound here on
1/(1-rho_y), and even off cycles the available order y is too large
for the proposed order y^(4/5). Birth summability has not paid the
needed later amplification.

The spare birth moment from L8948 gives a sufficient additive repair:
if A(z_x)<=C(z_x+1)^(1/8) for every positive-defect target, then
each nonrepeating path has B/w bounded by the sum of its weighted
births. Repeats would still require the actual full repeated-charge
accounting, rather than silently omitting a cycle. This sufficient
nonrepeating-path estimate is a tested motivation, not a proof of a
global B norm. The full packet maximum avoids both additive accumulation
and that extra cycle bookkeeping.

## Finite first tests and exact repair

The complete comparator on 1<=y<8192 has eleven internal positive
defects. The evidence solves the all-finite-path positive and reflected
signed recurrences in that window, with the 1,2 cycle solved exactly.
All 8191 endpoint positive charges satisfy B_window(y)<=(y+1)^(4/5).
The largest normalized value is about 1.55*10^(-5) at 4616, on a path
starting at 572. Positive-part replacement overspends the signed correction
at 41 endpoints. Paths crossing the window boundary are outside this
finite assertion.

Nine complete control paths, from 13,20,27,31,103,159,303,395,433,
also satisfy the stricter order (y+1)^(12/25). Their cycle edges have
no positive defects, so the full remaining accumulated charge contracts
by 3/4 each cycle. These finite tests do not supply the all-path bound.

The [[theory/spine_potential/L8949_first_defect_packet_identity/_index|whole first-defect identity]]
is the exact repair. Each original stream is paid by f until its first
positive defect, then by the full packet r_x through its entire future.
It is never charged again for a later defect. The finite graph verifies
max(f,packet closure)=f+signed correction at every endpoint, including
the cycle. The general proof holds without restricting the graph.
This changes the sufficient allowance to AMP with exponent 7/20,
while the exact source-specific PACKET norm can be smaller still.
It leaves the unpaid later future after two complete renewals explicit.
