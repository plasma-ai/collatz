---
name: theory/wall/value_floors/L316_entry_germ_margin_law/_proof
desc: |
  Proof of L316 (entry-germ margin law): the slack decomposition
  (Lemma S), the germ ladder via the pole shift (Lemma G), and the
  backward integrality construction (Lemma B); the margin law by
  walking the germ down one letter at a time, the spectrum gap by
  the premium's monotonicity, and the scoped attainment by solving
  the completion congruence above its truncation.
tags: []
sources: []
created: 2026-07-23T22:25:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/value_floors/L316_entry_germ_margin_law/_proof

[[theory/wall/value_floors/L316_entry_germ_margin_law/_index|..]]

***

Notation as on the claim page: sign c in {+1, -1}, odd chain
v_j = (3 v_{j-1} + c)/2^{e_j} with e_j = v_2(3 v_{j-1} + c), partial
sums E_j = e_1 + ... + e_j (E_0 = 0), E = E_r, chain quantity
rho = sum_{j=0}^{r-1} 3^{r-1-j} 2^{E_j}, blind bar
bar_3(k) = 3^k - 2^k, germ d = v_2(v_0 + c).

**The any-root identity.** Unwinding v_j = (3 v_{j-1} + c)/2^{e_j}
gives 2^{E_j} v_j = 3^j v_0 + c sum_{i=0}^{j-1} 3^{j-1-i} 2^{E_i} by
induction on j: the base j = 0 is trivial, and multiplying the step
2^{e_{j+1}} v_{j+1} = 3 v_j + c by 2^{E_j} substitutes the inductive
display. At j = r this is 2^E v_r = 3^r v_0 + c rho. Note rho reads
E_0, ..., E_{r-1} only -- the last letter e_r enters E but never rho.

**Lemma S (slack decomposition).** Write s_j = E_j - j. Since every
e_i >= 1, the slacks satisfy 0 = s_0 <= s_1 <= ... <= s_{r-1}.
Substituting E_j = j + s_j termwise against the all-ones prefix
(whose rho is sum_j 3^{r-1-j} 2^j = 3^r - 2^r = bar_3(r), summing
the geometric series):

    rho = bar_3(r) + sum_{j=1}^{r-1} 3^{r-1-j} 2^j (2^{s_j} - 1),

every summand nonnegative. Hence rho >= bar_3(r), with equality iff
s_1 = ... = s_{r-1} = 0, i.e. iff e_1 = ... = e_{r-1} = 1. QED S.

**Lemma G (germ ladder).** Let v be odd with germ d = v_2(v + c) and
consider one step. The pole shift is the identity

    3v + c = 3(v + c) - 2c.

