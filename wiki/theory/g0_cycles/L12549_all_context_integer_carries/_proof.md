---
name: theory/g0_cycles/L12549_all_context_integer_carries/_proof
desc: "Complete author argument and qualifications for L12549."
tags: []
sources: []
created: 2026-10-29T20:48:16Z
updated: 2026-10-29T20:48:16Z
---

# theory/g0_cycles/L12549_all_context_integer_carries/_proof

First fix any primitive positive integer source for 3x+c, with c prime
to 6, exact exponent word e and length K. Put A=sum e_i and
D=2^A-3^K. Exact cyclic rows give

```text
2^e_i x_(i+1)=3x_i+c,
rho(e)=sum_i 3^(K-1-i) 2^(sum_(j<i)e_j),
D x_i=c rho(rotation_i(e)).                            (1)
```

For each context v of length t
occurring cyclically in e, let I_v be the set of starting phases whose
next t exponents equal v; write n_v=|I_v|. Let n_a denote the first-letter
counts and F=product_a(n_a+1), over occurring exponents only.

Color each subset P of the K phases by:

1. Its integer sum s(P)=sum_(i in P) x_i.
2. Every exact first-letter count |P intersect I_a|.
3. For each t=2,...,K and each occurring v of length t, the integer band
   floor(|P intersect I_v|/(2*3^t)).

There are at most sum_i x_i+1 values of the first coordinate. For fixed
v, the number of bands is floor(n_v/(2*3^t))+1. Since q+1<=2^q for
nonnegative integers q, the logarithm to base 2 of the product of these
numbers is at most

```text
sum_(t=2)^K sum_(|v|=t) n_v/(2*3^t)
    < K sum_(t=2)^infinity 1/(2*3^t) = K/12.
```

Consequently the strict finite inequality

```text
(sum_i x_i+1) F 2^(K/12) < 2^K                         (2)
```

ensures two different subsets with the same code. Subtract their
indicators to obtain epsilon_i in {-1,0,1}, not identically zero, with

```text
sum epsilon_i x_i=0,
sum_(i in I_a) epsilon_i=0 for every a,
|sum_(i in I_v) epsilon_i| < 2*3^t for every t>=2.        (3)
```

The sum of all epsilon_i is zero. Cancelling the common intersection of
the two subsets preserves (3). It need not preserve their individual
band labels: only the difference bound is used after cancellation.

## Why every large ordinary source satisfies (2)

For a nontrivial ordinary cycle c=1, every odd state exceeds one.
The product identity 2^A=product_i(3+1/x_i) lies strictly between
3^K and 4^K, so K<A<2K. Put Lambda=A ln2-K ln3>0. The published input is Rhin's
Proposition, display (7), p.160, as retained in
[[../library/rhin_1987_pade_effective_measures/proposition|the retained Proposition]]:

```text
|u_0+u_1 ln2+u_2 ln3| >= H^(-13.3),
H=max(|u_1|,|u_2|)>=2.
```

Its source standing is claims checked, proof not verified: the printed
source does not provide a proof of (7). This attack consumes that
published result; it does not re-derive or upgrade it. Since K<A<2K,
it implies the weaker strict bound Lambda>(2K)^(-14).

Writing a cyclic state by (1), each suffix of length s has exponent
sum at least s. Hence, with M=max x_i,

```text
M <= K (3/2)^K/[3(1-exp(-Lambda))]
  < (2^15/3) K^15 (3/2)^K.
```

For the last inequality use 1-exp(-z)>z/(1+z), monotonicity, and
z=(2K)^(-14)<1. In particular

```text
sum x_i+1 < 2^15 K^16 (3/2)^K.                           (4)
```

Let L=ceil(sqrt(2K)). The factors n_a+1 for a<=L contribute at most
(K+1)^L. Since sum a*n_a=A<2K, the number of phases with a>L is less
than 2K/(L+1)<sqrt(2K)<=L. Applying n+1<=2^n to those factors gives

```text
F <= [2(K+1)]^L.
```

Thus (2) follows if

```text
K[(11/12)ln2-ln(3/2)]
  > 15ln2+16lnK+(sqrt(2K)+1)ln(4K).                     (5)
```

