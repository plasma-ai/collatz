---
name: theory/models_computation/L47_survival_sturmian_cocycle/_proof
desc: |
  Proof of L47 (survival Sturmian cocycle): the driving-word
  dichotomy from unique factorization, prefix monotonicity, the
  two-case appended-letter analysis yielding M_0/M_1, the encoding
  bridge from residue classes to parity words over Z, and the
  column-sum corollaries.
tags: []
sources: []
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T20:23:11Z
---

# theory/models_computation/L47_survival_sturmian_cocycle/_proof

[[theory/models_computation/L47_survival_sturmian_cocycle/_index|..]]

***

Notation as in the statement: T_{m,b} the shortcut map, nu_m(j) the
least a >= 0 with m^a > 2^j, a_j the ones-count of the length-j
prefix, excess e = a_j - nu_m(j), g_j the excess vector.

**Step 1 (driving word).** nu_m(1) = 1 since m^0 = 1 <= 2 < m.
Monotonicity of nu_m in j is clear from the definition. The step is
at most one: if m^a > 2^j then m^{a+1} > m 2^j >= 3 * 2^j > 2^{j+1},
so nu_m(j+1) <= nu_m(j) + 1. Jump characterization: write
A = nu_m(j), so m^A > 2^j. If m^A > 2^{j+1} then nu_m(j+1) = A
(minimality passes down from level j); otherwise m^A < 2^{j+1}
(equality is impossible: m is odd and A >= 1, so m^A is odd while
2^{j+1} is not -- unique factorization), and then nu_m(j+1) = A + 1.
So s_{j+1} = 1 exactly when 2^j < m^A < 2^{j+1}, i.e. when a power of
m lies in (2^j, 2^{j+1}); two such powers would have ratio >= m > 2,
exceeding the interval's ratio 2, so the power is unique. The
two-sided integer test 2^j < m^{nu_m(j)} and m^{nu_m(j) - 1} <= 2^j
certifies nu_m(j) exactly (membership plus minimality), and the
evidence asserts it at every level. The word s is by construction the
first-difference sequence of j -> nu_m(j) = floor(j log_m 2) + 1,
the characteristic Sturmian word of slope log_m 2: log_m 2 is
irrational, since m^a = 2^j holds only at (a, j) = (0, 0).

**Step 2 (prefix monotonicity).** Survival through level j + 1 is
the conjunction of the level-i conditions for i <= j and the
level-(j+1) condition, so every survivor of length j + 1 extends a
survivor of length j by one letter. The level-(j+1) census is
therefore a function of the level-j census and the appended letter
alone -- the recursion below is complete as well as sound.

**Step 3 (case analysis = the two matrices).** Let w survive through
j with excess e = a_j - nu_m(j) >= 0 and append the letter
x in {0, 1}. Then a_{j+1} = a_j + x, and survival at level j + 1
means a_j + x >= nu_m(j+1) = nu_m(j) + s_{j+1}, i.e.
e + x >= s_{j+1}; the new excess is e' = e + x - s_{j+1}. For x = 1
the inequality always holds (s_{j+1} <= 1); for x = 0 it holds iff
e >= s_{j+1}. Collecting contributions by e': when s_{j+1} = 0,
g_{j+1}(e) receives g_j(e) (from x = 0) and g_j(e-1) (from x = 1) --
the matrix M_0; when s_{j+1} = 1, g_{j+1}(e) receives g_j(e+1) (from
x = 0; the e = 0 stratum's 0-extension dies) and g_j(e) (from
x = 1) -- the matrix M_1. Both matrices are 0/1 bidiagonal and
mention neither m, nor j, nor b. Base case: at length 1,
nu_m(1) = 1; the word "1" has a_1 = 1 (survives, excess 0), the word
"0" has a_1 = 0 with m^0 = 1 < 2 (dies). Hence g_1 = (1, 0, 0, ...),
proving (ii).

**Step 4 (encoding bridge).** Fix a rig T_{m,b} with b odd. First,
parity words are class functions: for n == n' (mod 2^j), induction on
the step count shows the first j iterate parities coincide -- the
parity of n fixes the branch (mn + b is even for odd n since m and b
are odd), and T(n) - T(n') is (n - n')/2 or m(n - n')/2, so
T(n) == T(n') (mod 2^{j-1}); iterate. This is valid over all of Z.
Second, class -> word is injective level by level: the two lifts n
and n + 2^j of a class mod 2^j to classes mod 2^{j+1} satisfy
T^j(n + 2^j t) = T^j(n) + m^{a_j} t for t in {0, 1} (the same
induction tracking the exact remainder), and m^{a_j} is odd, so the
two lifts give the j-th iterate opposite parities -- distinct
length-(j+1) words. Injectivity between sets of equal finite size
2^k is bijectivity: classes mod 2^k biject with length-k parity
words. A class is never-dipped through level k precisely when its
word survives through level k (the survival condition of the
statement, per L21), so never-dipped classes biject with surviving
words and N_m(k) = sum_e g_k(e). The survival predicate mentions
only m and the word -- never b, never the class -- so the count is
the same for every odd b; this observation is sharpened into a
theorem on
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]]. This
proves (iii).

**Step 5 (corollaries).** Column sums: M_0 sends unit mass at e to
mass 2 (states e and e + 1); M_1 sends unit mass at e >= 1 to mass 2
(states e - 1 and e) and unit mass at e = 0 to mass 1 (state 0
only). Summing the recursion gives (iv)'s two sum identities: the
count doubles at non-jump levels and doubles minus the boundary mass
g_j(0) at jump levels. Support: a length-j word has a_j <= j, so
e <= j - nu_m(j). Top entry: the bound is attained exactly by the
all-ones word (a_j = j), which survives every level (m^j > 2^j for
m >= 3) and is the unique word with a_j = j, so
g_j(j - nu_m(j)) = 1. QED.

**Remark (what is deliberately not used).** Aperiodicity of s -- equivalently
irrationality of log_m 2 -- is used above only for the Sturmian designation
in (i); the counting content of (ii)-(iv) is exact combinatorics at every
finite level and does not use it. Consequences that do consume it (the growth
rate of N_m as a cocycle Lyapunov quantity, the nonexistence of a single
generating matrix) are downstream questions held by the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/_index|exact_rate]]
door, not assertions of this page.
