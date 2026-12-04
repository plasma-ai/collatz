---
name: theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof
desc: |
  Proof of L52 (predecessor floor sharpened to 27/64): box-closure
  counts, the ray-block recursion (Lemma F), the truncated mod-9
  class system with min-over-lifts (Lemma G), linear growth by
  monotone y-induction from an exact-rational Perron certificate at
  lambda = 2^(27/64) (Lemma H), and the six-step assembly seeding at
  a designated non-cycle child. Every load-bearing inequality is an
  integer power comparison.
tags: []
sources: []
created: 2026-07-23T20:35:00Z
updated: 2026-12-04T02:09:24Z
---

# theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof

[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|..]]

***

Work with the charter map C on Z+: C(n) = n/2 for even n,
C(n) = 3n + 1 for odd n. For m in Z+,

    Pred(m) = { n in Z+ : C^k(n) = m for some k >= 0 },
    P_m(x)  = #( Pred(m) cap [1, x] ).

An odd integer w is *fertile* if 3 does not divide w; a *branch node*
is an integer z == 4 (mod 6). Write alpha := log2 3 (irrational; used
only as an exponent of 2, never approximated). All cutoffs x and
renormalized heights y below are REAL numbers.

**Consumed substrate.** The proof consumes three elementary lemmas of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_proof|L40's proof]]
(shared substrate — a defect there would fell both floors):

- *Lemma A (inverse step)*: the C-preimages of z are {2z}, plus the
  odd preimage (z - 1)/3 exactly when z == 4 (mod 6).
- *Lemma B(i) (rays)*: for q with 3 nmid q, the branch nodes on the
  ray R(q) = {2^k q} sit at exponents k0, k0 + 2, k0 + 4, ... with
  k0 = k0(q) <= 2 read off q mod 6 (k0 = 0 for q == 4, 1 for q == 2
  or 5, 2 for q == 1 mod 6; for ODD q: k0 = 2 if q == 1 (mod 3),
  k0 = 1 if q == 2 (mod 3)).
- *Lemma D (mod-9 window)*: z == 4 (mod 6) forces z == 1 (mod 3), so
  z mod 9 in {1, 4, 7}, and the odd child (z - 1)/3 has residue
  0, 1, 2 (mod 3) according as z == 1, 4, 7 (mod 9); multiplication
  by 4 permutes {1, 4, 7} mod 9 cyclically.

Nothing else is imported; in particular the THEOREM of L40 is not
consumed (the 27/64 floor never uses the 9/40 floor).

## 0. Counting objects and ray geometry

**Box-closure counts.** For w in Z+ and real X >= w, let

    P*_w(X) := #{ n in Z+ : there exist n = a_0, a_1, ..., a_r = w
                  with a_{j+1} = C(a_j) and a_j <= X for all j }

(for X < w set P*_w(X) := 0): the whole C-path from n to w must stay
inside the box [1, X]. Trivially

    P_m(x) >= P*_m(x)    for all real x,                        (0.1)

since the box condition only restricts membership, and P*_w(X) is
nondecreasing in X (enlarging the box preserves every witness path).
Renormalize:

    G_w(y) := P*_w(2^y w)    for real y >= 0.

G_w is nondecreasing in y and G_w(y) >= 1 for all y >= 0 (the trivial
path n = w, with w <= 2^y w). The theorem is about P_m; the recursion
lives entirely in G, and (0.1) converts at the end.

**Ray geometry.** For fertile odd w, by Lemmas A and B(i) the branch
nodes on R(w) sit at exponents s_i := k0 + 2i, i = 0, 1, 2, ...; write

    z_i := 2^{s_i} w,    u_i := (z_i - 1)/3,

so u_i is the unique odd C-preimage of z_i and 3 u_i + 1 = z_i
exactly. Since z_i == 1 (mod 3), z_i mod 9 lies in {1, 4, 7}, and by
Lemma D the child's mod-3 class is

    gamma_i := u_i mod 3 = 0, 1, 2  according as
    z_i mod 9 = 1, 4, 7.                                        (0.2)

