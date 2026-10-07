---
name: theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_proof
desc: |
  Proof of L338: Theorem F by induction on the even-step budget
  (split at the first even step; the exponent 8 is 3^5 < 2^8), the
  in-run return-gap pin 2^{E+1} > 3^{L-1} from the run identity,
  the unique-rep threshold L**(j) and the E_dyn-sharpened law with
  the exact strictness set, and Lemma R by exact-word residue class
  inside a pigeonholed itinerary arc.
tags: []
sources: []
created: 2026-07-24T00:44:26Z
updated: 2026-10-07T20:02:46Z
---

# theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_proof

***

Notation as in the statement. Part (a) works with the Terras map U
on positive integers in (x+1) coordinates; parts (b)-(c) work with
Syracuse odd points and the block vocabulary of
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] (block
B_j, dwell, internal words, E_min, L*) and
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
(circle map, itinerary arcs, the run-count law).

## 1. Theorem F

**Lemma F1 (all-odd pinning).** If the first a points x, U(x), ...,
U^{a-1}(x) are all odd, then 2^a | x+1; in particular x+1 >= 2^a.

*Proof.* Induction on a; a = 0 is trivial. If x is odd then 2 | x+1
and U(x)+1 = (3x+1)/2 + 1 = (3/2)(x+1), so if the next a-1 points
of U(x) are odd then by induction 2^{a-1} | U(x)+1 = 3(x+1)/2;
since 3 is odd, 2^{a-1} | (x+1)/2, i.e. 2^a | x+1. QED.

**Lemma F2 (odd step, exact).** For odd x, U(x)+1 = (3/2)(x+1).
(Computation above.)

**Lemma F3 (even step, monotone).** For even y >= 0, with z = y/2:
z+1 = (y+2)/2 <= y+1. QED.

**Lemma F4 (the kernel constant).** 3^5 = 243 < 256 = 2^8. QED.

**Theorem F.** For all positive integers x and integers n, s >= 0:
if n <= oddCount n x + s, then 2^{5^s k} <= (x+1)^{M s}, where
k := oddCount n x and M s = (8^{s+1}-5^{s+1})/3.

*Proof.* Induction on s.

*Base s = 0.* M 0 = (8-5)/3 = 1. The hypothesis n <= k forces
k = n (at most n of the first n points are odd), so all n points
are odd; Lemma F1 gives 2^n <= x+1, i.e. 2^{5^0 k} <= (x+1)^{M 0}.

*Step s -> s+1.* Assume the theorem at s, and let n <= k + (s+1)
with k = oddCount n x.

Case 1: the first n points are all odd. Then k = n and Lemma F1
gives 2^n <= x+1, so 2^{5^{s+1} k} = (2^n)^{5^{s+1}} <=
(x+1)^{5^{s+1}} <= (x+1)^{M(s+1)}, using M(s+1) >= 5^{s+1}
(equivalent to 8^{s+1} >= 5^{s+1}).

Case 2: some point among the first n is even; let the first even
point be the (a+1)-st, i.e. x, ..., U^{a-1}(x) odd and
y := U^a(x) even, 0 <= a <= min(k, n-1). Write z := U^{a+1}(x) =
y/2. The remaining trajectory z, ..., U^{n-a-2}(z) has n' = n-a-1
points of which k' = k-a are odd (the even point y contributes
nothing), and n' <= k' + s (subtract a+1 from both sides of
n <= k + s + 1). By the induction hypothesis at s,

