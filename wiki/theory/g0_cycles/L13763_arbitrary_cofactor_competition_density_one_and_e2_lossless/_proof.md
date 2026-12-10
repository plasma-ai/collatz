---
name: theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_proof
desc: |
  Proof of L13763: exact e = 2 lossless reduction to e' = 1, 2-adic residue test
  and all-e exhaustion at N = 87, 2795, 5055, 7567, exact w-disjoint
  Bernoulli(2^(-w)) joint law and density-1 excess M_1(N) >= N + d, fixed t = 5
  logarithmic competitor, and infinite primitive t = 1 Hensel family with e = 1
  endpoint exclusion strip.
tags: []
sources: []
created: 2026-12-10T07:19:10Z
updated: 2026-12-10T07:19:10Z
---

# theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_proof

[[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|..]]

***

The proof is completely self-contained and uses no other claim card. All finite
exact computations are executed deterministically in
[evidence/main.py](evidence/main.py).

## Preliminaries: Exact double-block congruence and baseline

For odd $t > 0$ and $a \ge 1$, starting at $x = 2^a t - 1$, each shortcut odd
step $T(z) = (3z + 1)/2$ satisfies $T(z) + 1 = \frac{3}{2}(z + 1)$. Hence $a$
odd steps reach the even peak $3^a t - 1$. Putting $e := v_2(3^a t - 1) \ge 1$
and $y := (3^a t - 1)/2^e$ (odd) executes $\operatorname{Run}(a, e)$ from $x$
to $y$. Putting $b := v_2(y + 1) \ge 1$ and $u := (y + 1)/2^b$ (odd) gives
$y = 2^b u - 1$, and $3^b u - 1$ is positive even, so $f := v_2(3^b u - 1) \ge 1$
completes a connected double block
$\operatorname{Run}(a, e) \to \operatorname{Run}(b, f)$ satisfying

$$
3^a t + (2^e - 1) = 2^{e + b} u.
$$

**Baseline $M_1(N) \ge N$ ($N \ge 2$).** Let $a$ be the largest odd integer
$\le N$ (so $a \in \{N - 1, N\}$ and $a \ge 1$) and take $t = 1$. Since $a$ is
odd, $3^a \equiv 3 \pmod 8$, giving $3^a - 1 \equiv 2 \pmod 8$ (so $e = 1$)
and $y + 1 = (3^a + 1)/2 \equiv 2 \pmod 4$ (so $b = 1$). Then
$2^a t = 2^a \le 2^N$ and $a + b = a + 1 \ge N$, so $M_1(N) \ge N$.

**Exact excess test.** Fix $N \ge 2$, $e \ge 1$, excess $d \ge 1$, and
$a \in \{1, \dots, N\}$, setting $j := N - a \in \{0, \dots, N - 1\}$. Writing
$[r]_m \in \{0, \dots, m - 1\}$ for the least nonnegative residue modulo $m$,
there exists a connected double block with first fall $e$, first rise $a$,
starting ceiling $2^a t \le 2^N$, and score $a + b \ge N + d$ (equivalently
$b \ge j + d \ge 1$) if and only if

$$
t_0 := \bigl[(1 - 2^e) 3^{j - N}\bigr]_{2^{j + d + e}} \le 2^j. \tag{1}
$$

Indeed, $3^a t + (2^e - 1) \equiv 0 \pmod{2^{j + d + e}}$ is equivalent to
$t \equiv t_0 \pmod{2^{j + d + e}}$ (since $a = N - j$ and $3$ is odd). Because
$j + d + e \ge 2$, $(1 - 2^e) 3^{-a}$ is odd, so $t_0$ is positive and odd; in
particular $t_0 \le 2^j$ holds at $j = 0$ iff $t_0 = 1$, and at $j \ge 1$ iff
$t_0 < 2^j$. Whenever (1) holds, $t := t_0$ satisfies $2^a t \le 2^N$ and
$3^a t - 1 \equiv -2^e \pmod{2^{j + d + e}}$; since $j + d \ge 1$, we have
$e + 1 \le j + d + e$, forcing $v_2(3^a t - 1) = e$ *exactly* and
$b_{\mathrm{act}} = v_2((3^a t - 1)/2^e + 1) \ge j + d$, hence
$a + b_{\mathrm{act}} \ge N + d$. Conversely, any valid witness with
$2^a t \le 2^N$, exact fall $e$, and $b \ge j + d$ satisfies
$t \equiv t_0 \pmod{2^{j + d + e}}$ and $1 \le t \le 2^j < 2^{j + d + e}$,
forcing $t = t_0 \le 2^j$.

