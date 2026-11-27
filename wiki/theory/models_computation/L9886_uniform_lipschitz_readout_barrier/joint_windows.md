---
name: theory/models_computation/L9886_uniform_lipschitz_readout_barrier/joint_windows
desc: "Elementary counting bounds for two digit windows, including the transition between low, high and separated positions."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9886_uniform_lipschitz_readout_barrier/joint_windows

***

This elementary input is restated from the derivation associated with L7716. Its standing is author-recorded; no independent review is asserted.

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