Multiplication by 4 permutes {1, 4, 7} mod 9 cyclically and
z_{i+1} = 4 z_i, so every three consecutive branch nodes realize
z mod 9 = 1, 4, 7 once each: per triple, exactly two children are
fertile (gamma in {1, 2}, one each) and one is sterile. Since
2^6 == 1 (mod 9), the sequence (z_i mod 9)_{i >= 0} — hence the
fertile/sterile pattern and the gamma_i — is periodic in i with
period 3 and is determined by w mod 9 (via k0(w) and 2^{k0} w mod 9).
The child u_i's class mod 9 is NOT determined by w mod 9 (it needs
w mod 27 — one 3-adic level up); the system below sidesteps that by
min-over-lifts.

**Cycles.** A C-cycle is a periodic C-orbit in Z+ ({1, 2, 4} is the
known one; the proof assumes nothing about others). "w is non-cycle"
means w lies on no C-cycle. A deterministic forward orbit visits a
periodic point only if its tail is that point's cycle; in particular,
if an orbit visits an element twice, that element is on a cycle.

## 1. Lemma F (ray-block recursion, box semantics)

*Let w be fertile odd and NON-CYCLE, let y >= 0 be real, and let
I subset {0, 1, 2, ...} be any finite set of branch-node indices with
s_i <= y for every i in I. Then*

    G_w(y) >= sum_{i in I, gamma_i != 0} G_{u_i}(y - s_i + alpha),

*and every child argument satisfies y - s_i + alpha >= alpha > 0.*

Proof. Fix i in I with gamma_i != 0 (so u_i is fertile odd; it is
non-cycle by part (iii) below). Set

    X_i := 2^{y - s_i} (z_i - 1) = 2^{y - s_i} * 3 u_i
         = 2^{y - s_i + alpha} u_i    (EXACT: 2^alpha = 3),

so the term G_{u_i}(y - s_i + alpha) counts the set

    N_i := { n : the C-path n -> u_i exists with all elements
             <= X_i }.

(i) *Each N_i injects into the set counted by G_w(y).* Let n in N_i.
The C-path from n to w is: the witness path n -> u_i (elements
<= X_i), then u_i -> C(u_i) = 3 u_i + 1 = z_i, then the forced
halvings z_i -> 2^{s_i - 1} w -> ... -> w. Every element is <= 2^y w:
the first segment because X_i = 2^{y - s_i}(z_i - 1)
< 2^{y - s_i} z_i = 2^y w; the node z_i because z_i = 2^{s_i} w
<= 2^y w exactly when s_i <= y (the hypothesis); the ray tail because
2^j w < z_i for j < s_i. Also n <= X_i < 2^y w. So n is counted by
G_w(y).

(ii) *The N_i are pairwise disjoint.* Suppose n in N_i cap N_j,
i != j. Then u_i != u_j (u -> 3u + 1 is injective and z_i != z_j),
and the forward orbit of n visits both. Say it visits u_i first. From
u_i the orbit is forced: z_i, then the halvings down R(w), and the
only ODD element of that forced segment is its endpoint w (the ray
elements 2^j w with j >= 1 are even; w is odd). And u_j != w: else
w (2^{s_j} - 3) = 1 would force w = 1 and s_j = 2, but 1 lies on the
cycle {1, 2, 4} and w is non-cycle. So the orbit reaches w BEFORE
u_j; it must still visit u_j later; and from u_j it is forced back
down to w again (same argument). Then w occurs twice in one forward
orbit, so w is on a cycle — contradiction.

(iii) *Children of non-cycle w are non-cycle.* If u_i lay on a cycle,
its (periodic) orbit visits u_i infinitely often, and it also passes
w (forced descent), hence returns to w infinitely often, putting w on
a cycle — contradiction.

Summing #N_i over i in I with gamma_i != 0 against (i) and (ii) gives
the inequality. The argument bound: y - s_i + alpha >= alpha since
s_i <= y. QED

Remark (where each hypothesis is consumed). Disjointness (ii) is
where "non-cycle" is consumed — for w on a cycle the same n can
descend to w through two different children by going around the
cycle. Box semantics is where s_i <= y is consumed: the path through
z_i = 2^{s_i} w must fit in the box 2^y w. Both restrictions
disappear from the FINAL theorem (Step A seeds at a designated
non-cycle child; (0.1) drops the box).