## Proof of Clause (a): Exact $e = 2$ lossless reduction theorem

Let $\operatorname{Run}(a, 2) \to \operatorname{Run}(b, f)$ be any connected
double block with odd $t, u > 0$, $2^a t \le 2^N$, and master equation
$3^a t + 3 = 2^{b + 2} u$. Since $a \ge 1$, $3$ divides $3^a t + 3 = 2^{b + 2} u$,
so $3 \mid u$. Set $u' := u / 3$, which is a positive odd integer.

- **Case $a \ge 2$.** Dividing the master equation by $3$ yields
  $3^{a - 1} t + 1 = 2^{b + 2} u' = 2^{1 + (b + 1)} u'$, so
  $3^{a - 1} t - 1 = 2(2^{b + 1} u' - 1)$. Since $b + 1 \ge 2$,
  $y' := 2^{b + 1} u' - 1$ is odd and positive, hence $v_2(3^{a - 1} t - 1) = 1$
  and $v_2(y' + 1) = b + 1$. Taking $x' := 2^{a - 1} t - 1$ yields a valid
  first-fall-$1$ double block
  $\operatorname{Run}(a - 1, 1) \to \operatorname{Run}(b + 1, f')$ with
  identical score $(a - 1) + (b + 1) = a + b$ and strictly smaller ceiling
  $x' + 1 = 2^{a - 1} t \le 2^{N - 1} < 2^N$. Hence $a + b \le M_1(N - 1) \le M_1(N)$.
- **Case $a = 1$.** Dividing $3t + 3 = 2^{b + 2} u$ by $3$ gives
  $t + 1 = 2^{b + 2} u' \ge 2^{b + 2}$. On the other hand, $2 t = 2^1 t \le 2^N$
  and oddness of $t$ force $t \le 2^{N - 1} - 1$, so $t + 1 \le 2^{N - 1}$.
  Thus $2^{b + 2} \le 2^{N - 1}$, forcing $N \ge 4$, $b \le N - 3$, and
  $a + b \le N - 2 < N \le M_1(N)$.

In both cases $a + b \le M_1(N)$, so $M_2(N) \le M_1(N)$ for every $N \ge 2$.
Every strict obstruction $M(N) > M_1(N)$ must therefore occur at some $e \ge 3$.

## Proof of Clause (b): Primitive obstructions and exact all-$e$ maxima

**(b1) $N = 87$ witness and exhaustive $[2, 94]$ census.**
For $N = 87$, direct exact arithmetic in [evidence/main.py](evidence/main.py)
executes all $61 + 4 + 34 + 2 = 101$ shortcut steps from
$x = 2^{61} \cdot 46399339 - 1 \in (2^{86} - 1, 2^{87})$ through
$y = 2^{34} u - 1$ ($u = 21466858634969815377037653$) to
$z = (3^{34} u - 1)/4$, confirming $\operatorname{Run}(61, 4) \to \operatorname{Run}(34, 2)$
with score $95$, $3 \nmid t$, $\gcd(t, u) = 1$, and $15 \nmid u$. Testing (1)
at $e = 1, d = 5$ (score $92$) across all $1 \le a \le 87$ returns false at
every $a$, certifying $M_1(87) \le 91$, while $a = 42, b = 49, t = 28450176007399$
attains $M_1(87) = 91$.

For every $N \in [2, 94]$, exact binary search over $S$ using (1) (splitting
all $e$ into $1 \le e \le j$ and the unique $e > j$ candidate below) computes
exact $M_1(N)$ and $M(N)$. Exactly `30` of the `93` cutoffs have $M(N) > M_1(N)$;
every one of the `30` winning witnesses has $e \ge 3$, $3 \nmid t$,
$\gcd(t, u) = 1$, and $(2^e - 1) \nmid u$, with maximum loss `5` at $N = 12$
(`Run(12, 4) -> Run(6, 1)`, $t = 1, u = 519$, `18` vs `13`) and $N = 48$
(`Run(36, 5) -> Run(20, 1)`, $t = 3089, u = 13817618144525$, `56` vs `51`).

**(b2) Exact unrestricted all-$e$ maxima at $N = 2795, 5055, 7567$ and $[2, 4096]$ census.**
At each of the four large cutoffs $N \in \{2795, 5055, 7567, 27693\}$, the
unique residue $t_0$ from (1) at the stated $(a, e, d)$ directly verifies exact
first fall $e$, exact second rise $b = j + d$, $2^a t_0 \le 2^N$, $3 \nmid t_0$,
$\gcd(t_0, u) = 1$, and $(2^e - 1) \nmid u$. Exact evaluation of (1) for $e = 1$
across all $0 \le j < N$ (multiplying $[-3^{-N}]$ iteratively by $3$) certifies
exact $M_1(N)$: `2803` at `2795`, `5065` at `5055`, `7579` at `7567`, and
`27711` at `27693`.

To certify that NO first fall $e \in \mathbb{Z}_{\ge 1}$ (arbitrarily large)
exceeds the claimed score $M(N)$ at $N \in \{2795, 5055, 7567\}$, put
$d := M(N) - N + 1 \in \{20, 23, 25\}$. For each $a \in \{1, \dots, N\}$ with
$j := N - a$, compute $v := [3^{-a}]_{2^{3N + d + 2}}$ iteratively and split
all $e \in \mathbb{Z}_{\ge 1}$ exhaustively into two disjoint ranges:

1. **$1 \le e \le j$** (empty when $j = 0$): Here $e + d \ge 21 \ge 12$ and
   $j + e + d \le 2N + d < 3N + d + 2$. Write $v = L + 2^j H$ and
   $2^e v = L' + 2^j H'$ with $0 \le L, L' < 2^j$ and $H' = \lfloor v / 2^{j - e} \rfloor$.
   Then $v - 2^e v = (L - L') + 2^j(H - H')$, so bits $[j, j + 11]$ of
   $[v - 2^e v]_{2^{j + e + d}}$ equal $(H - H' - \beta) \bmod 4096$ with borrow
   $\beta \in \{0, 1\}$. Since any hit (1) has $t_0 < 2^j$, all $e + d \ge 12$
   bits starting at bit $j$ must vanish, forcing $(H - H') \bmod 4096 \in \{0, 1\}$.
   This 12-bit screen has zero false negatives, and every passing pair $(a, e)$
   is checked by the exact full modular comparison
   $[(1 - 2^e) v]_{2^{j + e + d}} > 2^j$.
2. **ALL $e \ge j + 1$ (up to $\infty$):** If $v_2(3^a t - 1) = e \ge j + 1$,
   then $3^a t \equiv 1 \pmod{2^{j + 1}}$, forcing $t \equiv v \pmod{2^{j + 1}}$.
   Because $1 \le t \le 2^j < 2^{j + 1}$, *at most one* positive odd integer —
   namely $t := [v]_{2^{j + 1}}$ — can realize any first fall $e > j$. Whenever
   $t \le 2^j$, computing `peak = 3^a * t - 1`, exact $e = v_2(\mathrm{peak})$,
   and exact $b = v_2((\mathrm{peak} / 2^e) + 1)$ certifies directly that
   $e \le j$ or $b < j + d$.

Both ranges are empty at $(2795, 20)$, $(5055, 23)$, and $(7567, 25)$,
certifying the exact unrestricted maxima $M(2795) = 2814$, $M(5055) = 5077$,
and $M(7567) = 7591$.

Finally, for $2 \le N \le 4096$ and $e \in \{1, 3, 4, 5\}$, bit-parallel
evaluation of (1) over $1 \le d \le 34$ (using binary-doubling AND masks on the
bitwise complement of $(1 - 2^e)[3^{-a}]$ to detect zero windows $[j, j + e + d - 1]$
for $j \ge 1$, with $j = 0$ tested directly via $(w - 1) \equiv 0 \pmod{2^{e + d}}$)
confirms an empty mask at $d = 34$ (bounding all larger $d$ by monotonicity)
and records `3240` ties and `855` strict wins for $e \in \{3, 4, 5\}$ over
$e = 1$, certifying at least `855` failures $M(N) > M_1(N)$ in $[2, 4096]$.

## Proof of Clause (c): Natural density-one excess and fixed $t = 5$ bound

**(c1) Exact $w$-disjoint Bernoulli law and natural density $1$.**
First note by induction that $\operatorname{ord}_{2^k}(3) = 2^{k - 2}$ for
every $k \ge 3$: $v_2(3^2 - 1) = 3$, and for $i \ge 1$ we have
$3^{2^i} \equiv 1 \pmod 8$, so $3^{2^i} + 1 \equiv 2 \pmod 8$ has $2$-adic
valuation $1$, giving $v_2(3^{2^{i + 1}} - 1) = v_2(3^{2^i} - 1) + 1$. Hence
$\langle 3 \rangle \bmod 2^k$ has cardinality $2^{k - 2}$ and equals the full
subgroup $\{u \in (\mathbb{Z}/2^k \mathbb{Z})^\times : u \equiv 1, 3 \pmod 8\}$.

Fix $d \ge 1$, set $w := d + 1$, and pick $s \ge 1$ indices
$3 \le j_1 < \dots < j_s$ with $j_{i + 1} \ge j_i + w$. Let $N$ vary uniformly
over one complete period $P := 2^{j_s + w - 2}$ translated strictly past $j_s$
(so $a = N - j_i \ge 1$ for every $i$). Then
$Z := [-3^{-N}]_{2^{j_s + w}}$ is uniformly distributed over the negative coset
$\{z \in [0, 2^{j_s + w}) : z \equiv 5, 7 \pmod 8\}$. Because $j_1 \ge 3$,
conditioning on $Z \bmod 2^{j_i}$ fixes $Z \bmod 8$, so all $2^w$ lifts of
$Z \bmod 2^{j_i}$ to $Z \bmod 2^{j_i + w}$ are equiprobable. Multiplying by the
odd integer $3^{j_i}$ bijects these $2^w$ lifts onto the $2^w$ lifts of
$[3^{j_i} Z]_{2^{j_i}} \in [1, 2^{j_i} - 1]$ modulo $2^{j_i + w}$. Exactly one
such lift lies in $[1, 2^{j_i}]$ (equality at $2^{j_i}$ is impossible by
oddness), giving $\Pr(I_i(N) = 1 \mid Z \bmod 2^{j_i}) = 2^{-w}$. Because
$j_{i - 1} + w \le j_i$, the indicators $I_1(N), \dots, I_{i - 1}(N)$ are
deterministic functions of $Z \bmod 2^{j_i}$. By induction on $i$,
$(I_1(N), \dots, I_s(N))$ are exact independent $\mathrm{Bernoulli}(2^{-w})$
variables over the period $P$.

Whenever $I_i(N) = 1$, (1) holds at $(j_i, e = 1, d)$, so $M_1(N) \ge N + d$.
Therefore the upper natural density of $\{N \ge 2 : M_1(N) < N + d\}$ is at
most $(1 - 2^{-w})^s$ for every $s \ge 1$. Letting $s \to \infty$ proves that
$\{N \ge 2 : M_1(N) \ge N + d\}$ has natural density $1$.

For the quantitative shell law, fix $\xi > 0$ and consider the dyadic shell
$2^L \le N < 2^{L + 1}$ with $L$ large enough that
$d := d(L) = \lfloor \log_2 L - (1 + \xi)\log_2\log_2 L \rfloor \ge 1$. Put
$w := d + 1$, $s := \lfloor (L - 3)/w \rfloor$, and
$j_i := 3 + (i - 1) w$ ($1 \le i \le s$). Then $j_s + w = 3 + s w \le L$, so
the joint period $P = 2^{j_s + w - 2} \le 2^{L - 2}$ divides $2^L$ exactly, and
every $N \in [2^L, 2^{L + 1})$ satisfies $N \ge 2^L > L > j_s$. Hence the exact
fraction of $N \in [2^L, 2^{L + 1})$ failing $M_1(N) \ge N + d(L)$ is at most

$$
(1 - 2^{-w})^s \le \exp(-s 2^{-w}).
$$

Since $w \le \log_2 L - (1 + \xi)\log_2\log_2 L + 1$, we have
$2^{-w} \ge (\log_2 L)^{1 + \xi} / (2 L)$ while
$s = (1 + o(1)) L / \log_2 L$, so $s 2^{-w} \gg (\log_2 L)^\xi \to \infty$ as
$L \to \infty$. Thus the exceptional fraction on $[2^L, 2^{L + 1})$ tends to
$0$. For any cutoff $X \in [2^L, 2^{L + 1})$, bounding the exceptions in
$[2^L, X]$ by the exceptions in $[2^L, 2^{L + 1})$ and summing geometric shells
below $2^L$ shows that the exceptional proportion in $[2, X]$ tends to $0$ as
$X \to \infty$.

**(c2) Fixed $t = 5$ infinitely-often logarithmic bound.**
Since $-5^{-1} \equiv -5 \equiv 3 \pmod 8$, for every integer $k \ge 3$ the
residue $[-5^{-1}]_{2^k}$ lies in $\langle 3 \rangle \bmod 2^k$, yielding a
unique odd integer $a_k \in (0, 2^{k - 2})$ with
$5 \cdot 3^{a_k} + 1 \equiv 0 \pmod{2^k}$. Because no fixed positive integer
$5 \cdot 3^a + 1$ is divisible by arbitrarily large powers of $2$,
$a_k \to \infty$ as $k \to \infty$. Setting $N_k := a_k + 3$ gives
$2^{a_k} \cdot 5 < 2^{a_k + 3} = 2^{N_k}$, exact first fall
$v_2(5 \cdot 3^{a_k} - 1) = 1$ (as $5 \cdot 3^{a_k} - 1 \equiv -2 \pmod 8$),
and actual second rise $b \ge k - 1$. Therefore

$$
M_1(N_k) - N_k \ge (a_k + k - 1) - (a_k + 3) = k - 4 > \log_2(a_k) - 2 = \log_2(N_k - 3) - 2
$$

since $a_k < 2^{k - 2}$ implies $k - 2 > \log_2 a_k$.

## Proof of Clause (d): Infinite primitive $t = 1$ Hensel family and exclusion strip

**(d1) $2$-adic trichotomy and infinite $t = 1, e \ge 3$ family.**
If $e = 1$ and $b \ge 2$, then $3^a t + 1 \equiv 0 \pmod 8$; at $t = 1$,
$3^a + 1 \equiv 2, 4 \pmod 8$, so no $t = 1$ witness exists. Conversely, for
every $e \ge 3$ and $b \ge 1$, $1 - 2^e \equiv 1 \pmod 8$ lies in the subgroup
$\langle 3 \rangle \bmod 2^{e + b}$ of order $2^{e + b - 2}$. Hence there is a
unique even integer $a \in (0, 2^{e + b - 2})$ (nonzero since
$1 - 2^e \not\equiv 1 \pmod{2^{e + 1}}$) such that
$3^a + (2^e - 1) \equiv 0 \pmod{2^{e + b}}$. Writing
$3^a + (2^e - 1) = 2^{e + b_{\mathrm{act}}} u$ with $u$ odd and
$b_{\mathrm{act}} \ge b$, we have $v_2(3^a - 1) = e$ exactly, $t = 1$
($3 \nmid t$, $\gcd(t, u) = 1$), and $(2^e - 1) \nmid u$: indeed, any common
divisor of $2^e - 1$ and $u$ divides $3^a$, whereas $2^e - 1 \equiv 7 \pmod 8$
and every divisor of $3^a$ is a power of $3$, congruent to $1$ or $3 \pmod 8$.
Taking $N := a$ gives $2^a \cdot 1 = 2^N$ and $M_e(N) - N \ge b_{\mathrm{act}} \ge b$.
Since $a \to \infty$ as $b \to \infty$ (no fixed $3^a + 2^e - 1$ is divisible by
arbitrarily high powers of $2$), there are infinitely many $b$ where $a$ jumps
into $(2^{e + b - 3}, 2^{e + b - 2})$ (as $a$ cannot stay below $2^{e + b - 3}$
when $b$ increases past $v_2(3^a + 2^e - 1) - e$), yielding
$b > \log_2 N - e + 2$ infinitely often.

**(d2) Exact $e = 1$ competitor exclusion strip.**
Suppose $e \ge 3$, $c := 2^e - 1$, $b \ge 1$, and
$3^N \equiv -c \pmod{2^{e + b}}$. Let an $e = 1$ double block at first rise $a$
($j := N - a \in [0, N - 1]$) and odd $t \le 2^j$ achieve score
$a + b' \ge N + b$, so $3^{N - j} t + 1 \equiv 0 \pmod{2^{j + b + 1}}$.
Multiplying by $3^j$ gives $3^N t \equiv -3^j \pmod{2^{j + b + 1}}$, and
substituting $3^N \equiv -c \pmod{2^{e + b}}$ yields

$$
c t \equiv 3^j \pmod{2^{\min(e + b,\, j + b + 1)}}.
$$

If both positive integers $c t$ and $3^j$ were strictly less than
$2^{\min(e + b, j + b + 1)}$, they would be equal, forcing $c \mid 3^j$, which
is impossible since $c = 2^e - 1 \equiv 7 \pmod 8$ while every divisor of $3^j$
is $1$ or $3 \pmod 8$. Since $t \le 2^j$, it follows that
$\max(3^j, c 2^j) \ge \max(3^j, c t) \ge 2^{\min(e + b, j + b + 1)}$. For the
second inequality, $2^{j + b + 1} \mid (3^{N - j} t + 1)$ gives
$2^{j + b + 1} \le 3^{N - j} t + 1 \le 3^{N - j} 2^j + 1$; dividing by $2^j$
gives $3^{N - j} + 2^{-j} \ge 2^{b + 1}$.

Now assume $b \ge e$:

- If $0 \le j \le b / \theta$, then $3^j \le 2^b < 2^{b + 1} \le 2^{\min(e + b, j + b + 1)}$.
  Also $j \le b / \theta < b$ gives $c 2^j < 2^{e + j} < 2^{e + b}$, and
  $c < 2^e \le 2^b < 2^{b + 1}$ gives $c 2^j < 2^{j + b + 1}$, contradicting
  $\max(3^j, c 2^j) \ge 2^{\min(e + b, j + b + 1)}$. Hence $N - a = j > b / \theta$.
- If $a = N - j \le b / \theta$, then $3^a + 2^{-j} \le 2^b + 1 < 2^{b + 1}$,
  contradicting $3^{N - j} + 2^{-j} \ge 2^{b + 1}$. Hence $a > b / \theta$.

Thus every competing $e = 1$ double block with $b \ge e$ lies strictly in the
middle strip $b / \theta < a < N - b / \theta$.
