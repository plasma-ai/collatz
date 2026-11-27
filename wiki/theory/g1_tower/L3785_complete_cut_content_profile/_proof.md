---
name: theory/g1_tower/L3785_complete_cut_content_profile/_proof
desc: Primewise bridge inventories, simultaneous finite-word saturation, and an actual integer overlap counterexample.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:40:20Z
---

# theory/g1_tower/L3785_complete_cut_content_profile/_proof

All bridge coefficients 2^K and 3^D are units at primes outside {2,3}.
The bridge equation from j to k therefore gives, with prime powers,

```text
gcd(out(m_j),out(m_k))=gcd(out(m_k),out(E_(j,k))).     (1)
```

This is the claimed formula g_j=gcd(B,F_j). Applying the same observation
to a pair j<l shows that gcd(g_j,g_l) divides out(E_(j,l)).

Fix a prime p outside {2,3}, and write b=v_p(B), a_j=v_p(m_j).
Choose j_* in J where a_j is largest. In the sum
sum_(j in J) min(b,a_j), the j_* term is at most b. Every remaining
term is at most a_j=min(a_j,a_(j_*)), which is paid by its pair with
j_*. All other pair exponents are nonnegative. This proves the product
divisibility in the statement; the empty set is immediate. No
coprimality among nonadjacent banks has been assumed.

## Attaining every profile

Set K=K_(0,k) and D=D_(0,k). Replacing the first bank M_* by
M_*+2^(K+1)t changes each selected bank by

```text
m_j(t)-m_j(*) = 3^D_(0,j) 2^(K+1-K_(0,j)) t.         (2)
```

Every change is even, including the last one 2*3^D t. Thus all selected
banks remain odd. The associated initial shortcut integer changes by
2^(d_0+K+1)t. Its divisibility by a power of two longer than the full
prescribed word preserves every parity letter, including the terminal
run and its exit. At an intermediate step the difference is a positive
power-of-three multiple of the remaining power of two; consequently the
same shortcut recursion is valid and positive for every t>=0. Equivalently,
one may induct through the complete word with these differences.

Each F_j, and hence I, is prime to six. The endpoint step 2*3^D in (2)
is therefore invertible modulo I. Every residue r modulo I is attained
by m_k(t), infinitely often for t>=0. Equation (1), and the fact that
removing powers of two and three does not alter a gcd with F_j, yield
exactly the profile (gcd(r,F_j))_(j<k). Conversely every realizer has
this form with r=m_k modulo I. In particular r=0 saturates all the
capacities simultaneously. The original source varies in this
construction; it is not a witness to simultaneous constraints on
infinitely many prefixes of one integer.

## The overlap charge is necessary

Take depths (2,2,2,2,2), each intervening stretch the single even letter,
and banks

```text
(1458175,1640447,1845503,2076191,2335715).
```

Every row is 8m_(i+1)=9m_i+1, every bank is odd, and each adjacent
pair is coprime. These rows are the prescribed actual shortcut word
starting at x_0=4*1458175-1=5832699. The terminal outside bank is
B=2335715. Its gcds with banks zero and two are 85 and 17, while
v_17(B)=1. Therefore 85*17 does not divide B. The two-reset bridge toll
is E_(0,2)=9+8=17, precisely the repeated factor the overlap charge
retains.

More generally, at constant depth theta with single even gaps put
a=3^theta and b=2^(theta+1). The r-reset toll is
E_r=(a^r-b^r)/(a-b), prime to six, and E_r divides E_(hr) for every
positive h. The saturation construction makes separated cuts share
these long-bridge factors while all adjacent gcds remain one. Local
tolls equal to one cannot pay an arbitrary long bridge without its
composition.

## Scope of integrality and controls

Positive ordinary integer realizers enter the parity-preserving
translation (2), not merely a 2-adic cylinder. The result is nevertheless
finite and allows the source to change. The primewise algebra would
also hold for other smooth multipliers after changing the prime set;
it is not the ternary-positive step required for L527. No contradictory
inference is made from seed seven's admissible source bank one.
