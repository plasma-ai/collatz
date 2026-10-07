---
name: theory/g0_cycles/L349_ccet_order_leverage/_proof
title: 'L349: proofs'
desc: |
  Proofs of L349: the antipode law S2 with S2' and S2''
  (parity of the forced discrete log), the complete r = 2 twist-prime
  XOR classification (the order-2 element of a cyclic group), and the
  subset-lattice Gauss-sum bound J1/J/J2 (exact-support second
  moments plus the multiply-by-2 orbit argument), with the r >= 3 and
  squarefree hypotheses shown load-bearing.
tags: []
sources: []
created: 2026-07-24T12:20:00Z
updated: 2026-10-07T20:20:32Z
---

# L349: proofs

***

Notation as on [[theory/g0_cycles/L375_c1_kernel/_index|L375]]: a word w of
shape (length) r with letters e_1, ..., e_r >= 1 and letter sum
E(w) = E has

    rho(w) = sum_{i<r} 3^{r-1-i} 2^{E_i},    D(w) = 2^E - 3^r,

E_i the letter prefix sums (E_0 = 0). A cycle whose word sits at cell
(E, r) satisfies D x = rho(w) at its minimum (L375's accumulation
identity), so at any divisor m | D the word is trapped in the zero
fiber: rho(w) == 0 (mod m). At r = 2 the word is (a, E - a) with a
in the box [1, E-1], and

    rho = 3 + 2^a,

so the zero fiber at m is {a in [1, E-1]: 2^a == -3 (mod m)}: kills
are statements about the discrete log of -3 to base 2. The E-free
count V_rho(r, m) replaces the boxed prefix sums by free classes
x_1, ..., x_{r-1} in Z/n, n = ord_m(2).

## 1. Theorem S2: the antipode law

Let E >= 5 be odd, m >= 5 an odd divisor of 2^E - 9, n = ord_m(2).
Since m | 2^E - 9,

    2^E == 9 (mod m).                                          (*)

