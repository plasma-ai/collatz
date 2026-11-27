---
name: theory/models_computation/L7716_joint_radix_windows/_proof
title: "Proof: Joint radix windows on an arithmetic progression"
desc: "Full author argument and its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Proof: Joint radix windows on an arithmetic progression

***

Let X be uniform among integers in [A,A+N) congruent to r modulo m, where
gcd(m,b)=1 and N>=2m. Consider two nonoverlapping base-b windows of length
ell, starting at low positions t and s with s>=t+ell. Write

```text
p=b^(t+ell),  P=b^(s+ell).
```

Their joint law differs in total variation from two independent uniform
ell-digit words by at most each of the following safe bounds:

```text
2mP/N;
8m/b^t + 4P/N;
8mp/b^s + 4P/N + 8mp/N.
```

Here and below a bound greater than one is simply uninformative. These are
not asymptotic assumptions:

* For the first bound, the progression index cycles through every residue
  modulo P. Each residue occurs either floor(R/P) or ceil(R/P) times,
  where R is the number of sampled integers and R>=N/(2m). The two
  windows are a projection of the uniform residue modulo P.
* For the second, partition the interval into cells of length b^t.
  The two windows are constant in each cell. An arithmetic progression's
  count in each cell differs from its length/m by less than two, including
  cut cells. Summing these discrepancies and normalizing costs at most
  8m/b^t. The distribution for a uniform point in the interval differs
  from a full-period distribution by at most 4P/N.
* For the third, partition into cells of length b^s, where the upper
  window is constant. Within each such cell CRT makes the lower window
  uniform, up to at most p residue-count errors. The full cells and two
  cut cells cost at most 8mp/b^s+8mp/N after normalization. The upper
  marginal has the same 4P/N period error; its progression error is
  absorbed in the first term since p>=1.

Consequently, if

```text
N >= b^4 m^3 b^(2ell+3w),
b^(s+ell) <= N b^(-w),
```

the joint error is at most 20 b^(-w). To see the coverage, either
P<=N/(m b^w), or b^t>=m b^w, or neither holds. In the last case

```text
s-t-ell > log_b N - 2 log_b m - 2ell - 2w,
```

so b^s>=mp b^w by the displayed size assumption, and the third bound
applies. No separation by log m is imposed on *every* pair: it is needed
only in this third case. The one-window version follows from the same
counting or by projection. The location A is unrestricted; identifying
these positions with nearly all canonical digits additionally uses A
comparable to N.


The [[research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/_index|finite evidence]] checks all three bounds
separately on 24 exact distributions. The proof above, rather than those
examples, supplies the uniform statement.


## Verification record

Author-recorded argument, tier 0. The full argument on this page has been
checked by its author, with exact finite controls in the linked evidence.
There is no independent examination, Lean proof, or external mathematical
premise. The finite checks do not prove the limiting estimates or the
universal exclusion. The Collatz conjecture remains open.
