---
name: theory/models_computation/relational_induction/L8278_progression_power_boundary/_proof
desc: "An original-conditioned valuation bound reduces the power terminal to a uniform inequality and three exceptions."
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# theory/models_computation/relational_induction/L8278_progression_power_boundary/_proof

The three source prefixes, in the statement's order, are
OOOOOEOO, OOOOEOOO and OOOEOOOO. Each has affine data
(2187,9c+2048,256), is native on n=256Q+a, and reaches 9m+8.
Here m=243Q+b_a with b_a=151,227,98 respectively, so 0<m<n.

Both m and 9m+8 have exactly r=v2(m+1) initial odd letters.
They reach M and 9M+8, where M=3^r w-1 is positive even.
Advance both by EE when M=0 modulo 4, and by EO when M=2
modulo 4. The resulting pair is (9u+2,u). In particular u is
reached from the actual paid m, though u need not be below n.

Put epsilon=0 on EE and 1 on EO. The condition u=2^b is
exactly

    3^(r+epsilon)w=2^(b+2)+1,
    m=2^r w-1.

After b further head steps, u reaches 1. The native source word is
(EO)^floor(b/2), followed by E when b is odd. Its endpoint x is

    x=3^(b/2+2)+2                    if b is even,
    x=3^((b+3)/2)+1                  if b is odd.

These formulas follow by iterating EO on 9*2^b+2. They also hold
at b=0. The source clock is 8+r+2+b.

## Uniform price bound

If b>=4r+20, then x<m<n. Indeed

    x+1 <= 2*3^((b+4)/2),
    m+1 > 2^(r+b+2)/3^(r+epsilon).

The square of the ratio of these bounds is at most

    (3^(2epsilon+4)/4)*(729/1024)^r*(3/4)^20
    <= 3^26/2^42 < 1.

The last inequality is the exact integer comparison
2541865828329<4398046511104. This proves x<m without any
source convergence assumption.

## Reduction of every remaining case

The original congruence m=243Q+b_a forces
d=v3(w)=0,1,2 for a=159,239,103 respectively. If
R=r+epsilon+d>=1, the power equation forces b+2 odd and

    R=v3(2^(b+2)+1)=1+v3(b+2).

For completeness, the valuation identity follows by factoring
A^3+1=(A+1)(A^2-A+1): when A=-1 modulo 3 the second factor
has valuation exactly one. Removing a factor of the exponent prime
to 3 contributes none. Induction on v3(b+2) gives the identity.
Consequently b>=3^(R-1)-2. This implies b>=4r+20 whenever
r>=5 on EE or r>=4 on EO; the first such inequality holds
directly and its left-hand increments exceed four thereafter.

All remaining cases therefore lie in the finite box

    EE: 0<=r<=4, 0<=b<4r+20;
    EO: 0<=r<=3, 0<=b<4r+20.

For every triple in this box, form w=(2^(b+2)+1)/3^(r+epsilon).
Keep it only when it is a positive odd integer and
2^r w-1=b_a modulo 243. This exhaustive arithmetic leaves exactly

| a | r | exit | b | n | m | x |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 159 | 3 | EE | 7 | 159 | 151 | 244 |
| 239 | 2 | EE | 7 | 239 | 227 | 244 |
| 103 | 1 | EE | 7 | 359 | 341 | 244 |

The full reduction and enumeration are checked by
`wiki/research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/main.py`.
The third row already has x<n. In the first two, one more native E
reaches 122<n. This proves the stated clock bound on every original
in the subclass, including all r and b outside the finite box.
