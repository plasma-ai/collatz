---
name: theory/models_computation/recursive_capture/L5848_inverse_run_budget/_proof
desc: "Exact argument and scope for L5848."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5848_inverse_run_budget/_proof

***

Put a=floor(log2(B+1)). For m<=B write m+1=2^t q with q odd.
Then t<=a and q<=2^(a-t+1)-1<=3^(a-t). The maximal o run has
endpoint 3^t q-1<=3^a-1, and its intermediate states do not exceed
that endpoint. Equality is attained at m=2^a-1. This proves the sharp
one-run bound, including B=0 and empty runs.

Reverse an inverse path from x to m<n. The forward path from m has
at most k o runs. Both u and p decrease positive integers; a maximal
o run raises a bound B by at most R(B). Partial o runs have smaller
endpoints. Induction over the runs bounds every vertex by H_k(n).
R is nondecreasing and R(B)>=B, so earlier prefixes share this bound.

For completeness, accept x<n first. Reject x>H_k(n). When k=0 and
x>=n, only P/U moves remain and they strictly increase x, so reject.
Otherwise enumerate every legal P/U move and every V^t with
1<=t<=v3(x+1). Recurse with the same budget on P/U and with budget
k-1 after the V block. For states not yet accepted, x>=n>0, so P and
U strictly increase x; V consumes a unit of budget. The lexicographic
pair (k,H_k(n)-x) is a pair of nonnegative integers and strictly
decreases. A legal path splits at its initial P/U letter or initial
maximal V run, so induction proves completeness. Splitting a V run
more than once can overcharge its budget, never certify too many runs.

An equivalent finite reserve follows each owner m<n only until the
next odd run would exceed the budget. Every even string decreases;
every odd string ends after v2(x+1) steps. This construction does not
assume convergence or label an unknown trajectory terminal.

The bound is an inner bound at fixed k. It supplies no rule forcing
a future state S^i(n) into any such reserve. At original 3, neither5
nor6 has an inverse owner below 3, since the complete smaller-orbit
union is {0,1,2}; the actual spine must continue. On a packet exit
q*9^r-3 the inverse word (UV)^r returns exactly q*8^r-3, which is
equality with the original and is not capture.
