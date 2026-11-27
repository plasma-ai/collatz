---
name: theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing
desc: "Actual-path content admits asynchronous affine cycle returns; four explicit word languages give conditional primitive-rank descent."
tags: []
sources: []
id: L10821
statement: |
  Fix positive odd c and an actual positive odd integer 3x+c cycle with
  word e=WUWV, where U,V are nonempty positive-exponent words and W may
  be empty. Put D=2^sum(e)-3^len(e)>0 and rho(B)=sum_i
  3^(len(B)-1-i)*2^(sum_(j<i)B_j), with rho(empty)=0. Write the
  connector maps U(x)=ux+cb, V(x)=vx+cd, P(x)=px+ch, Q(x)=qx+cj,
  where P,Q are positive-exponent words, possibly empty. If r=a/M is
  reduced, M>0, s=1-r, and q=rv+su, pq=uv, j=rd+sb,
  qh=rvb+sud, then f=WPWQ has the same length and total as e.
  Its fixed point is rX+sY, where X,Y precede the two copies of W,
  and M*rho(f)=a*rho(e)+(M-a)*rho(rotation_(len(WU))(e)). Put
  g=lcm(gcd(2^sum(WU)-3^len(WU),rho(WU)),
        gcd(2^sum(WV)-3^len(WV),rho(WV))) using positive gcds.
  If gcd(M/gcd(M,g),D)=1, f is an actual positive odd integer cycle
  for the same c, with every exponent exact. In particular dyadic r
  is always admitted. The following four families satisfy these laws
  for every W and the stated endpoint exponents a,b (these endpoint
  names are independent of the numerator a in r=a/M):
  EO, a,b>=1: U=(a,2,2,1,2,2,2,2,b), V=(a,1,2,2,2,1,2,2,b),
  P=(a+1,1,3,1,1,1,1,b+2), Q=(a,3,1,1,1,1,2,1,4,b), r=1/2;
  OO, a,b>=2: U=(a,2,2,1,2,1,b), V=(a,1,1,1,2,2,2,b),
  P=(a-1,1,1,5,1,b-1), Q=(a,1,2,1,2,2,1,2,b), r=1/4;
  OE, a>=2,b>=1: U=(a,b+2), V=(a,2,b), P=(a,1,b+2),
  Q=(a+1,b), r=1/2;
  EE, a,b>=1: U=(a,1,2,2,1,2,2,2,b), V=(a,2,1,2,2,2,1,2,b),
  P=Q=(a+1,2,1,1,1,1,2,1,b+2), r=1/2.
  The first three decrease the number of letters above one by
  5+1_(a>1)+1_(b>1), 3-1_(a>2)-1_(b>2), and 1 respectively;
  the fourth has target (WP)^2. Thus a primitive ordinary nontrivial
  cycle globally least in (A-K, number of letters above one) belongs
  to none of these four languages. Each family, at any fixed allowed
  endpoints, has positive native integer examples with minimum/c
  arbitrarily large as W ranges. No arbitrary-source coverage or
  uniform minimum/maximum descent is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:55:01Z
---

# theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing/_proof|_proof]]: Full-source integer admission for asynchronous affine mixing and four unbounded literal word languages.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is asserted.

The [_proof.md](_proof.md) gives the general two-path identity, whole
determinant admission, exact four families and the separate rank consumer.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/asynchronous_mixing|source-selection sketch]] states the
remaining target-equivalent gap and records the complete native tests that
bound this construction's stronger coverage claims.

The source is one positive integer cycle. A rational word identity is not
substituted for that premise. The nonunit admission test uses the contents
of the complete actual paths WU and WV, including all required prime powers.

**How to verify.** From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py
```

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/_index|evidence account]] states finite domains,
exact inputs and the distinction between tests and the written identities.

## Roadmap

The conditional construction and four language exclusions are complete at
author standing. Uniform ordinary selection, including sources outside
these languages, remains open. This is neither L526 nor a keystone claim.