## 2. Lemma G (the truncated class system)

Fix J = 2 ray blocks: indices i = 0, ..., 3J - 1 = 5, six branch
nodes, four fertile terms per class (two per triple). Let
F9 := {1, 2, 4, 5, 7, 8} (the fertile classes mod 9) and define, for
m in F9,

    H^m(y) := inf{ G_w(y) : w fertile odd non-cycle,
                   w == m (mod 9) }    for real y >= 0,

with inf over the empty set := +infinity. Each H^m is nondecreasing
(pointwise inf of a fixed family of nondecreasing functions) with
values in [1, +infinity].

**Term tables.** For w == m (mod 9) the pairs (s_i, gamma_i),
i = 0..5, depend only on m (Section 0). Dropping the sterile terms
(gamma_i = 0) leaves, for each class, four pairs (s, gamma):

    m=1 (k0=2):  (2,1), (4,2), (8,1), (10,2)
    m=2 (k0=1):  (1,1), (3,2), (7,1), (9,2)
    m=4 (k0=2):  (2,2), (6,1), (8,2), (12,1)
    m=5 (k0=1):  (3,1), (5,2), (9,1), (11,2)
    m=7 (k0=2):  (4,1), (6,2), (10,1), (12,2)
    m=8 (k0=1):  (1,2), (5,1), (7,2), (11,1)

(One-line derivation per row: powers of 2 mod 9 cycle
2, 4, 8, 7, 5, 1; z_i mod 9 = 2^{s_i} m mod 9; apply (0.2). The
evidence re-derives all six rows programmatically. The maximal shift
over all classes is smax := 12.)

*Lemma G. For every m in F9 and every real y > smax = 12:*

    H^m(y) >= sum over the four terms (s, gamma) of class m of
              M^gamma(y - t(s)),