**(a) n even implies -3 not in <2>** (so V_0(2,m) = 0 and
N_0(2,E',m) = 0 for every E' with m | 2^{E'} - 9: an E-free total
kill). Suppose -3 == 2^t (mod m). Squaring, 9 == 2^{2t}; with (*),
2^{2t} == 2^E, so 2t == E (mod n). But n is even and 2t is even, so
E is even mod an even modulus — contradicting E odd. QED.

**(b/c) n odd forces the dlog** — whenever -3 in <2>, its discrete
log t = dlog_2(-3) satisfies 2t == E (mod n) exactly as above; n odd
makes 2 invertible mod n with inverse (n+1)/2, so

    t == E(n+1)/2 (mod n),

one forced class — the box antipode. The boxed fiber count is then
the box count of that single class,

    N_0(2,E,m) = #{a in [1, E-1]: a == E(n+1)/2 (mod n)},

and if -3 not in <2> then N_0(2,E,m) = 0. The dlog is FORCED, not
distributed: no equidistribution input enters at r = 2. QED.

**(S2') ord_m(2) >= E-1 implies N_0(2,E,m) = 0.** If 2^a == -3 with
a in [1, E-1], then 2a == E (mod n) as above, and
2a - E in [2 - E, E - 2] so |2a - E| <= E - 2 < n. Hence 2a - E = 0,
impossible for E odd. QED.

**(S2'') the full modulus dies.** Let d = 2^E - 9 (odd for E odd,
and d >= 23 >= 5 for E >= 5). If n = ord_d(2) < E then
d | 2^n - 1 <= 2^{E-1} - 1 < 2^E - 9 = d (the last inequality is
2^{E-1} > 8, i.e. E >= 5) — impossible. So ord_d(2) >= E > E - 1 and
S2' applies: N_0(2,E,d) = 0. *Rider (binding):* the size argument is
not eliminated, it is relocated — transparently — into the
archimedean inequality 2^{E-1} - 1 < d that grounds ord_d(2) >= E.
QED.

## 2. The complete r = 2 twist-prime XOR classification

**Theorem.** Let p >= 5 be prime with 9 in <2> <= F_p^*, and let
n = ord_p(2). Then

    -3 not in <2>   IFF   (3 in <2>) XOR (n even).

*Proof.* F_p^* is cyclic, so H = <2> is the unique subgroup of order
n and contains the unique order-2 element -1 iff 2 | n:

    -1 in H  <=>  n even.                                      (+)

Case n even: -1 in H by (+), so -3 in H <=> 3 in H; the kill
(-3 not in H) holds iff 3 not in H — which is (3 in H) XOR true.
Case n odd, 3 in H: -3 in H would give -1 = (-3)·3^{-1} in H,
contradicting (+); so the kill holds — (3 in H) XOR false = true.
Case n odd, 3 not in H: suppose -3 not in H. Then K = <H, -3> has
index 2 over H (since (-3)^2 = 9 in H), so |K| = 2n is even and K,
cyclic, contains -1. But K = H union -3H, and -1 in H is barred by
(+) while -1 in -3H would give 3^{-1} in H, i.e. 3 in H — barred by
hypothesis. Contradiction; so -3 in H and there is no kill —
matching false XOR false. QED.

*Rider (binding):* 9 in <2> is load-bearing. At p = 31,
<2> = {1, 2, 4, 8, 16} omits 9; n = 5 is odd and 3 not in <2>, so
the criterion predicts no kill, yet -3 == 28 not in <2>: a kill. The
evidence carries this counterexample and checks all four
(parity, kill) branches are realized.

## 3. J1, J, J2: the subset-lattice Gauss-sum bound

Fix odd squarefree m = p_1 ... p_k coprime to 3, r >= 3,
n = ord_m(2). For S a subset of {1..k} write m_S = prod_{i in S} p_i
(m_empty = 1), n_S = ord_{m_S}(2) (n_empty = 1). Additive characters
e_M(z) = exp(2 pi i z / M). Every c in Z/m has a support supp(c) =
{i: p_i does not divide c} (CRT, squarefree); c with supp(c)
contained in S factors through Z/m_S.

For c in Z/m_S define the subgroup exponential sum

    A_S(c) = sum_{x mod n_S} e_{m_S}(c 2^x).

**Lemma J1.** (i) For T a subset of S, restricting c to
supp(c) contained in T gives A_S(c) = (n_S/n_T) A_T(c'), c' the
reduction of c mod m_T. (ii) Exact second moment over exact support:

    sum_{c in Z/m_S, supp(c) = S} |A_S(c)|^2 = n_S G_S,
    G_S := n_S sum_{T subseteq S} (-1)^{|S - T|} m_T / n_T,

and in particular G_S >= 0 (it is n_S^{-1} times a sum of squares).

*Proof.* (i) is the periodicity of 2^x mod m_T inside the longer
n_S-cycle. For (ii), first the full sum at any T: by orthogonality,

    sum_{c mod m_T} |sum_{x mod n_S} e_{m_T}(c 2^x)|^2
      = m_T #{(x, y) mod n_S: 2^x == 2^y (mod m_T)}
      = m_T n_S (n_S / n_T),

and by (i) that full sum equals (n_S/n_T)^2
sum_{c mod m_T} |A_T(c)|^2 — consistent, and the form we use. Now
inclusion-exclusion over the support lattice (squarefree, so
supports are exactly the subsets):

    sum_{supp(c) = S} |A_S(c)|^2
      = sum_{T subseteq S} (-1)^{|S-T|} m_T n_S^2 / n_T = n_S G_S.

QED.

**Theorem J.** For every rho mod m,

    |V_rho(r, m) - n^{r-1}/m|
      <= (1/m) sum_{S nonempty} (n/n_S)^{r-1} n_S G_S^{(r-1)/2}.

*Proof.* Orthogonality of additive characters mod m:

    V_rho(r,m) = (1/m) sum_{c mod m} e_m(-c rho')
                 prod_{i=1}^{r-1} T_c(3^{r-1-i}),

where rho' = rho - 3^{r-1} and
T_c(u) = sum_{x mod n} e_m(c u 2^x) (the x_i are independent, so the
sum factors). The c = 0 term is n^{r-1}/m. Group c != 0 by
S = supp(c): T_c(u) = (n/n_S) A_S(cu mod m_S) by J1(i) (u is a
3-power, a unit mod m). Hence

    |V_rho - n^{r-1}/m|
      <= (1/m) sum_{S nonempty} (n/n_S)^{r-1}
         sum_{supp(c) = S} prod_{i=1}^{r-1} |A_S(c 3^{r-1-i})|.

Since 3 is a unit mod m_S, c -> 3c permutes {c: supp(c) = S}; by
Hoelder's inequality with r-1 equal exponents, each factor's power
sum is the same, so

    sum_{supp(c)=S} prod_i |A_S(c 3^{r-1-i})|
      <= sum_{supp(c)=S} |A_S(c)|^{r-1}.

Every c with supp(c) = S is a unit mod m_S, so its orbit under
c -> 2c (which fixes |A_S|) has size exactly n_S; averaging J1(ii)
over the orbit gives the pointwise bound

    |A_S(c)|^2 <= (1/n_S) sum_{orbit} |A_S|^2 <= G_S.

Then, with (r-3)/2 >= 0 — here and only here r >= 3 is consumed —

    sum |A_S(c)|^{r-1} = sum |A_S(c)|^2 (|A_S(c)|^2)^{(r-3)/2}
      <= G_S^{(r-3)/2} sum |A_S(c)|^2 = n_S G_S^{(r-1)/2},

and the theorem follows. k = 1 recovers the single-prime Lemma-B
special case verbatim. QED.

*Riders (binding).* Squarefreeness is consumed twice: the
support-lattice CRT decomposition and the unit-orbit argument both
fail at prime powers. r >= 3 is consumed at the exponent split; the
bound FAILS at r = 2 (the evidence exhibits the violation — at r = 2
the pointwise antipode law of sec 1 replaces it). Any restatement
must carry both hypotheses.

**Corollary J2.** If sum_{S nonempty} G_S^{(r-1)/2} / n_S^{r-2} < 1,
then every residue class mod m is a complete-count value
(V_rho(r,m) > 0 for all rho).

*Proof.* The right side of Theorem J equals
(n^{r-1}/m) sum_S G_S^{(r-1)/2}/n_S^{r-2}; if that sum is < 1 the
deviation is strictly less than the main term. QED.

**Sharpness.** At r = 3 the bound is attained with exact rational
equality at m = 35, 77, 385: for these moduli
max_rho |V_rho(3,m) - n^2/m| equals the Theorem J right side as an
exact rational (evidence, exact arithmetic). Sharp means sharp: no
constant improvement is available in this generality.
