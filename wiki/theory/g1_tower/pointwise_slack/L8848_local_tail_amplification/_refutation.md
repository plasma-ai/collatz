---
name: theory/g1_tower/pointwise_slack/L8848_local_tail_amplification/_refutation
desc: |
  Complete author-recorded argument for L8848.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# theory/g1_tower/pointwise_slack/L8848_local_tail_amplification/_refutation

***

## Exact counterexample

Take M=2419 and

```text
(D,K,C)=(2,2,1),(3,3,7),(3,3,7),(3,3,7).
banks: 2419,5443,18371,62003,209261.
```

Every edge is checked by its integer equation. All listed integers are
prime to six. The nonunit toll obeys the floor because
7^1000<=2^2853. The equal-clock tail calculation gives

```text
2^Q_0=1+4r_1=47935/19683 > 64/27.
```

Here 2-3theta>0, and the proposed right side exponentiates to
2^(3-3theta)=64/27. The strict comparison follows by cross multiplication.
Every prefix also has the original real envelope with c=1, by the
equal-clock tail bound r_0<4/5. Thus loss of that envelope is not the
source of the failure.

## Linear amplification controls and remaining scope

For two equal clocks K with C_0=1 and C_1 a positive unit just below
2^(.951K), the last tail is C_1/3^K. Therefore

```text
Q_0=log2(1+2^K C_1/3^K)=(1.951-log2 3)K+O(1).
```

One explicit choice takes C_1=2^floor(.951K)-1 and decreases it until
it is prime to six; for large K this changes it by a bounded amount.
Every such finite word has an ordinary positive source: writing
E=sum D, N=sum K and
T=sum_i 2^B_i 3^(E-E_(i+1))C_i, choose

```text
M=(2^N-T)3^(-E) modulo 2^(N+1),
```

as its positive residue, adding 2^(N+1) if necessary to avoid a multiple
of three. The final numerator is 2^N modulo 2^(N+1), so the final bank
is odd. At every earlier boundary, the unused terms have valuation
exactly B_j; this forces the prefix bank to be odd as well. The edge
recurrence and C_i prime to three force every next bank to be prime to
three. Positivity follows from the positive source and tolls.

The evidence reconstructs K=30,60,120,240 and a 64-edge strictly
increasing-clock word K=60,...,123 with alternating unit and near-ceiling
tolls. The latter has N=5856 and about 1029.8704 amplification bits.
At each even index its next tail is at least C_(i+1)/3^K_(i+1), giving
Q_i>=(1.951-log2 3)K_i-O(1). Thus this finite family has linear total
amplification even with increasing clocks and c=1. Its CRT sources vary.
It refutes a source-free finite o(N) deduction, not a theorem about one
fixed ordinary infinite source. Such a theorem remains open.

The bound r_(i+1)<(9/5)(2/3)^K_(i+1) supplies the same local inequality
with log2(14/5) in place of 1, since
1+(9/5)2^x<=(14/5)max(1,2^x). Its right side remains linear for
comparable clocks, so that repair does not establish o(N).
