MATH. SCAND. 99 (2006), 136–146

ON THE FRACTIONAL PARTS OF
LACUNARY SEQUENCES

ART ¯URAS DUBICKAS

Abstract
In this paper, we prove that if t0, t1, t2, . . . is a lacunary sequence, namely, tn+1/tn ≥ 1 + r −1
for each n ≥ 0, where r is a ﬁxed positive number, then there are two positive constants c(r) =
max(1 − r, 2(3r + 6)−2) and ξ = ξ(t0, t1, . . .) such that the fractional parts {ξ tn}, n = 0, 1, 2, . . .,
all belong to a subinterval of [0, 1) of length 1 − c(r). Some applications of this theorem to the
chromatic numbers of certain graphs and to some fast growing sequences are discussed. We prove,
for instance, that the number
10 can be written as a quotient of two positive numbers whose
decimal expansions contain the digits 0, 1, 2, 3 and 4 only.

√

1. Introduction

Sequences of real numbers with ‘large gaps’ between their consecutive ele-
ments are usually called lacunary. In this paper, the sequence of positive real
numbers t0 < t1 < t2 < · · · is called lacunary if there is a real number a > 1
such that tn+1/tn ≥ a for every integer n ≥ 0. We begin with the following
theorem:

Theorem 1. Let ν be a ﬁxed real number, and let r be a ﬁxed positive
number. If t0 < t1 < t2 < · · · is a sequence of positive real numbers satisfying
tn+1 ≥ (1 + r −1)tn for n = 0, 1, 2, . . . then there is a positive number ξ such
that

{ξ tn + ν} ≤ min(r, 1 − 2(3r + 6)−2)

for each integer n ≥ 0.

Throughout, for a real number x, we denote by [x], {x} and (cid:10)x(cid:10) the integer
part of x, the fractional part of x and the distance from x to the nearest integer,
=
respectively. In particular, x = [x] + {x} and (cid:10)x(cid:10) = min
1/2 − |1/2 − {x}|.

{x}, 1 − {x}

(cid:1)

(cid:2)

The study of fractional and integer parts of lacunary sequences is an old
and interesting subject. The ﬁrst metrical results for the sequences {ξ an},
n = 0, 1, 2, . . ., where a > 1 were obtained by Weyl [25] and Koksma [17].

Received July 20, 2005.

on the fractional parts of lacunary sequences

137

Erd˝os [14] raised an interesting question in this direction which was answered
independently by Pollington [20] and de Mathan [9]. It was also noticed by
Erd˝os that there is a direct connection between the distribution of fractional
parts and the chromatic number of the Cayley graph. This problem was studied
by Katznelson [16] and by Ruzsa, Tuza, Voigt [22].

Let T = {t0 = 1, t1, t2, . . .} be a lacunary sequence satisfying tn+1/tn ≥
1 + r −1, and let G be an inﬁnite graph, whose vertices are real numbers.
The vertices x and y are connected by an edge if and only if |x − y| ∈ T . The
chromatic number of G, χ(G), is the smallest number of colors needed to color
R such that vertices connected by an edge have different colors. In [22] it was
proved that χ(G) ≥ r and an upper bound for χ(G) in terms of r was obtained.
Recently, Akhunzhanov and Moshchevitin [3] improved the upper bound to
χ(G) ≤ 27r 2 for r ≥ 3. As shown in [22], the estimate χ(G) ≤ q follows
directly from the existence of ξ satisfying (cid:10)ξ tn(cid:10) ≥ q−1 for n = 0, 1, 2, . . ..
By Theorem 1, there is a positive number ξ such that (cid:10)ξ tn(cid:10) ≥ 1/9(r + 2)2;
this further improves the upper bound to

χ(G) ≤ 9(r + 2)2

for each r ≥ 1.

Another application of the theorem concerns the sequence tn = nλan, n =
0, 1, 2, . . ., where a > 1 is a real number. Setting r := 1/(a − 1) and ν :=
1 − s − max(1 − r, 2(3r + 6)−2) we obtain the following corollary:

Corollary 2. If a > 1 and λ ≥ 0 are two real numbers, I = (s, s +
max(1 − r, 2(3r + 6)−2)) is a subinterval of [0, 1), where r = 1/(a − 1),
then there is a positive number ξ such that the fractional parts {ξ nλan}, n =
0, 1, 2, . . ., all lie outside I .

For a rational number a > 1, the fractional parts {ξ an}, n ≥ 0, were studied
in [15], [19], [21], [24] and, more recently, in [5]–[8], [10]–[13]. The case of
arbitrary a > 1 was considered by Tijdeman [23] who showed that there is a
positive ξ for which the inequality {ξ an} ≤ 1/(a − 1), n = 0, 1, 2, . . ., holds.
(Note that 1 − r = (a − 2)/(a − 1), so this result is a part of Corollary 2.)
Likewise, the next statement is a corollary of the theorem.

Corollary 3. If a > 1 is a real number and r = 1/(a − 1), then there is
a positive number ξ such that (cid:10)ξ an(cid:10) ≥ max((1 − r)/2, (3r + 6)−2) for every
n = 0, 1, 2, . . ..

Some special cases of this corollary with sharper bounds (in particular, for
a = 3/2) have been treated in [21] and [12]. In [11] the best possible version
of such inequality was obtained for rational integers a, See also [8] for another

138

art ¯uras dubickas

best possible result for integer a > 1, where the answer is given in terms of
combinatorics on words [18].

The ﬁrst inequality of Theorem 1, namely, {ξ tn + ν} ≤ r follows from the

next theorem.

Theorem 4. Let ν be a ﬁxed real number, and let t0 < t1 < t2 < · · · be a
sequence of positive real numbers. Then there is a positive number ξ such that
{ξ tn + ν} ≤ tn
for each integer n ≥ 0.

(cid:3)∞

t −1
j

j =n+1

Indeed, in case tn+1/tn ≥ 1 + r −1, where n = 0, 1, 2, . . ., we get

∞(cid:4)

tn

t −1
j ≤

∞(cid:4)

(1 + r −1)−j = r,

j =n+1

j =1

so Theorem 4 implies the ﬁrst inequality of Theorem 1.

Note that the only real solution of r = 1−2(3r +6)−2 is r0 = 0.9748 . . ., so
r < 1 − 2(3r + 6)−2 for r < r0 and r ≥ 1 − 2(3r + 6)−2 for r ≥ r0 > 0.97. As
shown above, for r < r0 < 1, the inequality {ξ tn+ν} ≤ r of Theorem 1 follows
from Theorem 4 whose proof will be given in Section 3. In order to complete
the proof of Theorem 1 we will prove in Section 4 that, for r ≥ r0 > 0.97,
there is a ξ > 0 such that {ξ tn + ν} ≤ 1 − 2(3r + 6)−2 for n = 0, 1, 2, . . ..
(In the proof of this part, we use the same method of nested intervals as that
of Akhunzhanov and Moshchevitin [3] which goes back to [9], [16], [20]; see
also [4].)

In the next section, we consider some applications and improvements of
10. Finally, in Section 6 we will apply

√

the corollaries for the number a =
Theorem 4 to tn = n!.

2. Decimal expansions of numbers related to

10

√

The expansions of algebraic numbers in integer bases (in particular, decimal
expansions) is another old subject of interest which is related to the distribution
of fractional parts of powers. See, for instance, [1], [2] for a recent progress
on complexity of such expansions.

(cid:3)∞
j =1

It is well-known that each real number ζ can be written in the form g +
gj /10j , where g = [ζ ] ∈ Z and g1, g2, g3, . . . ∈
0.g1g2g3 . . . = g +
{0, 1, . . . , 9}. (If we ban an inﬁnite string of 9, then such a decimal expansion
of ζ is unique.) We say that the decimal expansion g + 0.g1g2g3 . . . ∈ R has
digits in the set D if {g1, g2, g3, . . .} ⊆ D.

