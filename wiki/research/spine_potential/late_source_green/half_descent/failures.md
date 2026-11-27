---
name: research/spine_potential/late_source_green/half_descent/failures
desc: "Exact comparison failures and the sharp exponent loss of a marginal-tail bootstrap, with the surviving linked-arithmetic repair."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:54:55Z
---

# research/spine_potential/late_source_green/half_descent/failures

***

The [[theory/spine_potential/L8953_half_descent_green_identity/_index|completed half-descent transfer]]
contracts in l1, but its head cost remains open. The following attacks
test proposed ways of closing that gap; none refutes the actual fixed-v
norm.

## Fresh original prices

One might try Qv<=q0 v, or b<=C v, to reduce HEAD to a first-head
bound under the original v. The retained even-spike family refutes
both pointwise comparisons with any fixed C. For odd J let
n=3^J-1=2y. Its half descent is the single even step to y and
v_3(y+1)=0. This one incoming contribution gives

```text
[2^(-1/4)v(2y)/v(y)]^4
  =2^(4J-6)(1+3^(-J))^5 -> infinity.
```

At J=3 this is y=13 and the ratio is 1101463552/14348907>1.
The all-J family, not just the finite ratios, rules out a fixed C.
The finite tests check J=1,3,5,9 exactly. The repair is to retain b
with its source labels and the mass estimate L8953's source-tail estimate, not silently reset
the original v at every descent. That repaired construction survives.

## Marginal mass does not pay an uncontrolled cost

L8953's source-tail estimate is a bound on b, not on b*g. No general integration theorem lets
one multiply it by an uncontrolled g. For example take abstract masses
b(n)=n^(-1-s), add mass 2^(-sk) at each n=2^k, and set
g(2^k)=2^(sk), g(n)=1 elsewhere. These have a strictly positive
summable mass with the stated tail order and an infinite cost. This
is a counterexample to the marginal-tail inference, not a native
Collatz counterexample or a refutation of HEAD.

Using sup g on each band would require a uniform first-excursion cost
bound. No such bound was obtained. Using an average of g would require
a bound on its correlation with b. These are the exact missing inputs;
a complete-residue mean does not supply either one for the fixed sources.

## Full even towers and smooth powers

[[theory/spine_potential/L8954_even_resolvent_domination/_index|Even-tower domination fails for every constant]]:
the new affine center +13 after three actual resets is not paid by the
old center alone. The analytic comparison includes every high even ancestor.
[[theory/spine_potential/L8955_half_descent_power_rows/_index|Every power-profile incoming row ratio is unbounded]]:
arbitrarily many near-neutral block endpoints can share one first-half exit.
Both families are sparse and do not contradict the complete source moments.

## Still-open populations and repeated tail bounds

**Unfinished-head contraction is false.** On the complete original band
[16,32), at ordinary head time 11 the only still-open half-descent heads
are source 27 at state 91 and source 31 at state 103. Both are odd.
Their next steps cannot half-descend, and both weights multiply by
(3/2)^(1/4)>1. Thus the full surviving original-v mass grows by exactly
that factor. The contraction of completed Q columns cannot be applied
to still-open head time steps. This is an exact complete-band control,
not an observation about an isolated chosen source.

**A tail-only iteration loses its usable exponent.** Let an arbitrary
incoming measure a have tail O(N^(-p)), p>kappa, where

```text
kappa=(log_2(3)-1)/4.
```

The worst-case free-window estimate costs n^kappa, while the outgoing
endpoint can have size of order n^d. Using only those two facts gives
an endpoint-tail exponent

```text
p'=(p-kappa)/d.
```

This loss is sharp for the class of measures specified ONLY by such a
tail. Use the actual positive sources n_j=2^j-1 with artificial masses
a(n_j)=2^(-pj). Their h(n_j)=j-1 steps are all odd, remain in their
heads, and give

```text
z_j=2*3^(j-1)-1,
outgoing mass=2^(-pj)(3/2)^((j-1)/4).
```

The resulting endpoint tail has precisely exponent p'. Consequently
no better exponent follows uniformly from the marginal-tail hypothesis
alone. This is a native path family with an artificial incoming measure;
it does NOT assert that the actual b has these masses.

At p=1/4, p'=(2-d)/(4d)<kappa because d^2>2. Hence this norm alone
cannot pay another worst-case free window. The two worst cases also
cannot be freely chained: the actual extremal endpoints satisfy
v_2(z_j+1)=1, so their next all-odd block is short. Losing that linked
endpoint information is precisely the defect of the tail-only estimate.
The checker verifies the exact first-window identities for j=2,...,80.
This identifies an input that a successful continuation must retain;
it is not a proof of an adequate linked bound.

## Repair and exact remaining input

The [[theory/spine_potential/L8956_paid_half_descent_windows/_index|paid-window identity]]
retains all incoming prices and their original thresholds. The remaining
input is the full r(n)-weighted late cost ell(n), not the total outgoing
mass. A viable continuation keeps at least the joint information in
(n,z(n),lambda_h(n),v_2(z(n)+1)); the extremal all-odd family has
v_2(z(n)+1)=1 and cannot be followed by a freely chosen second all-odd
window. This first test identifies a possible saving, not a general bound.
The [[theory/spine_potential/L8959_labelled_second_window_bounds/_index|exact threshold-preserving two-window identity]]
keeps these atoms and pays the original-v second window and the contracted
first-endpoint cohort under b. Its lift to the expanded complete-b cohort
and every later boundary remains open. No fresh-residue average or
replacement of b by a smooth profile is justified.
