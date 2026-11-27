---
name: theory/models_computation/relational_induction/L8231_guarded_run_merger/_proof
desc: "Proof of L8231, with exact native guards and its stated scope."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# theory/models_computation/relational_induction/L8231_guarded_run_merger/_proof

***

For an integer Q>0, the first r odd steps of 2^r Q-1 are native and
give 3^r Q-1. Applying this to n and 2n+1 gives

    O^d(n)=3^d q-1,
    O^(d+1)(2n+1)=3^(d+1)q-1.

The hypothesis 3^d q=3 mod4 makes the first right side 2 mod4.
It therefore follows EO to (3^(d+1)q-1)/4. The second right side
is 0 mod4 and follows EE to that same point.

For the donor, put Q=[2^s(2n+1)+1]/3^r. This is a positive integer
by the guard. Starting at h=2^r Q-1, the native O^r prefix gives
2^s(2n+1), followed by s actual even steps to 2n+1.
Also h>=1, and

    h = [2^(r+s+1)/3^r] n + 2^r(2^s+1)/3^r - 1.

The coefficient of n is less than one. The constant is nonpositive,
and in fact negative: 2^s+1<=2^(s+1), so the second positive term
is strictly less than one. Thus h<n.

For example, d=2,s=1,r=4 gives

    n=1296a+1275,    h=1024a+1007,    a>=0.

The full source guard is n=11 mod16 and n=60 mod81. The native
words OOEO and OOOOEOOOEE meet at 2187a+2153, with no physical
descent of n through its four-step word. The induction parameters are
m=(n+1)/2=648a+638 and t=(h+1)/2=512a+504<m.

The ternary guard is substantive. If n=1 mod3 then 2n+1 is divisible
by 3. Every ancestor of that particular companion is a doubling:
its multiples by powers of 2 never allow an odd inverse. At n=7,
the companion merger is still valid at 20, but this donor construction
has no admissible r. The orbit of 7 subsequently descends; the failed
guard is not a convergence counterexample.
