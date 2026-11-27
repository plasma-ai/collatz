---
name: theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/_proof
desc: Complete valuation, native terminal word and an elementary exponential comparison prove the original pure-even payment.
tags: []
sources: []
created: 2026-10-28T04:59:08Z
updated: 2026-10-28T04:59:08Z
---

# theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/_proof

The original equation is 3^i w=3(2^e+1). Since i>=2 and w is prime
to 3, e must be odd and positive. For every positive odd e,

```text
v3(2^e+1)=1+v3(e).
```

Here is a direct proof. If d is odd and prime to 3, factor
x^d+1 by x+1. At x=-1 modulo 3 the quotient is d modulo 3,
so it introduces no further factor of 3. For x=-1 modulo 3,
x^2-x+1 has valuation exactly one: writing x=-1+3t gives
x^2-x+1=3(1-3t+3t^2). Each cubing therefore adds one to
v3(x+1). Apply these two facts to e=3^a d, beginning with x=2.
It follows that

```text
i=2+v3(e),       R=2^i(2^e+1)/3^(i-1).
```

The first-even source is x=3*2^e+2. A native EO pair sends
3^a*2^b+2 to 3^(a+1)*2^(b-2)+2 whenever b>=3 is odd:
its first half is odd, so the O is valid. After (e-1)/2 pairs,
one final E yields y=3^((e+1)/2)+1. The companion's E^e is
native and first reaches 1 at this same clock.

For e=1, (R,y)=(4,4) and rho(y)=2. For e=3, (R,y)=(8,10)
and rho(y)=4. The exact substitutions at odd e=5,7,...,25 give
y+1<R; these eleven integer comparisons are included in the evidence.
For all odd e>=27, the displayed formula and 3^v3(e)<=e give

```text
R >= 4(2^e+1)/(3e).
```

The strict inequality

```text
4*2^e > 3e*(3^((e+1)/2)+2)
```

holds at e=27 by integer arithmetic. In passing from e to e+2,
the quantity 4*2^e/(3e) grows by 4e/(e+2)>3, whereas
3^((e+1)/2)+2 grows by less than 3. Induction proves the inequality
for every odd e>=27. Hence R>y+1>=rho(y), completing every case.

For completeness, a strict rho price is a literal payment. Put
n=oddpart(y), n+1=3^a d with 3 not dividing d. Then d is even,
Q=2^a d is a positive even 3-free rank, and the head Q-1 has a
native O^a path to n. The source y reaches n by its even prefix.
Thus their paths have a common future and Q=rho(y)<R. This is an
explicit finite equality, independent of any assumption that the original
source already converges.

The original equation is essential. A later pair x=3z+2 with z a power
of two need not have the displayed relation to the unchanged R. Applying
the price comparison there without that relation would be an unjustified
reset of the induction variable.