2^{5^s k'} <= (z+1)^{M s}.

Three exact comparisons now lift this to x. First, z+1 <= y+1
(Lemma F3). Second, y+1 = (3/2)^a (x+1) (Lemma F2, a times). Third,
Lemma F1 on the odd prefix gives 2^a <= x+1. Raising the induction
inequality to the 5th power:

2^{5^{s+1} k'} <= (y+1)^{5 M s} = (3^{5 a M s}/2^{5 a M s}) (x+1)^{5 M s}
<= (2^{8 a M s}/2^{5 a M s}) (x+1)^{5 M s} = 2^{3 a M s} (x+1)^{5 M s}
<= (x+1)^{3 M s} (x+1)^{5 M s} = (x+1)^{8 M s},

using Lemma F4 raised to the power a M s in the middle
(3^{5 a M s} <= 2^{8 a M s}) and 2^a <= x+1 at the end
(2^{3 a M s} = (2^a)^{3 M s} <= (x+1)^{3 M s}). For the odd prefix
itself,
2^{5^{s+1} a} = (2^a)^{5^{s+1}} <= (x+1)^{5^{s+1}}. Multiplying,

2^{5^{s+1} k} = 2^{5^{s+1} a} 2^{5^{s+1} k'}
<= (x+1)^{5^{s+1} + 8 M s} = (x+1)^{M(s+1)},

by the recurrence M(s+1) = 8 M s + 5^{s+1}. QED.

**Closed form and integrality.** The recurrence M 0 = 1,
M(s+1) = 8 M s + 5^{s+1} solves to M s = (8^{s+1}-5^{s+1})/3
(check: s = 0 gives 1; and (8^{s+2}-5^{s+2})/3 =
8 (8^{s+1}-5^{s+1})/3 + 5^{s+1}). Integrality: 8 == 5 == -1 mod 3,
so 8^{s+1} == 5^{s+1} mod 3. The source's display attaches this
closed form to M(s+1) with the exponent s+1, which is off by one
(it would give M 1 = 1 against M 1 = 13); the repaired alignment is
used throughout.

**Threshold corollary.** The hypothesis gives k >= n - s, so
2^{5^s (n-s)} <= 2^{5^s k} <= (x+1)^{M s}. QED.

**s = 1 reading.** M 1 = 13. If the first n Terras points of x
contain at most one even point, then n <= oddCount n x + 1 and the
corollary gives 2^{5(n-1)} <= (x+1)^{13}, i.e. x >= 2^{5(n-1)/13} -
1 in real arithmetic. Applied to the least such x this is the
displayed bound on D^{(1)}(n). QED.

## 2. The corrected unique-rep hover threshold

### 2.1 The return-gap pin, in-run and self-contained

Let x_1, ..., x_L be the odd points of a dwell-L run in B_j
(consecutive Syracuse points, all in B_j = [2^j, 2^{j+1})), with
letters v_1, ..., v_{L-1} (v_i = v_2(3 x_i + 1), each in {1, 2} by
the in-block letter dichotomy of L329(a)) and letter sum
E = v_1 + ... + v_{L-1}. Multiplying the L-1 step identities
2^{v_i} x_{i+1} = 3 x_i + 1 = 3 x_i (1 + 1/(3 x_i)):

2^E x_L = 3^{L-1} x_1 P, P := prod_{i=1}^{L-1} (1 + 1/(3 x_i)) > 1.

Both endpoints lie in B_j, so x_1/x_L > 2^j / 2^{j+1} = 1/2 (the
ratio the chain consumes is first over last). Hence

2^E = 3^{L-1} (x_1/x_L) P > 3^{L-1}/2, i.e. 2^{E+1} > 3^{L-1}.

Since (L-1) log2 3 is irrational for L >= 2 (3^{L-1} is not a power
of 2), E > (L-1) log2 3 - 1 forces the integer bound
E >= floor((L-1) log2 3). Combining with the combinatorial floor
E >= E_min(L) of L329(b):

E >= E_dyn(L) := max(E_min(L), floor((L-1) log2 3)). QED.

### 2.2 Uniqueness at L**

Same-exact-word entries of B_j (entries whose runs realize the same
internal word, hence the same E) are congruent mod 2^E — the Lemma
T congruence of L329(c). If 3^{L-1} >= 2^{j+1}, the pin gives
2^{E+1} > 3^{L-1} >= 2^{j+1}, so E >= j+1 and 2^E >= 2^{j+1} >
2^j = |B_j|: two distinct congruent points cannot both lie in B_j.
So each exact word has at most one entry in B_j once 3^{L-1} >=
2^{j+1}, i.e. from L**(j) = min{L : 3^{L-1} >= 2^{j+1}} on.

Asymptotics: L**(j) - 1 = ceil((j+1) log_3 2), so L**(j) =
log_3(2) j + O(1) ~ 0.6309 j, while L329(e)'s L*(j) = (2/3) j +
O(1); the gap is (2/3 - log_3 2) j + O(1) ~ 0.036 j. QED.

### 2.3 The E_dyn-sharpened law and its exact strictness set

L335(c)'s law counts runs of dwell >= L through same-word classes:
at most L words are realizable at length L-1 (Sturmian complexity,
L335), and each word's entries lie in one residue class mod 2^E
inside B_j, contributing at most 2^j/2^E + 1 entries. The only
property of E the count consumes is a uniform lower bound over
dwell-L runs; substituting E >= E_dyn(L) (sec 2.1) for
E >= E_min(L) verbatim gives

N_j(L) <= 2^{j-E_dyn(L)} + L.

**Strictness set.** E_dyn(L) > E_min(L) iff floor((L-1) log2 3) >=
E_min(L) + 1 iff (L-1) log2 3 >= E_min(L) + 1. Write g := L-1 and
d := log2 3 - 3/2 = 0.08496...; then E_min = (3/2) g for g even and
(3/2) g - 1/2 for g odd, so the excess (L-1) log2 3 - E_min(L)
equals d g (g even) and d g + 1/2 (g odd). The condition is excess
>= 1: for g even that is g >= 1/d = 11.77, i.e. g >= 12 (L = 13,
15, ...); for g odd it is g >= 1/(2d) = 5.885, i.e. g >= 7 (L = 8,
10, 12, ...). Union: L in {8, 10} and all L >= 12; complement
checks: L = 9, 11 (g = 8, 10 even, g < 12) and all L <= 7 fail.
(Exact-arithmetic sweep in evidence; the two-sided rational
bracket 1.584 < log2 3 < 1.585 suffices for every displayed case.)

**Geometric envelope.** 2^{E_dyn(L)} >= 2^{floor((L-1) log2 3)} >
2^{(L-1) log2 3 - 1} = 3^{L-1}/2, so

2^{j - E_dyn(L)} < 2^{j+1} 3^{-(L-1)},

a per-dwell-step suppression ratio of exactly 1/3 in this smooth
form (vs the 2^{-3/2} mean per-step ratio of the E_min form,
L335(e)). This display is the repaired form of the source's "4/9"
figure (statement repair 2 on the index). QED.

## 3. Lemma R (realization from below)

Assume 8 (m+1) 3^m <= 2^j. We must produce an odd x in B_j with
dwell_j(x) >= m+1.

**Step 1 (pigeonholed arc).** L335 partitions the circle C_j
(circumference 2^j) into the itinerary cylinders of length-m words
of its circle map f: at most p_j(m) <= m+1 arcs, each an interval
(realizer sets are arcs). Some arc I therefore has length
|I| >= 2^j/(m+1) >= 8 3^m (the hypothesis). Let W = (v_1, ...,
v_m), v_i in {1, 2}, be I's word and E = v_1 + ... + v_m its
letter sum.

**Step 2 (the bracket 2^E < 4 3^m).** f's branches are exactly
x -> (3x+1)/2^v with v the branch letter, so for any real point
x_1 in I with f-orbit x_2, ..., x_{m+1} (all in B_j: f maps the
block to itself), the telescoped identity reads 2^E x_{m+1} =
3^m x_1 + c with carry c = sum_{i=1}^m 3^{m-i} 2^{v_1+...+v_{i-1}}
>= 0. Bounding each summand by 2^E (3/2)^{m-i} / 2 (since
2^{v_1+...+v_{i-1}} = 2^E / 2^{v_i + ... + v_m} <= 2^E / 2^{m-i+1})
gives c <= 2^E (3/2)^m. The hypothesis gives 3^m <= 2^{j-3}, so
(3/2)^m <= 2^{j-1} and

2^E (2^j - 2^{j-1}) <= 2^E (x_{m+1} - (3/2)^m) <= 3^m x_1
< 3^m 2^{j+1},

hence 2^E < 4 3^m and the class spacing 2^{E+1} < 8 3^m <= |I|.

**Step 3 (the exact-word residue class).** The integers whose
Syracuse orbit realizes exactly the letters v_1, ..., v_m form one
residue class mod 2^{E+1}: the conditions are 3 x_i + 1 == 2^{v_i}
(mod 2^{v_i+1}) for i = 1..m (valuation exactly v_i with odd
quotient), and since 3 is invertible mod every 2-power, each
condition pins one further affine congruence on x_1; the chain
closes at modulus 2^{v_1 + ... + v_m + 1} = 2^{E+1}, solvable and
nonempty by construction (solve stepwise), and its members are odd
(3x+1 even forces x odd).

**Step 4 (class member in the arc).** By Step 2 the class spacing
2^{E+1} is strictly less than |I|, so some class member x* lies in
the interior of I. As a real point of I, x*'s f-itinerary begins
with W; as an integer of the exact-word class, its Syracuse steps
divide by exactly 2^{v_i} at each of the first m odd points, i.e.
its Syracuse orbit follows f's branch formulas literally. So
x*_2, ..., x*_{m+1} are the f-images of x*, all in B_j, and
dwell_j(x*) >= m+1.

**Step 5 (asymptotics).** With m_R(j) := max{m : 8 (m+1) 3^m <=
2^j}, steps 1-4 give M_j >= m_R(j) + 1. Taking logs,
m_R(j) >= log_3(2) (j - 3 - log2 (m_R(j)+2)) - 1, and since
m_R(j) <= log_3(2) j trivially, log2(m_R(j)+2) <= log2 j + O(1);
so M_j >= log_3(2) (j - log2 j) - O(1). Since L**(j) ~ log_3(2) j
too (sec 2.2), integer realizability cannot cap dwell below
~0.63 j. QED.

## Remarks

1. The exponent 8 in the M-recurrence is exactly Lemma F4: one
   even step costs a 5th-power raise (to re-enter the induction)
   against the budget 3^5 < 2^8 for the odd prefix's (3/2)-growth.
   The constants (5, 8) are the smallest pair with 3^p < 2^q and
   p > q - p + 1 available to this splitting; the bound is not
   claimed optimal.
2. The pin of sec 2.1 is the window form g = L-1, intermediate
   points constrained to B_j; the same telescoping with
   intermediate points anywhere gives the general same-block
   return-gap pin 2^{E+1} > 3^g with the identical one-line proof
   (the ratio consumed is x_first/x_last > 1/2).
3. In Lemma R, both the pigeonhole (Step 1) and the tracking
   argument (Step 4) are inherited from L335's circle structure;
   the only new ingredients are the bracket (Step 2) and the class
   construction (Step 3). The factor 8 = 2 x 4 in the hypothesis
   is exactly (class spacing 2 x) x (bracket 4 x).
