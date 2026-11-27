---
name: theory/g1_tower/L1452_fixed_term_run_concentration/_proof
desc: |
  Proof of L1452: Fixed-term depth budgets and bounded-run concentration from Evertse's
  published inequality, with a geometric selected-anchor exclusion.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:10:00Z
---

# theory/g1_tower/L1452_fixed_term_run_concentration/_proof

***

Let T send an odd x to (3x+1)/2 and an even x to x/2. An anchor c starts a
maximal odd run, with depth d=v2(x_c+1), bank m=(x_c+1)/2^d, and exit e=c+d.
The bank is a positive odd integer. In y=x+1 coordinates the maps are
y -> 3y/2 at an odd letter and y -> (y+1)/2 at an even letter. Thus a run
has exactly d odd letters. If the following even gap has length g and the
next anchor has bank m' and depth d', then

```
2^(g+d') m' = 3^d m + 2^g - 1.                         (1)
```

More generally select any two anchors. Let u be the stretch from the first
exit to the next selected anchor, G its length, o its number of odd letters,
and C_u the ordinary x-coordinate carry, so that its affine map is
x -> (3^o x+C_u)/2^G. Then

```
A_u = 2^G-3^o+C_u,
2^(G+d') m' = 3^(d+o)m+A_u.                            (2)
```

The stretch starts with an even letter. Its y-map sends 0 to A_u/2^G;
the first even contribution is positive and odd, while every later even
contribution has an even numerator at the common denominator. Hence A_u
is positive and odd. This observation also proves positivity when the
stretch contains arbitrarily many intervening runs.

Compose k rows, writing K_l=G_l+d_(l+1), D_l=d_l+o_l. With K=sum K_l,
D=sum D_l, beta_l=sum_(a<l)K_a and alpha_l=sum_(a>l)D_a, the result is

```
2^K m_k = 3^D m_0 + E,
E = sum_(0<=l<k) 3^alpha_l 2^beta_l A_l.                (3)
```

All k+1 coordinates on the right are positive integers. Their maximum
2-adic absolute value is 1, since m_0 and A_0 are odd; the sum has
2-adic absolute value 2^-K because m_k is odd. No nonempty subsum is zero.

## The fixed-term arithmetic input

Apply Evertse (1984), Theorem 2, page 228, display (14), over Q with
S={infinity,2,3} and T={2}. In this specialization its conclusion is

```
(product_i product_(v in S) |x_i|_v) |sum_i x_i|_2
    >= C(k,epsilon) max_i |x_i|_2 (max_i |x_i|)^(-epsilon).
```

This is a paraphrase in the present notation. The theorem applies to
integral coordinates without a vanishing nonempty subsum. The coordinates
need not all be S-units or form a primitive vector. Their outside-S factor is

```
(m_0 |m_0|_3) product_l (A_l |A_l|_3) <= m_0 product_l A_l.
```

Their ordinary maximum is at most the positive sum 2^K m_k. Taking base-two
logarithms gives, after enlarging c=-log2 C if necessary,

```
K <= log2 m_0 + sum_l log2 A_l
     + epsilon log2(2^K m_k) + c(k,epsilon).            (4)
```

No estimate on c as k varies is used. In particular, neither the bank nor
the stretch tolls are assumed to have bounded outside-S factors.

## Concentration

Put alpha=log2 3, a=alpha-1 and p=a/alpha. Starting at zero, an even y-map
sends y to at most max(y,1), and an odd map multiplies by 3/2. Therefore

```
log2(A_l/2^G_l) <= a o_l <= a G_l.
```

Let F=sum_(l=1..k)d_l and N=e(c_k)-e(c_0)=sum_l G_l+F=K. It follows that

```
F-sum_l log2(A_l/2^G_l) >= alpha F-aN.                 (5)
```

For the actual starting value y_(c_0)=2^d_0 m_0>=1, each letter increases
y by at most 3/2. If L=c_k-c_0=N-d_k+d_0, then

```
2^K m_k=2^(L-d_0)y_(c_k) <= 3^L m_0,
log2(2^K m_k) <= alpha(N+d_0)+log2 m_0.                (6)
```

Subtract sum G_l from (4), insert (5) and (6), and divide by alpha. This is
the stated bound. Its error term is uniform over selections for fixed k and
fixed starting bank. Select the largest k completed runs before t, omit an
initial run if necessary, and take the maximum of the finitely many constants
for counts at most k. First let t tend to infinity and then epsilon to zero.
This proves the bounded-run concentration consequence. It uses one fixed
integer to keep m_0 fixed while the selected runs move.

## Geometric selected anchors

Suppose a word has selected anchors c_i as in the statement and a fixed
positive-integer realizer. Rebase at an anchor past all finite exceptions.
Put S_j=sum_(i=1..j)d_i and N_j=e(c_j)-e(c_0). Then
N_j<=(1+gamma)S_j. The contribution of all but the last k depths is at most
d_j r^-k/(1-1/r), while the last k sum is at least d_j. Consequently a fixed
sufficiently large k makes those k depths occupy any prescribed fraction
less than one of S_j, uniformly for large j.

The strict hypothesis on gamma is equivalent to 1/(1+gamma)>p. Choose k
and then epsilon>0 so that their sum F_j exceeds (p+2epsilon)N_j. Apply
the concentration bound to those k runs with the same starting anchor c_0.
Since N_j tends to infinity, the resulting inequality is impossible.

## Controls and limits

For an odd multiplier q and offset c in {1,-1}, the coordinate
y=(q-2)x+c has odd map qy/2 and even map (y+c)/2. The corresponding reset is
2^(g+d')m'=q^d m+c(2^g-1). For q=5 actual states also require
2^d m=1 modulo 3. The unsigned positive stretch carry remains odd, while
its sign is c. Negative carries require absolute values in the height
bound; positivity in (5)-(6) is not transferred without proof.

The concentration threshold for positive multiplier q is log_q(q/2).
The later comparison with 2/5 is favorable for q=3, since 3^5<2^8 gives
p<3/8<2/5; it is unfavorable for q=5. Bounded-depth cycles of 3x+1,
3x-1 and 5x+1 do not satisfy the geometric hypothesis and are preserved.
The 3x-1 fixed point x=1 has y=0 and lies outside the positive-bank chart.

Clearing one fixed odd denominator also extends the fixed-term argument to
appropriate rational realizers, with constants changed. Such an extension
does not replace the fixed-integer hypothesis by arbitrary compatible
2-adic lifts. No whole-H1 exclusion follows from the stated theorem.