*where M^gamma(t) := min{ H^{m'}(t) : m' in F9, m' == gamma (mod 3) }
(min over the three mod-9 lifts of gamma), and the retardations are
t(s) := s - alpha for s >= 2, and t(1) := delta := 1/16 (truncated
advanced term). Every argument satisfies 0 < y - t(s) <= y - delta.*

Proof. Fix w fertile odd non-cycle with w == m (mod 9), and apply
Lemma F with I = {0, ..., 5} (valid: every s_i <= smax = 12 < y).
For each fertile term,

    G_{u_i}(y - s_i + alpha) >= H^{u_i mod 9}(y - s_i + alpha)
                             >= M^{gamma_i}(y - s_i + alpha):

the first inequality because u_i is a MEMBER of the defining family
of H^{u_i mod 9} (u_i is fertile odd and non-cycle by Lemma F(iii)),
the second because u_i mod 9 is one of the three mod-9 lifts of
gamma_i = u_i mod 3, all of which lie in F9 (a lift m' of
gamma in {1, 2} satisfies m' == gamma !== 0 (mod 3)).

Truncation. For s >= 2 the argument y - s + alpha = y - (s - alpha)
is already retarded by s - alpha >= 2 - alpha > 1/16 = delta; keep it
(t(s) = s - alpha). For s = 1 the argument y - 1 + alpha is ADVANCED
(alpha - 1 > 0); since each M^gamma is nondecreasing (min of
nondecreasing functions) and y - 1 + alpha > y - delta, lower it:
M^gamma(y - 1 + alpha) >= M^gamma(y - delta). The exact
classification "s = 1 is the only advanced-or-nearly-advanced shift"
is the pair of integer checks

    s = 1:  alpha - 1 > -delta  <=>  3^16 > 2^{16 - 1} = 2^15
            (43046721 > 32768: TRUE -> truncate),
    s = 2:  alpha - 2 < -delta  <=>  3^16 < 2^{32 - 1} = 2^31
            (43046721 < 2147483648: TRUE -> keep),

and for s >= 2 the right side 2^{16s - 1} only grows. (The general
branch rule at delta = num/den: truncate s iff
3^den >= 2^{den*s - num}.)

The right side of Lemma F's inequality, bounded per-term as above,
depends on w only through m; taking the infimum over all such w on
the left gives the claim. If the class of m is empty the left side is
+infinity and the inequality is trivial. The argument bounds:
y - t(s) >= y - (smax - alpha) > 12 - 12 + alpha = alpha > 0, and
y - t(s) <= y - delta since every t(s) >= delta. QED

Remark (min-over-lifts is lossy by design). The child's mod-9 class
needs w mod 27 — one 3-adic level up, the closure obstruction of this
class system. The system charges every child the WORST of its three
mod-9 lifts (the min in M^gamma). Tracking the boundary state exactly
is the k = 3 upgrade — the ladder rung filed as L148 (and k = 4 as
L149) in this area.

## 3. Lemma H (linear growth from a feasible certificate)

*Suppose a real lambda > 1 (here lambda = 2^{27/64}, irrational — all
comparisons against it are certified via integer powers), a rational
delta > 0, positive rationals {c_m}_{m in F9} with
c_max := max_m c_m, and positive rationals w(s) satisfy:*

*(a) (weight soundness) w(s) <= lambda^{-t(s)} for every shift s
appearing in the term tables;*

*(b) (certificate inequalities) for every m in F9:
c_m <= sum over the four terms (s, gamma) of class m of
cmin_gamma w(s), where
cmin_gamma := min{ c_{m'} : m' in F9, m' == gamma (mod 3) };*

*(c) (retardation floor) t(s) >= delta for every s in the tables
(true here: t(1) = delta, and t(s) = s - alpha >= 2 - alpha > delta
for s >= 2).*

*Then, with Delta := lambda^{-smax} / c_max:*

    H^m(y) >= Delta c_m lambda^y    for every m in F9 and every
                                    real y >= 0.

Proof (monotone y-induction; self-contained). Let S(Y) be the
statement "H^m(y) >= Delta c_m lambda^y for all m in F9 and all real
y in [0, Y]".

Base: S(smax). For y in [0, smax]: H^m(y) >= 1, while

    Delta c_m lambda^y = (c_m / c_max) lambda^{y - smax} <= 1

(both factors <= 1 since c_m <= c_max, y <= smax, lambda > 1).

Step: S(Y) implies S(Y + delta), for any Y >= smax. Take m in F9 and
y in (Y, Y + delta]. Then y > smax, so Lemma G applies:

    H^m(y) >= sum_{(s, gamma)} M^gamma(y - t(s)).

Every argument y - t(s) lies in [0, Y]: upper, y - t(s) <= y - delta
<= Y by (c); lower, y - t(s) >= y - (smax - alpha) > alpha > 0. So
S(Y) bounds each lift class:

    M^gamma(y - t(s)) =  min_{m' == gamma (3)} H^{m'}(y - t(s))
                      >= Delta cmin_gamma lambda^{y - t(s)}
                      >= Delta cmin_gamma w(s) lambda^y,

the last step by (a): lambda^{-t(s)} >= w(s) and lambda^y > 0.
Summing the four terms and applying (b):

    H^m(y) >= Delta lambda^y sum cmin_gamma w(s) >= Delta c_m
              lambda^y.

Every real y >= 0 lies in [0, smax + N delta] for some integer
N >= 0, so induction on N proves S(Y) for all Y. (The value
+infinity satisfies every inequality; no nonemptiness of any class is
used.) QED

Remark (why the base is [0, smax], not shorter).
The induction step consumes ALL FOUR terms of each class's
certificate row, and Lemma G's hypothesis for that is y > smax = 12:
the deepest branch node, at shift 12, must fit in the box 2^y w
(Lemma F's s_i <= y). A base ending at smax - alpha — the maximal
RETARDATION rather than the maximal SHIFT — does not support the
step: at y just above smax - alpha the step needs Lemma G's
inequality at a height y <= smax, where Lemma G does not apply. The
same holds at every rung of the ladder: the induction base must
cover the maximal shift, and the recursion at height y may use only
shifts s_i <= y.

## 4. The certificate (exact data)

The concrete inputs. Every inequality below is verified in exact
integer/rational arithmetic by `evidence/main.py`, which re-derives
the term tables from the map and constructs its OWN certified weights
(any sound weight choice works; see the one-sidedness remark below):

    theta = 27/64,   lambda = 2^{27/64},   delta = 1/16,   J = 2,
    smax = 12.

Class vector (min-normalized; exact rationals):

    c_1 = 94042664/52399949    (~1.794709)
    c_2 = 86978903/39502253    (~2.201872)   = c_max
    c_4 = 134294724/79196015   (~1.695726)
    c_5 = 128843837/96175980   (~1.339668)
    c_7 = 1
    c_8 = 189169462/94560881   (~2.000504)

so cmin_1 = min(c_1, c_4, c_7) = c_7 = 1 and
cmin_2 = min(c_2, c_5, c_8) = c_5 = 128843837/96175980.

**Weights and hypothesis (a) as integer inequalities.** For each
shift s in the tables, a rational w(s) <= lambda^{-t(s)} is certified
purely in integers: lambda^{-t(s)} = 2^A 3^B with A, B rational of
denominator dividing Q, and the check is w(s)^Q <= 2^{QA} 3^{QB}.
Concretely, for s >= 2 (untruncated, t = s - alpha):
lambda^{-t(s)} = 3^{27/64} 2^{-27s/64}, Q = 64, and the check is
w(s)^64 2^{27s} <= 3^27. For s = 1 (truncated, t = delta = 1/16):
lambda^{-delta} = 2^{-27/1024}, Q = 1024, and the check is
w(1)^1024 2^27 <= 1. Lower bounds SUFFICE throughout: an
under-estimated w(s) only weakens inequality (b)'s right side, so
certification is one-sided-safe — the certificate does not pin one
canonical weight table, and independent re-derivations (this page's
evidence among them) reproduce the same feasibility.

**Certificate inequalities (b).** For each m in F9,
rhs_m = sum cmin_gamma w(s) over the class's four terms, computed
exactly, satisfies c_m <= rhs_m with margins rhs_m - c_m (floats for
scale only)

    m=1: ~1.97e-2   m=2: ~2.42e-2   m=4: ~1.86e-2
    m=5: ~1.47e-2   m=7: ~1.10e-2   m=8: ~2.20e-2

— comfortably positive; the certificate is not razor-thin (a
near-supremum certificate would be killed by any sound weight
perturbation; this one survives independent weight re-derivation).

By Lemma H:

    H^m(y) >= Delta c_m lambda^y,
    Delta = lambda^{-12} / c_max = 2^{-81/16} * 39502253/86978903,

for all m in F9 and all real y >= 0.                           (4.1)

## 5. Theorem

*For every m in Z+ with 3 not dividing m and every real x >= m:*

    P_m(x) >= c_* (x/m)^{27/64},
    c_* = 8095023335726428583502783/2166063406385685928716795904
        (~3.7372e-3).

**Step A (a designated fertile NON-CYCLE child, u < (64/3) m at
shift <= 6).** By Lemma B(i) of L40 (which covers even m:
k0(m) in {0, 1, 2} across the classes of m mod 6), the three smallest
branch nodes of R(m) are z_i = 2^{k0 + 2i} m, i = 0, 1, 2, with
exponents <= k0 + 4 <= 6. By Lemma D exactly two of the three odd
children u_i = (z_i - 1)/3 are fertile.

*At most one odd child of R(m) — over ALL branch nodes of the ray,
fertile or not — lies on a C-cycle.* First, if some child u lies on a
cycle Gamma, then since u's forward orbit passes m (forced descent
u -> z -> halvings -> m; for k0 = 0, z_0 = m and the descent is
trivial), and a periodic orbit consists exactly of its cycle, m
itself lies on Gamma. (In particular: if m is on no cycle, NO child
is on any cycle.) Now suppose two distinct children u_i != u_j lie on
the (then unique) cycle Gamma through m. Neither equals m unless
m (2^s - 3) = 1, i.e. m = 1, s = 2; handle that below and assume
first u_i, u_j != m. Traverse one period of Gamma starting at m: each
element of Gamma occurs exactly once per period. After u_i the orbit
is FORCED through z_i and the ray elements down to m — a segment
containing no odd element other than possibly its endpoint m (z_i and
the intermediate 2^j m, j >= 1, are even; m itself may have either
parity) — so no other odd child occurs between u_i and the period's
closing m; the same holds after u_j. Whichever of u_i, u_j the period
meets first, the period then closes at m before meeting the other:
contradiction. Finally the case u_j = m forces m = 1; the children of
R(1) are (2^{2 + 2i} - 1)/3 = 1, 5, 21, 85, ..., strictly increasing
in i, so every child after the first exceeds 4 and lies off the cycle
{1, 2, 4}: the only cycle-child of R(1) is 1 itself, and a SECOND
cycle-child does not exist.

Hence among the two fertile children of the first triple, at least
one — fix it and call it u, at shift s <= 6 — is fertile, odd,
NON-CYCLE, with

    u = (2^s m - 1)/3 <= (2^6 m - 1)/3 < (64/3) m,
    u in Pred(m),    u mod 9 in F9.

(Worked trivial-cycle instances: m = 1 -> u = 5 at s = 4; m = 2 ->
u = 5 at s = 3; m = 4 -> u = 5 at s = 2. The construction never
needs to know whether cycles OTHER than {1, 2, 4} exist.)

**Step B (trivial range m <= x < (64/3) m).** P_m(x) >= 1 (m itself,
m <= x), while

    c_* (x/m)^{27/64} < c_* (64/3)^{27/64} <= 1,

using c_* <= (3/64)^{27/64}: directly from Step F's certification,
c_* <= 2^{-243/32} 3^{27/64} <= 2^{-162/64} 3^{27/64}
= (3/64)^{27/64} (the exponent of 2 only rises from -486/64 to
-162/64). So P_m(x) >= 1 > c_* (x/m)^{27/64}.

**Step C (main range x >= (64/3) m: seed at u).** Every n counted by
P*_u(x) satisfies n <= x and n in Pred(u) subset Pred(m), so

    P_m(x) >= P*_u(x) = G_u(y'),
    y' := log2(x/u) > log2( x / ((64/3) m) )
        = log2(x/m) - (6 - alpha) >= 0.

**Step D (apply the class bound (4.1)).** u is fertile odd non-cycle
with u mod 9 =: m_u in F9, so

    G_u(y') >= H^{m_u}(y') >= Delta c_{m_u} lambda^{y'}
            >= Delta lambda^{y'}

(c_{m_u} >= 1: the class vector is min-normalized with minimum
c_7 = 1).

**Step E (undo the renormalizations).** lambda = 2^{27/64} and
y' > log2(x/m) - (6 - alpha) give

    lambda^{y'} > 2^{(27/64) log2(x/m)} * 2^{-(27/64)(6 - alpha)}
                = (x/m)^{27/64} * (3/64)^{27/64},

since 2^{-(27/64)(6 - alpha)} = 2^{-162/64} * 3^{27/64}
= (3/64)^{27/64}. Chaining C-E:

    P_m(x) >= Delta (3/64)^{27/64} (x/m)^{27/64}.

**Step F (the certified final constant).** The exact value

    Delta (3/64)^{27/64} = lambda^{-12} / c_max * 2^{-162/64}
                           3^{27/64}
                         = 2^{-(27/64)(12 + 6)} 3^{27/64} / c_max
                         = 2^{-243/32} 3^{27/64} * 39502253/86978903

is irrational; the RATIONAL lower bound c_* above is certified by the
same integer-power scheme, (c_* c_max)^Q <= 2^{QA} 3^{QB} with
A = -243/32, B = 27/64, Q = 64 — i.e. the pure integer inequality
(c_* c_max)^64 2^486 <= 3^27 (an extremely tight one: the two sides
agree to seven decimal digits). So

    P_m(x) >= c_* (x/m)^{27/64}    for x >= (64/3) m,

and Step B covers m <= x < (64/3) m (c_* < (3/64)^{27/64} since
Delta < 1: lambda > 1 and c_max > 1). Steps B and C-F cover all real
x >= m. QED

## Remarks

1. **Map discipline.** Everything above is native to the charter map
   C: box-closure counts on C-paths, C-rays, C-cycles. No shortcut
   map (T) or Syracuse statement is consumed. The box-closure device
   P* (the whole path stays <= X) is what makes the recursion exact —
   plain predecessor counts do not satisfy Lemma F's inequality
   because a path may overshoot the box.
2. **Relation to the 9/40 floor (L40).** Same quantifiers (every
   3-indivisible m, all real x >= m, K = 1), exponent lifted
   9/40 -> 27/64, constant reduced 1/4 -> ~3.74e-3. L40 stays
   valuable as the elementary hand-checkable version; this page is
   the certified-system version, and the system (class-tracked
   states, min-over-lifts, exact-rational Perron certificate) is the
   template for the higher rungs L148 (k = 3) and L149 (k = 4).
   The class system is Krasikov's, adapted from T to C:
   [[../library/krasikov_1989_how_many_numbers/_index|Krasikov 1989 --
   attribution and comparison only, not a proof dependency; claims
   checked, proofs unread]] defines the box-closure counts G(v, x),
   the class infima phi_n^m over non-cycle roots with their
   monotonicity (Lemma 3), and the difference system (2.4)-(2.5)
   with its minimum over three lifts, the shortcut-map counterparts
   of this page's P*, H^m and M^gamma and of the inequalities Lemma F
   unrolls along a ray; the step from a feasible certificate to
   growth (Lemma H) has the shape of
   [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Krasikov-Lagarias 2003 Theorem 2.2 --
   consistency only, not a proof dependency; claims checked, proof
   unread]]. Every step on this page is proved here.
3. **Where the certified exponent sits.** 27/64 = 0.421875 is a
   deliberately rationalized value under the k = 2 system's true
   capacity: the J = 2 window truncation caps the feasible exponent
   near 0.4261 (the evidence certifies that 273/640 = 0.4265625 already
   fails feasibility with this class vector, and 28/64 = 0.4375
   fails in every class), extending to J = 3 would cap near 0.4350,
   and the untruncated C-native k = 2 supremum, about 0.4365884 in
   floats, agrees with the
   shortcut-map value gamma_2 = 0.4365880 printed in Table 2
   (preprint page 16, k <= 9 values taken there from
   Applegate-Lagarias) of Krasikov-Lagarias 2003 (Bounds for the 3x+1
   problem using difference inequalities, Acta Arith. 109; arXiv
   math/0205002) to six of the seven printed decimal places -- the
   ~0.4261 and ~0.4350 caps and that comparison are estimates the
   evidence does not reproduce
   (it certifies only the two failures with this class vector). The
   tradeoffs bought by certifying below the supremum: charter-map
   nativeness, an EFFECTIVE constant (explicit c_*), no cycle
   exclusion in the statement (the Krasikov and Krasikov-Lagarias
   phi-infima exclude T-cycle targets; Step A handles cycle roots
   explicitly), and machine-verifiable exactness end to end. A
   threshold linear in the root (all real x >= m) is not among
   them: Krasikov 1989's page-792 statement (card linked in
   Remark 2), read with the root itself counted, already gives
   through Pred_T(m) subset Pred_C(m) a floor c_0 (x/m)^{3/7} for
   x >= m, for every 3-indivisible root on no T-cycle, with
   3/7 > 27/64 and c_0 > 0 unspecified and independent of m (claims
   checked, proof unread).
4. **Sign honesty.** The window algebra, the recursion, and the
   certificate are sign-blind: the 3n - 1 analog of this construction
   (branch nodes z == 2 (mod 6), children (z + 1)/3, fertile classes
   {2, 5, 8} mod 9) has term tables that are EXACTLY the negation
   relabeling m -> -m (mod 9), gamma -> -gamma (mod 3) of this
   page's, so the same certificate certifies the same exponent there
   with identical margins (the evidence checks this bit-identically).
   A predecessor-pressure floor makes no convergence claim and
   consumes no +1-specific input; this claim is infrastructure about
   backward-tree geometry, equally true for the divergent-looking
   cousin.
5. **Real-y semantics.** The induction of Lemma H runs over REAL y —
   machine controls necessarily sample (integer y in the recursion
   control, grid points in the end-to-end check), and real-y coverage
   comes from the monotonicity structure (G_w, H^m, M^gamma all
   nondecreasing; the floor's jumps are at arrival points), not from
   sampling density. The evidence's end-to-end check therefore
   verifies the floor at ALL real x in its range via the
   arrival-point reduction, as in L40.