Let u be a ﬁxed integer in the set {0, 1, . . . , 9} and let Du be the set of
ﬁve consecutive integers u, . . . , u + 3, u + 4 modulo 10. For instance, D0 =
{0, 1, 2, 3, 4} and D8 = {0, 1, 2, 8, 9}.

on the fractional parts of lacunary sequences

139
√

Theorem 5. Let u be a ﬁxed integer satisfying 0 ≤ u ≤ 9. The number
10
can be written as a quotient of two positive numbers whose decimal expansions
have digits in Du.

Note that Corollary 2 implies that there is a positive number ξ such that
10 + 1)/9 = 0.462475 . . .. The next corollary improves this

√

{ξ 10n/2} ≤ (
bound to 4/9 = 0.444444 . . ..

Corollary 6. Let u be a ﬁxed integer satisfying 0 ≤ u ≤ 5. Then there is
a positive number ξ such that u/9 ≤ {ξ 10n/2} ≤ (u + 4)/9 for each integer
n ≥ 0.

As for the distance the nearest integer, Corollary 3 implies that there is a
positive ξ such that (cid:10)ξ 10n/2(cid:10) ≥ (
10 − 1) = 0.268762 . . .. We
10 − 2)/2(
improve this constant to 3/11 = 0.272727 . . ..

√

√

Corollary 7. There is a positive integer ξ such that (cid:10)ξ 10n/2(cid:10) ≥ 3/11 for
each integer n ≥ 0. Moreover, with the same ξ we have (cid:10)ξ 10n/2(cid:10) ≥ 1/3 for
each integer n ≥ 0, unless there exists an integer h ≥ 0 such that the decimal
√
expansion of the number (h + 3/11)

10 contains no digits 0, 1, 8, 9.

√

Apparently, there is no h ∈ N for which the decimal expansion of the number
(h + 3/11)
10 does not contain the digits 0, 1, 8, 9. This would follow from a
natural (but out of reach) conjecture which claims that every irrational algebraic
number is normal in every integer base. If so, then the decimal expansion of
an algebraic irrational number (in particular, (h + 3/11)
10) has inﬁnitely
many digits equal to 0.
√

Naturally, Theorem 5 and Corollaries 6 and 7 can be stated for the number
b in base b, where b ≥ 5 is an integer (see Section 5). However, we will
conclude with one more statement in base 10, where the cubic root of 10 is
considered instead of the square root.

√

Theorem 8. Let u be a ﬁxed number in {0, 1, . . . , 9}. There is positive
number ξ such that the digit u does not appear in the decimal expansions of
the numbers ξ, ξ 101/3 and ξ 102/3.

All results stated in this section will be proved in Section 5.

3. Proof of Theorem 4
Let k0 > ν be an integer. Set Tn := tn
for n = 0, 1, 2, . . . and
I0 = [(k0 − ν)/t0, (k0 − ν + T0)/t0]. It is clear that {ζ t0 + ν} ≤ T0 for each
ζ ∈ I0. Suppose we have n closed intervals In−1 ⊆ In−2 ⊆ · · · ⊆ I0, where
Ij = [(kj − ν)/tj , (kj − ν + Tj )/tj ], kj ∈ Z, such that for each ζ ∈ In−1 the
inequality {ζ tj + ν} ≤ Tj holds for every j = 0, 1, . . . , n − 1. We claim that

(cid:3)∞

j =n+1

t −1
j

140

art ¯uras dubickas

there is an interval In = [(kn − ν)/tn, (kn − ν + Tn)/tn] ⊆ In−1 with kn ∈ Z,
such that {ζ tn + ν} ≤ Tn for each ζ ∈ In.

Note that {ζ tn + ν} ≤ Tn if and only if there is an integer kn such that
kn ≤ ζ tn + ν ≤ kn + Tn, that is, ζ ∈ [(kn − ν)/tn, (kn − ν + Tn)/tn] =
In. Clearly, In ⊆ In−1 if and only if (kn − ν)/tn ≥ (kn−1 − ν)/tn−1 and
(kn −ν +Tn)/tn ≤ (kn−1 −ν +Tn−1)/tn−1. Setting sn := (kn−1 −ν)tn/tn−1 +ν,
we see that these inequalities hold if

sn ≤ kn ≤ (kn−1 − ν + Tn−1)tn/tn−1 + ν − Tn = sn + 1.

Here, we used the equality tnTn−1/tn−1 − Tn = 1. The interval [sn, sn + 1] is
of length 1, so it indeed contains an integer kn, as claimed.

This proves that, for every ζ ∈ In, we have {ζ tj + ν} ≤ Tj for each
j = 0, 1, . . . , n. The number ξ = ∩∞
In satisﬁes the required condition:
n=0
{ξ tn + ν} ≤ Tn for n = 0, 1, 2, . . .. Clearly, ξ is positive, because so is the left
endpoint of I0.

4. Proof of Theorem 1

In the sequel, let

g := [(7/2)(r + 1) log(r + 2)] + 1,
w := (2/9)(r + 2)−2,

(cid:5)

(cid:5)

w(w + 1)r(r + 1) =

δ :=

2r(r + 1)(1 + (2/9)(r + 2)−2)
3(r + 2)

.

√

Note that w < 0.03 and δ <

2/3 < 1/2 for r ≥ 0.97.

We will construct the sequence of closed nested intervals I0, I1, I2, . . .,
where |Im| = δ/rtgm (|I | stands for the length of I ), Im+1 ⊂ Im for each m ≥ 0,
and {ζ tn + ν} ≤ 1 − w for every ζ ∈ Im and n = −1, 0, 1, . . . , gm − 1. (For
convenience, an additional term t−1 := t0/(1 + r −1) is added to the sequence.)
The proof is by induction on m.

We begin with m = 0. Note that δ/r < 1/2r < 0.52 < 1 − w for r ≥ 0.97.
Hence we can take any subinterval of length δ/rt0 < δ/rt−1 of the interval
[(k−1 − ν)/t−1, (k−1 − ν + 1 − w)/t−1] of length (1 − w)/t−1, where k−1 > ν
is an arbitrary integer.

For the induction step m → m + 1, let us suppose that there exist intervals
Im ⊂ Im−1 ⊂ . . . ⊂ I0 such that {ζ tn + ν} ≤ 1 − w for every ζ ∈ Im
and n = −1, 0, 1, . . . , gm − 1. It remains to show that there is an interval
Im+1 ⊂ Im of length δ/rtg(m+1) such that {ζ tn + ν} ≤ 1 − w for each ζ ∈
Im+1 and n = gm, gm + 1, . . . , g(m + 1) − 1. Write Im = [v, v(cid:18)]. For each

on the fractional parts of lacunary sequences

141

n ∈ {gm, gm + 1, . . . , g(m + 1) − 1}, let Sn be the set of points of the form
(k − ν − w)/tn, where k ∈ Z, in the interval [v − w/tn, v(cid:18)]. There are at most
1 + w + tn|Im| such points; at most 1 + tn|Im| of them belong to the interval
Im.

Let Jn be the union of all intervals (s, s + w/tn), where s ∈ Sn. For each
point ζ of Im which is outside the union of intervals ∪g(m+1)−1
Jn we clearly
have {ζ tn + ν} ≤ 1 − w. So it remains to show that Im − ∪g(m+1)−1
Jn contains
a closed interval of length δ/rtg(m+1). The sum of lengths of all intervals in
∪g(m+1)−1
n=gm

Jn does not exceed

n=gm

n=gm

g(m+1)−1(cid:4)

n=gm

(1 + w + tn|Im|)w/tn = gw|Im| + w(1 + w)

< gw|Im| +

w(1 + w)
tgm

g(m+1)−1(cid:4)

t −1
n

n=gm
∞(cid:4)

(1 + r −1)−j

j =0

= gw|Im| + w(1 + w)(r + 1)/tgm
= (gw + w(1 + w)r(1 + r)/δ)|Im|
= (gw + δ)|Im|.

The length of the remaining part in Im (which is a union of closed intervals,
possibly degenerate intervals [v, v] of length zero) is greater than

|Im| − (gw + δ)|Im| = (1 − gw − δ)|Im| = (1 − gw − δ)δ/rtgm.

The number of intervals in ∪g(m+1)−1

n=gm

with Im can be bounded above by

Jn that have non-empty intersection

g(m+1)−1(cid:4)

n=gm

(1 + tn|Im|) = g + |Im|

g(m+1)−1(cid:4)

tn

n=gm

< g + |Im|tg(m+1)

∞(cid:4)

(1 + r −1)−j

j =1

= g + rtg(m+1)|Im|.

n=gm

Hence the set Im − ∪g(m+1)−1
Jn is an interval from which at most g +
rtg(m+1)|Im| open intervals are removed. Thus it consists of at most 1 + g +
rtg(m+1)|Im| = 1 + g + δtg(m+1)/tgm closed intervals.

We claim that at least one of them is of length ≥ δ/rtg(m+1). Clearly, this is
the case if ((1 − gw − δ)δ/rtgm)/(1 + g + δtg(m+1)/tgm) ≥ δ/rtg(m+1), that is,

142

art ¯uras dubickas

tg(m+1)(1 − gw − 2δ) ≥ tgm(1 + g). Using tg(m+1)/tgm ≥ (1 + r −1)g we see
that the required inequality holds if

gw + 2δ + (g + 1)(1 + r −1)−g < 1.

Estimating (1+r −1)g ≥ (1+r −1)(7/2)(r+1) log(r+2) > e(7/2) log(r+2) = (r +2)7/2
and g + 1 ≤ (7/2)(r + 1) log(r + 2) + 2, we obtain (g + 1)(1 + r −1)−g <
((7/2)(r + 1) log(r + 2) + 2)(r + 2)−7/2. Next, using g ≤ (7/2)(r + 1) log(r +
2)+1 and expressing w, δ in terms of r, we deduce that the required inequality
holds if

7(r + 1) log(r + 2) + 2
9(r + 2)2

+ 7(r + 1) log(r + 2) + 4
2(r + 2)7/2
(cid:5)

+ 2

(2 + (4/9)(r + 2)−2)(r 2 + r)

< 1.

3(r + 2)

By an easy computation we see that this inequality holds for every r ≥ 0.97;
in fact, the maximum of the left hand side in the interval [0.97, ∞) occurs at
approximately r = 12.2 . . . and is equal to 0.9907 . . ..

√

5. Fractional parts of powers of
10
Proof of Theorem 5. Fix u in {0, 1, . . . , 9} and set tn = 10n/2, ν = −u/10
√
in Theorem 1. Note that 0.4625 > 1/(
10 − 1). It follows from Theorem 1
that there is a positive ξ such that {ξ 10n/2 − u/10} < 0.4625 for each integer
n ≥ 0. Hence {ξ 10k − u/10} < 1/2 and {(ξ
10)10k − u/10} < 1/2 for each
integer k ≥ 0. Thus the only digits that can appear in the decimal expansions
of ξ and ξ
10 are u and u + 1, . . . , u + 4 modulo 10, that is, those belonging
to Du. This proves Theorem 5.

√

√

√

Proof of Corollary 6. Fix u in {0, 1, 2, 3, 4, 5}. By Theorem 5, there is a
√
positive number ξ such that both ξ and ξ
10 have the digits u, u+1, . . . , u+4
in their decimal expansions only. Thus the smallest possible value for {ξ 10k}
10)10k}, k ≥ 0, is 0.uuu . . . = u/9 and the largest value is (u +
and {(ξ
4)/9 (The largest value (u + 4)/9 = 1 is not attained for u = 5, because
a decimal expansion cannot end by an inﬁnite string of 9.) It follows that
u/9 ≤ {ξ 10n/2} ≤ (u + 4)/9 for each integer n ≥ 0.

By considering the integer base b ≥ 5, we will combine a part of Theorem 5

and a part of Corollary 6 into the following statement:

√

Theorem 9. Let b ≥ 5 be an integer which is not a square, and let u ≤
b − [b/(
b can
b − 1)] − 1 be a ﬁxed non-negative integer. Then the number
be written as a quotient of two positive numbers whose expansions in base b

√

on the fractional parts of lacunary sequences

143

√

have digits in {u, u + 1, . . . , u + [b/(
positive number ξ such that {ξ bn/2} ≤ [b/(
n ≥ 0.

√

b − 1)]} only. Furthermore, there is a
b − 1)]/(b − 1) for each integer

√

√

b−1)] < 1+

