---
name: theory/g1_tower/L3906_seed_bank_pure_price_obstruction/_proof
desc: Proof of the exact statement and its scope for ordinary positive sources.
tags: []
sources: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:16:18Z
---

# theory/g1_tower/L3906_seed_bank_pure_price_obstruction/_proof

***

[[theory/g1_tower/L3905_variable_depth_seed_banks/_index|L3905 supplies
the bank identity and its charged length]] j=d+2+q-p. Its finite
seed trajectory gives 2^(p+q)>=3^p*c, whence

```text
2^j >= 3*c*(3/2)^d.
```

Because c+1>0, strict descent requires the homogeneous multiplier
2^j*(2/3)^k to be less than one. Thus
(3/2)^(k-d)>3*c>=3. Since (3/2)^2<3, integer k satisfies k>=d+3.
If the resulting U is integral, write the positive bank as 3^k*z.
Then U=2^k*z>=2^k>=8*2^d>7*2^d. This proves the obstruction
without a conductor, donor-clock or seed-size bound.

Here are literal instances at arbitrarily large depths. Fix e>=3,
let r=1 for odd e and r=3 for even e, and choose an even d with

```text
7*3^d+1 = 2^(e+1)*r  (mod 2^(e+3)).
```

Such d exists modulo 2^(e+1): the required 3^d residue is 1 mod 8,
and the powers of 9 exhaust that subgroup modulo 2^(e+3).
Indeed v2(9^(2^a)-1)=a+3 by induction, so the order is 2^e,
the size of the subgroup. Increase d by its period to make d>=e
or arbitrarily large.

Start at n=7*2^d-1. Its first d shifted odd steps end at 7*3^d,
an odd shifted value, so the next original step is even. The new
shifted value (7*3^d+1)/2 has valuation exactly e. After the next
e odd steps and one even step, the displayed choice of r makes
the shifted value even, so the next step is odd. This is exactly
the asserted word. For example d=14,e=3 gives n=114687.

These are different finite ordinary sources, not an integer realizing
one infinite deep schedule. They do not refute L527. The admissible
seed-seven expression 9*(7-7)/4096 remains zero; neither a local
rank argument nor this price estimate removes it.