The coefficient on the left is (23/12)ln2-ln3>1/5, using
ln2>69/100 and ln3<11/10. Write the right side as R(K).
At K=8192, ln2<7/10 and sqrt(2K)=128 give R(K)<1510.6,
whereas K/5=1638.4. Moreover

```text
R'(K)=17/K+[ln(4K)+2]/sqrt(2K)<1/5  for K>=8192.
```

Both terms on the last left side decrease there. The threshold follows
for every real K>=8192. The evidence constant and witness replay checks these rational margins
and the finite exponential/atanh bounds certifying the three logarithm
inequalities. It does not replace the published Rhin input.

The total cost of the all-depth code is at most K/12:
all context depths are available together. This avoids asking that a
selected relation separate within a uniform bounded depth.

## Refinement cannot stay identically zero

For a context v of length t define

```text
N_v=sum_(i in I_v) epsilon_i,
X_v=sum_(i in I_v) epsilon_i x_(i+t).
```

The empty context has X_empty=N_empty=0. If a follows v, exact source
rows give the full affine charge equation

```text
sum_a 2^a X_(va) = 3X_v+cN_v.                          (6)
```

It is essential not to replace the right side by 3X_v unless N_v=0.

All endpoints after one common length-t context are congruent to a unit
modulo 3^t. Indeed, if E_v is its exponent sum,

```text
2^E_v x_(i+t)=3^t x_i+c rho(v),
```

and c*rho(v) is prime to 3. All endpoints are also odd. They therefore
share a unit residue r_v modulo 2*3^t, so

```text
X_v = r_v N_v mod 2*3^t.
```

For t>=2, (3) implies that X_v=0 forces N_v=0. At t=1 the exact
first-letter part of the code already forces N_v=0. This establishes
count payment at every zero-valued node of the refinement tree.

At depth K, distinct phases have distinct length-K contexts because the
word is primitive. A phase with nonzero epsilon then has a singleton
context and nonzero X_v=epsilon_i*x_i. Choose a first depth with some
nonzero X, and its zero parent v. At that parent both X_v and N_v
vanish. The child values W_a=X_(va), not all zero, satisfy

```text
sum_a 2^a W_a=0.                                       (7)
```

Let a_0 and a_1 be the smallest and largest occurring exponents there,
inserting W_a=0 for missing intermediate exponents. Define

```text
h_(a_0-1)=0,       h_a=(h_(a-1)+W_a)/2.
```

These are integers: (7) identifies each partial sum divided by its
power of 2 with a tail sum of integers. The terminal h_(a_1)=0, and
some intermediate h_a is nonzero since the W_a are not all zero.
The parent depth is at most K-1. Stripping |h_a| by powers of 2 and 3
gives the positive integer input used in the whole-cycle sketch.

This proves nonvanishing under (2), without a binary alphabet assumption,
a chosen split height, or an unpaid affine count. It does not bound a
carry's size, produce its literal return, or control its eventual basin.

## The count condition is doing real work

An exact local ordinary example shows why sum-zero children alone are
insufficient. Take nineteen endpoints 17+18j, j=0,...,18, positively,
and their sum 3401 negatively, all reached by an exponent-one row.
Take nineteen endpoints 13+18j negatively, and their sum 3325
positively, all reached by an exponent-two row. Their inverse row
states are integers congruent to 2 modulo 3. Prepend a common
exponent-one inverse row to all forty starts.

At the resulting root both signed sum and signed count are zero, and
every first exponent is one. After the next split the child value sums
are both zero, but their counts are +18 and -18. The depth-two band
width is 18: the two subsets have counts 19 and 1 in the relevant
classes, so their codes differ. The code correctly excludes this
collision. These forty starts are not claimed to lie on one closed
ordinary orbit. the evidence constant and witness replay reconstructs every row and count.

For an ordinary countercycle with fewer than 8192 odd phases, [[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550 supplies the exact finite exclusion]]. Thus the counting and refinement argument covers every possible nontrivial ordinary cycle, conditional on the stated published Rhin premise. Neither the finite calculation nor this proof independently verifies Rhin.