The last inequality improves the upper bound {ξ bn/2} ≤ (1 +

b)/(b − 1)
b. (This inequality
which comes from Corollary 2 in case [b/(
can be false; b = 10 is the smallest integer which for which this inequality
holds.) The proofs of both statements of Theorem 9 are exactly the same as
those of Theorem 5 and Corollary 6. By Theorem 1, observing that there is
a positive number ξ such that {ξ bn/2 − u/(b − 1)} ≤ 1/(
b − 1) for each
√
integer n ≥ 0, one can derive easily that the b-adic expansions of ξ and ξ
b
b − 1)]. The details are
cannot have digits other than u, u + 1, . . . , u + [b/(
left to the reader.

√

√

√

Proof of Corollary 7. By Theorem 1 again, there is a positive number ξ
such that 0.2687 < {ξ 10n/2} < 0.7313 for each integer n ≥ 0. Thus 0.2687 <
√
{ξ 10k} < 0.7313 and 0.2687 < {(ξ
10)10k} < 0.7313 for each integer
√
10 have only digits 2, 3, 4, 5, 6, 7
k ≥ 0. It follows that the numbers ξ and ξ
in their decimal expansions. Furthermore, each digit 2 in such an expansion
should be followed by the digit 7. Indeed the next digit cannot be smaller than
6; but if it is 6, then the next digit must be either 8 or 9, a contradiction. So
each 2 must be followed by 7. Similarly, upper bounds show that each digit 7
must be followed by 2.

√

We thus arrive to the following two alternatives. Either the numbers ξ and
10 have only digits 3, 4, 5, 6 in their decimal expansions or those digits are

ξ
2, 3, 4, 5, 6, 7 and at least one of the numbers ξ, ξ

10 is equal to

√

g+0.g1 . . . gm272727 . . . = g+

g1
10

+· · ·+

gm
10m

+ 3

11 · 10m

= (h+3/11)10−m,

where h and m are non-negative integers. In the ﬁrst case, there is a positive
integer ξ such that 0.3333 . . . = 1/3 ≤ {ξ 10n/2} ≤ 2/3 = 0.6666 . . ., so that
(cid:10)ξ 10n/2(cid:10) ≥ 1/3 for each integer n ≥ 0.

In the second case, suppose, for instance, that ξ

10 = (h + 3/11)10−m.
(The case when ξ = (h + 3/11)10−m can be treated similarly.) Then ξ is
irrational, so its decimal expansion does not contain the digits 2 and 7, because
otherwise ξ should be of the form (h(cid:18) + 3/11)10−m(cid:18)
too. Hence, on replacing
ξ by ξ (cid:18) = ξ 10m, we obtain that {ξ (cid:18)10k} ∈ [1/3, 2/3] for each integer k ≥ 0
and that {(ξ (cid:18)
10)10k} takes only two values, namely, 0.2727 . . . = 3/11 and
0.7272 . . . = 8/11 for each integer k ≥ 0. Hence

√

√

(cid:10)ξ (cid:18)10n/2(cid:10) ∈ {3/11} ∪ [1/3, 1/2]

for each integer n ≥ 0.

144

art ¯uras dubickas

√

√

It follows that in both cases there is a positive ξ for which (cid:10)ξ 10n/2(cid:10) ∈
{3/11} ∪ [1/3, 1/2], n = 0, 1, 2, . . ., which yields the inequality (cid:10)ξ 10n/2(cid:10) ≥
10 = (h + 3/11)10−m we
3/11, as claimed. Note that, with this ξ , using ξ
10 = ξ 10m+1. From the fact that the decimal expansion
can write (h + 3/11)
of ξ contains the digits 2, 3, 4, 5, 6, 7 only, we conclude that there is an integer
h ≥ 0 such that the decimal expansion of (h + 3/11)
10 contains no digits
0, 1, 8, 9. If such h as claimed in Corollary 7 does not exist, then the second
alternative cannot occur and so the stronger inequality (cid:10)ξ 10n/2(cid:10) ≥ 1/3 holds
for each integer n ≥ 0.

√

Proof of Theorem 8. Fix u in {0, 1, . . . , 9} and set tn = 10n/3, ν =
−(u + 1)/10 in Theorem 1. Note that 0.9 > 1/(101/3 − 1). It follows from
Theorem 1 that there is a positive ξ such that {ξ 10n/3 − (u + 1)/10} < 0.9
for each integer n ≥ 0. The number ξ satisﬁes the conditions of the theorem.
Indeed, since {ξ 10k − (u + 1)/10} < 0.9, {(ξ 101/3)10k − (u + 1)/10} < 0.9
and {(ξ 102/3)10k − (u + 1)/10} < 0.9 for each integer k ≥ 0, the digit u
cannot appear in the decimal expansions of ξ , ξ 101/3 and ξ 102/3.

6. Fast growing sequences
Let us apply Theorem 4 to tn = r1r2 . . . rn, where 1 ≤ r0 ≤ r1 ≤ r2 ≤ . . . is
an arbitrary sequence of positive real numbers satisfying rn → ∞ as n → ∞.
Since

Tn = tn

∞(cid:4)

t −1
j =

∞(cid:4)

(rn+1rn+2 . . . rn+j )−1 <

j =n+1

j =1

∞(cid:4)

j =1

r −j
n+1

= 1/(rn+1 − 1),

Theorem 4 implies that there is a ξ > 0 such that

{ξ r0r1 . . . rn + ν} < 1/(rn+1 − 1)

for n = 0, 1, 2, . . .. In particular, for any η ∈ [0, 1], there is a ξ > 0 such that

lim
n→∞

{ξ r0r1 . . . rn} = η.

Likewise, on applying the above result to rn = n, we derive that there is a
ξ > 0 such that {ξ n! + ν} < 1/n for n = 1, 2, . . .. Next, putting ν = 1/2, we
derive that there is a ξ > 0 such that

{ξ n!} ∈ (1/2, 1/2 + 1/n)

for each n = 2, 3, . . .. (Plainly, such ξ should be irrational.) In particular, this
implies that (cid:10)ξ n!(cid:10) > 1/2 − 1/n for each n = 2, 3, . . ..

on the fractional parts of lacunary sequences

145

On the other hand, we claim that, for any real ξ , the inequality

(cid:10)ξ n!(cid:10) < 1/2 − 1/2(n + 2)

holds for inﬁnitely many n ∈ N.

zn ∈ [−1/2, 1/2), we have

Indeed, writing, for each n ∈ N, ξ n! = xn + 1/2 + zn, where xn ∈ Z and

(n + 1)(xn + 1/2 + zn) = xn+1 + 1/2 + zn+1.

Hence

(n + 1)xn + n/2 − xn+1 = zn+1 − (n + 1)zn.

It follows that |zn+1−(n+1)zn| ≥ 1/2 for each odd n. If both |zn| ≤ 1/2(n+2)
and |zn+1| ≤ 1/2(n + 3) hold, then

1/2 ≤ |zn+1| + (n + 1)|zn| ≤ 1/2(n + 3) + (n + 1)/2(n + 2)

= (n2 + 5n + 5)/2(n2 + 5n + 6) < 1/2,

a contradiction. So either |zn| > 1/2(n + 2) or |zn+1| > 1/2(n + 3). Con-
sequently, for any M ∈ N, the inequality (cid:10)ξ n!(cid:10) = 1/2 −|zn| < 1/2 −1/2(n+
2) holds for at least M positive integers n of the set {1, 2, . . . , 2M}.

Acknowledgements. I thank the referee of this paper for careful reading
and useful corrections. This research was supported in part by the Lithuanian
State Studies and Science Foundation and by INTAS grant No. 03-51-5070.

REFERENCES

1. Adamczewski, B., Bugeaud, Y., On the complexity of algebraic numbers, Ann. of Math. (to

appear).

2. Adamczewski, B., Bugeaud, Y., Luca, F., Sur la complexité des nombres algébriques, C.R.

Acad. Sci. Paris Sér. I 339 (2004), 11–14.

3. Akhunzhanov, R. K., Moshchevitin, N. G., On the chromatic number of a distance graph
associated with a lacunary sequence, Dokl. Ross. Akad. Nauk 397 (2004), 295–296 (in
Russian).

4. Akhunzhanov, R. K., Moshchevitin, N. G., Density modulo 1 of sublacunary sequences, Math.

Notes 77 (2005), 741–750.

5. Akiyama, S., Mahler’s Z-number and 3/2 number system, preprint.
6. Akiyama, S., Frougny, C., Sakarovitch, J., On number representation in a rational base

(submitted).

7. Bugeaud, Y., Linear mod one transformations and the distribution of fractional parts

{ξ(p/q)n}, Acta Arith. 114 (2004), 301–311.

8. Bugeaud, Y., Dubickas, A., Fractional parts of powers and Sturmian words, C.R. Acad. Sci.

Paris Ser. I 341 (2005), 69–74.

9.

de Mathan, B., Numbers contravening a condition in density modulo 1, Acta Math. Acad. Sci.

Hung. 36 (1980), 237–241.

146

art ¯uras dubickas

10. Dubickas, A., Arithmetical properties of powers of algebraic numbers, Bull. London Math.

Soc. 38 (2006), 70–80.

11. Dubickas, A., On the distance from a rational power to the nearest integer, J. Number Theory

117 (2006), 222–239.

12. Dubickas, A., On the powers of 3/2 and other rational numbers, Math. Nachr. (to appear).
13. Dubickas, A., Novikas, A., Integer parts of powers of rational numbers, Math. Z. 251 (2005),

635–648.

14. Erd˝os, P., Problems and results on Diophantine approximations. II, Repartition modulo 1,
Actes Colloq. Marseille-Luminy 1974, Lecture Notes in Math. 475 (1975), 89–99.
15. Flatto, L., Lagarias, J. C., Pollington, A. D., On the range of fractional parts {ξ(p/q)n}, Acta

Arith. 70 (1995), 125–147.

16. Katznelson, Y., Chromatic numbers of Cayley graphs on Z and recurrence, Combinatorica 21

(2001), 211–219.

17. Koksma, J. F., Ein mengen-theoretischer Satz über Gleichverteilung modulo eins, Compositio

Math. 2 (1935), 250–258.

18. Lothaire, M., Algebraic Combinatorics on Words, Encyclopedia Math. Appl. 90 (2002).
19. Mahler, K., An unsolved problem on the powers of 3/2, J. Austral. Math. Soc. 8 (1968),

313–321.

20. Pollington, A. D., On the density of the sequence {nkξ }, Illinois J. Math. 23 (1979), 511–515.
21. Pollington, A. D., Progressions arithmétiques généralisées et le problème des (3/2)n, C.R.

Acad. Sci. Paris Sér. I 292 (1981), 383–384.

22. Ruzsa, I. Z., Tuza, Zs., Voigt, M., Distance graphs with ﬁnite chromatic number, J. Combin.

Theory Ser. B 85 (2002), 181–187.

23. Tijdeman, R., Note on Mahler’s 3
2 -problem, K. Norske Vidensk. Selsk. Skr. 16 (1972), 1–4.
24. Vijayaraghavan, T., On the fractional parts of the powers of a number. I, J. London Math.

Soc. 15 (1940), 159–160.

25. Weyl, H., Über die Gleichverteilung von Zahlen modulo Eins, Math. Ann. 77 (1916), 313–352.

DEPARTMENT OF MATHEMATICS AND INFORMATICS
VILNIUS UNIVERSITY
NAUGARDUKO 24, VILNIUS LT-03225
LITHUANIA
E-mail: arturas.dubickas@maf.vu.lt