(i) If d >= 2 then 3(v + c) == 0 (mod 4) while 2c has valuation 1,
so v_2(3v + c) = 1: the step extracts exactly one halving. The
successor v' = (3v + c)/2 has germ
v_2(v' + c) = v_2((3v + c)/2 + c) = v_2((3(v + c) - 2c)/2 + c) =
v_2(3(v + c)/2) = d - 1. The germ walks down by exactly one per
step while it exceeds 1.
(ii) If d = 1, write v + c = 2u with u odd; then
3v + c = 6u - 2c = 2(3u - c), and 3u - c is even (u odd), so
v_2(3v + c) >= 2: at germ depth 1 the step extracts at least two
halvings. QED G.

**Theorem, clause (i) -- the margin law.** Case d >= r (including
the infinite germ at (c, v_0) = (-1, 1)): by Lemma G(i) the first
r - 1 steps each see a germ >= 2 (the germ starts >= r and falls by
one per step, staying >= 2 through step r - 1), so
e_1 = ... = e_{r-1} = 1; by Lemma S, rho = bar_3(r) exactly. Case
1 <= d <= r - 1: Lemma G(i) forces e_1 = ... = e_{d-1} = 1 and walks
the germ to exactly 1 before step d; Lemma G(ii) then forces
e_d >= 2. So s_j = 0 for j < d and s_j >= 1 for all j >= d (slack
monotonicity, Lemma S). In the slack decomposition the tail is
bounded below by taking 2^{s_j} - 1 >= 1 on j = d, ..., r - 1:

    rho - bar_3(r) >= sum_{j=d}^{r-1} 3^{r-1-j} 2^j
                    = 2^d sum_{i=0}^{r-d-1} 3^{r-d-1-i} 2^i
                    = 2^d bar_3(r-d).

For the first-slack law, look 2-adically at the decomposition: the
j = d summand is 3^{r-1-d} 2^d (2^{s_d} - 1), of valuation exactly d
(2^{s_d} - 1 is odd since s_d >= 1); every later summand carries
2^j with j > d, valuation strictly deeper. A sum of one term of
valuation d and terms of valuation > d has valuation exactly d:
v_2(rho - bar_3(r)) = d. Finally the equivalence: d >= r gives
equality by the first case, and d <= r - 1 gives
rho - bar_3(r) >= 2^d bar_3(r - d) > 0, so rho = bar_3(r) iff
d >= r. QED (i).

**Clause (ii) -- spectrum gap.** The premium as a function of d,
P(d) = 2^d (3^{r-d} - 2^{r-d}), satisfies
P(d)/P(d+1) = (3^{r-d} - 2^{r-d})/(2(3^{r-d-1} - 2^{r-d-1})) > 1
because 3^k - 2^k > 2(3^{k-1} - 2^{k-1}) reduces to 3^{k-1} > 0. So
P is strictly decreasing on 1 <= d <= r - 1 with minimum
P(r - 1) = 2^{r-1}(3 - 2) = 2^{r-1}. Any chain either rides the bar
(d >= r) or pays at least the least premium: rho is bar_3(r) or at
least bar_3(r) + 2^{r-1}. QED (ii).

**Lemma B (backward construction).** Given a word (e_1, ..., e_r)
of positive letters and a sign c with 3^r | 2^E - c rho (rho
computed from the word), set v_0 = (2^E - c rho)/3^r and suppose
v_0 >= 1. Claim: v_0 is odd and the c-chain from v_0 carries exactly
this word with v_r = 1. Define the suffix quantities
rho_i = sum_{j=i}^{r-1} 3^{r-1-j} 2^{E_j - E_i}, so rho_0 = rho,
rho_r = 0 (empty sum), and the recursion
rho_i = 3^{r-1-i} + 2^{e_{i+1}} rho_{i+1} holds; each rho_i with
i < r is odd (descending induction: rho_{r-1} = 1, and the recursion
adds an odd power of 3 to an even term). Set
v_i = (2^{E - E_i} - c rho_i)/3^{r-i}; then v_r = 1, and the
one-step relation 3 v_i + c = 2^{e_{i+1}} v_{i+1} follows by
expanding both sides over the common denominator 3^{r-i}: the
numerator of 3 v_i + c is
3 * 2^{E-E_i} - 3 c rho_i + c 3^{r-i}, and substituting
3 c rho_i = c 3^{r-i} + 3 c 2^{e_{i+1}} rho_{i+1} (the recursion
times 3c) leaves 3 * 2^{e_{i+1}} (2^{E-E_{i+1}} - c rho_{i+1}) =
2^{e_{i+1}} v_{i+1} 3^{r-i}. Integrality ascends the chain because
gcd(2, 3) = 1: v_0 is an integer by hypothesis; if v_i is an
integer then 2^{e_{i+1}} v_{i+1} = 3 v_i + c is one, so v_{i+1} --
whose defining fraction carries only a 3-power denominator -- lies
in Z[1/2] and in Z[1/3], hence in Z. Positivity ascends the same
way (3 v_i + c > 0 when v_i >= 1). Each v_i with i < r is odd: its
numerator is even minus odd (2^{E-E_i} is even because
E - E_i >= e_{i+1} >= 1, and c rho_i is odd), and dividing by the
odd 3^{r-i} preserves oddness. Finally, v_{i+1} odd in
3 v_i + c = 2^{e_{i+1}} v_{i+1} pins the extraction:
v_2(3 v_i + c) = e_{i+1} exactly, so the full-extraction chain from
v_0 carries precisely the given word and ends at v_r = 1. QED B.

**Clause (iii) -- scoped attainment.** Fix a cell (c, r, d),
1 <= d <= r - 1, and take the attainer word

    (e_1, ..., e_r) = (1^{d-1}, 2, 1^{r-1-d}, e_r),

whose slacks are s_j = 0 for j < d and s_j = 1 for d <= j <= r - 1;
its rho is rho_d := bar_3(r) + 2^d bar_3(r - d) exactly (the slack
decomposition with 2^{s_j} - 1 = 1 on the tail). rho_d is odd
(v_2(rho_d - bar_3(r)) = d >= 1 while bar_3(r) is odd) and coprime
to 3 (rho == 2^{E_{r-1}} (mod 3), nonzero). The completion
congruence 2^E == c rho_d (mod 3^r) is solvable in E and its
solutions form one residue class modulo ord(2 mod 3^r): 2 is a
primitive root modulo 3^r for every r >= 1 (ord(2 mod 9) = 6 =
phi(9), and for odd p a primitive root modulo p^2 is a primitive
root modulo every p^k; machine-checked directly in evidence,
ord(2 mod 3^r) = 2 * 3^{r-1} for r <= 12), so the solution class
has modulus 2 * 3^{r-1} -- infinitely many E at exact spacing
2 * 3^{r-1}. For
every solution E large enough that v_0 = (2^E - c rho_d)/3^r >= 1,
Lemma B yields an INTO-1 chain carrying the attainer word, whose rho
is rho_d exactly and whose germ is exactly d: the word forces s_d = 1
via e_d = 2, and by the margin law's first-slack clause (applied to
the constructed chain) v_2(rho_d - bar_3(r)) = d reads the germ back.
THE TRUNCATION IS EXACT. First, every attainer of the cell -- any
INTO-1 chain with germ exactly d and rho = rho_d -- carries exactly
the attainer word in its first r - 1 letters: germ d forces
s_j = 0 for j < d and s_j >= 1 for j >= d (the margin law's
walk), and equality rho - bar_3(r) = sum_{j=d}^{r-1} 3^{r-1-j} 2^j
then forces every 2^{s_j} - 1 = 1, i.e. s_j = 1 on d <= j <= r - 1
(each term is >= its target termwise, so equality is termwise).
Hence E_{r-1} = (r - 1) + 1 = r, and E = r + e_r >= r + 1 because
the last letter is at least 1: the lower threshold is forced by
arity, not observed. Conversely, every class solution
E >= r + 1 with a positive root is inhabited: set e_r = E - r >= 1
to complete the word; on the minus sign
v_0 = (2^E + rho_d)/3^r is a positive integer for every class
member, and on the plus sign v_0 = (2^E - rho_d)/3^r is one
exactly when 2^E > rho_d (a positive integer is >= 1); Lemma B
then builds the chain, and the first-slack law reads the germ
back as exactly d (rho_d != bar_3(r), so the constructed chain's
germ d' satisfies v_2(rho_d - bar_3(r)) = d' = d). So the
attainer E-set is EXACTLY the congruence class truncated below by
E >= r + 1 and, on the plus sign, by 2^E > rho_d -- for every r,
both signs. The sub-threshold class solutions that occur in the
excluded region form two algebraic families, each visibly
chain-free. Plus family, cell d = r - 2 (r >= 3): here
rho_d = bar_3(r) + 2^{r-2} bar_3(2) = 3^r - 2^r + 5 * 2^{r-2} =
3^r + 2^{r-2}, so 2^{r-2} == rho_d (mod 3^r) -- the class solution
E = r - 2 -- with root v_0 = (2^{r-2} - rho_d)/3^r = -1: no
positive root, no chain. Minus family, cell d = r - 1: here
rho_d = bar_3(r) + 2^{r-1} bar_3(1) = 3^r - 2^{r-1}, so
2^{r-1} + rho_d = 3^r and E = r - 1 solves the completion
congruence, with root
v_0 = (2^{r-1} + rho_d)/3^r = 1 -- the pole, whose germ
v_2(1 - 1) is infinite, not r - 1: the chain from 1 carries the
all-ones word, not the attainer word (arity already excludes it:
E = r - 1 < r + 1 admits no last letter). At r = 3 these two
families are the instances (+1, 3, 1) at E = 1 and (-1, 3, 2) at
E = 2; in the machine-checked range (r <= 20, both signs, all
cells) they are the only sub-threshold class solutions.
Infinitude and spacing are the class's own: infinitely many
members survive the truncation, at exact spacing 2 * 3^{r-1}. QED
(iii).

**Clause (iv) -- sign covariance.** Every display above is written
in the sign parameter c: the pole shift 3v + c = 3(v + c) - 2c, the
any-root identity, the slack decomposition, and Lemma B never choose
a sign. The minus instance reads the germ at
d = v_2(v_0 - 1), with the pole v_0 = 1 carrying infinite germ. No
clause distinguishes the signs, so no clause is a kill: what
separates 3n+1 from 3n-1 is not the margin law but the sign of the
INTO-1 margin 2^E - 3^r v_0 = c rho, which is the subject of the
oriented positivity cap on
[[theory/wall/value_floors/L317_band_window_floor/_index|L317]]. QED (iv).
