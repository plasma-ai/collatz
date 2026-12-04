---
name: theory/g2_divergence/L4987_pd_chains_without_p5/_proof
title: 'Proof of the ordinary pd-chain counterfamily'
desc: |
  An exact terminal congruence supplies global pd guards while every local P5 endpoint guard fails.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# Proof of the ordinary pd-chain counterfamily

***

Use the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x.
Write z=x+1 and d(x)=v_2(x+1). A point is globally pd when
3d(T^s(x))-2s<=3d(x) for every s>=0.

The composition of r depth-four blocks is

```text
f_4^r(y)=(81^r y+C)/32^r,
C=16(81^r-32^r)/49.
```

The stated residue for y makes the terminal value p congruent to r_m modulo
2^(m+1). Successive reductions of the composed affine congruence give every
intermediate integral block. Its terminal residue has v_2(p)=1. Reading
the inverse affine steps gives v_2(z)=4 at all r preceding block starts.
In particular y>=16. Since 81/32>1 and C>0, all r+1 block starts are
strictly increasing. This proves ordinary positive realization, not just
formal word consistency.

Put k=(3p-2)/2^m. The terminal congruence makes k positive odd.
Since y<2^(J+m+1) and C/2^J<3^K, one has
p<(3^K+1)2^(m+1), and hence k+1<=8*3^K. Consequently

```text
(k+1)^3 <= 2^9*3^(3K) <= 2^(6K+9)=2^(2m+3),
```

using 27<64. Starting at p-1, one odd step and m-1 even steps reach k.
Every intermediate depth is zero. For every s>=0 the elementary bound

```text
T^s(k)+1 <= (3/2)^s(k+1)
```

gives `2^[3d(T^(m+s)(p-1))-2(m+s)] <= 2^3(27/32)^s`.
Thus p-1 is globally pd. This is the tail bound of
[[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|L4954]],
applied with the actual cooling endpoint. Before p every depth is at most
four, so each earlier depth-four start is globally pd as well: after
reaching p its inequality follows by shifting p's certificate backwards.

Inside a depth-four block the depths are 4,3,2,1,0. Starting a prospective
P5 block at its depth-three or depth-two point reaches the next block start,
of depth four, or the final point of depth one. None of these endpoints is
in D. Hence there is no terminal-guarded P5 block in the specified segment.

Every certificate interval from a listed anchor through the terminal cooling
segment contains that segment's first even event. Its multiplicity is r+1.
A claimed source-independent bounded overlap for those intervals is false.
Dividing a charge by multiplicity no longer supplies a fixed positive amount
per checkpoint. Other source-dependent or actual-boundary charges are not
refuted by this family.

The actual prefix cocycle also satisfies

```text
A=(32/81)^r, B=(16/49)(1-A), A*p=y+B.
```

Moreover v_2(49y+16)=5r+1, since 49p+16 has valuation one. Thus y tends
to infinity and ln((y+B)/y)<16/(49y) tends to zero. The changing source
cannot be replaced by one ordinary source over unbounded r.

The finite checks use r=1,2,5,13,34 and independently test the whole finite
pd certificate, rather than checking only the displayed cooling inequality.
The arbitrary-r conclusion is the proof above. The ternary finite-tail
estimate uses 27/32<1; it supplies no quinary exclusion. Positive cycles
remain legitimate because only distinct values, not visit multiplicity,
enter the fixed-source consumer.
