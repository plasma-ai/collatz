---
name: theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_proof
desc: |
  Proof of L13714: exact strip Lyapunov exponents and residue-multiplicity
  barrier, 9,797,952-digit CF cylinder (C = 21) and terminal spread S > 2^248764,
  deterministic backward signed-difference sieve for full-window S > 3.83525 and
  ceiling-breaking final interval S > 3.836307, all-alphabet z > 2^72 CRT join,
  and zero-gap binary sixfold/eightfold certificates.
tags: []
sources: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T15:11:51Z
---

# theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_proof

[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|..]]

***

## Proof of Clause (a): Exact strip Lyapunov exponents and endpoint multiplicity

1. **(a1):** Putting $W = \log_2 S = 1 + h$ ($0 \le h \le 1$), the exact
   $L$-step averaged strip entropy is $c_L = h - (1 - 1/L)(1 - p)(h - p)_+$.
   On $p \le h \le 1$, the positive weight vector $v = (2, 1)$ on
   $[1 - h, 1 - p)$ and $\mathbf{1}$ elsewhere attains equality identically,
   yielding $\Lambda_{\mathrm{all}}(S) = p(1 + h - p)$ and exact strip ceiling
   $S_{\mathrm{crit}}^{\mathrm{all}} = 2^{p + \theta / (2 p)} = 3.836306920030330...$.
2. **(a2):** On binary words ($\{1, 2\}$), admissible-entrance telescoping
   ($d = 180$ on $364$ atoms) pins the unique crossing
   $\Lambda_{\mathrm{bin}}(S) = \theta/2$ inside $(m/10^{28}, (m + 1)/10^{28})$
   with $m = 63873322829228203795060653220$.
3. **(a3):** For $W < 2$, projection to backward residues modulo $3^k$ is
   injective because $2^e x \equiv q \pmod 3$ fixes the parity of $e$ among at
   most two consecutive integers. At arbitrary width $W$,
   $0 < A_k = \sum_{i = 1}^k 3^{i - 1} 2^{E_k - E_i} \le k 2^W 3^{k - 1}$ and
   $(E_k, A_k)$ recovers the word uniquely via $A_i - 3^{i - 1} = 2^{e_i} A_{i - 1}$,
   giving multiplicity $O_W(k)$ per residue class modulo $3^k$, which cannot
   lower $\Lambda$.

## Proof of Clause (b): Doubled CF cylinder ($C = 21$) and terminal spread $S > 2^{248764}$

1. **(b1):** Exact half-GCD + unit-determinant certification verifies all
   `9,797,952` partial quotients of $\theta$ up to denominator bit length
   `16,777,276` (last upper convergent $\le 2^{16,777,216}$ at index
   `9,797,919` with `16,777,212` bits). The maximum even-index partial
   quotient (the only digits following upper convergents) is `4,321,286`
   (index `9,436,842`), giving
   $[u(a - u\theta)]^{-1} < 4321288 < 3 \ln 2 \cdot 2^{21}$ and hence
   $z < 2^{21} u^2$ for all $2 \le u \le 2^{16,777,216}$.
2. **(b2):** At $N = 2^{16,777,216}$, the convergent $a/b$ at index `153,113`
   has `b.bit_length() == 262,207`, $32 \cdot 2^{262144} < b < 2^{262272}$,
   $|b\theta - a| < 1/b$, and $\lfloor 1024\{b N\theta\} \rfloor = 97$. For
   $0 \le j \le 2^{262144}$,
   $\|(N - j)\theta\| \ge \|b(N - j)\theta\| / b > (97/1024 - 1/32)/b > 1/(32 b)$,
   giving $z < 16 b u$. Assuming $S \le 2^w$ ($w = 248764$), $K \le q S z$,
   and $q \le K^{1/65536}$ yields
   $\log_2(q S z) \le T := (B + B/64 + 132 + w)\frac{65536}{65535}$
   ($B = 16,777,216$) and $E_k \le k\theta + w + 1$ for
   $k = \lceil \log_3(q S z) \rceil$. Weighting each valuation $e \ge 1$ by
   $(3/8)^e$ (sum $3/5$, $A = \log_2(8/3)$, $c = \theta A + \log_2(3/5) > 0$)
   gives $\log_2 K \le (1 + T/\theta) c + (w + 1) A < 16,777,214 < 16,777,215 \le \log_2 K$,
   contradiction.

## Proof of Clause (c): Deterministic backward signed-difference sieve

For $S \le 4$ on integer cycles, rank rotation gives
$2^{m_i} Y_{i + 1} = 3 Y_i + 2^{b_i}$ ($b_i \in \{0, 1\}$,
$e_i = m_i + b_{i + 1} - b_i \ge 1$). Inside a trimmed phase cell $[l, h)$ of
reference slope $P/Q = 38297853692 / 65470613321$ with $P_t$ legal forward
level paths and $K(h - l - 2) > Q(P_t + 2)$, two ranks share the same forward
path, so their positive central difference is $\Delta_0 = 2^E \ell$ with
$1 \le \ell \le L := \lfloor D_0(z(P_t + 1)/K + K)/(5 \cdot 2^E) \rfloor$
($D_0 = 10$ if $2 h \le Q$, else $14$). Subtracting along common backward
wraps gives the deterministic backward signed-difference recurrence

$$
v = 2^{m_i} \Delta_{i + 1},
\qquad d_i = (v + 1) \bmod 3 - 1 \in \{-1, 0, +1\},
\qquad \Delta_i = (v - d_i) / 3,
$$

where $d_i = 2^{b'_i} - 2^{b_i}$ must vanish at every forced single-level step
($r_i \ge F$) and satisfy $d_i d_{i + 1} \ge 0$ across every nonwrap
($m_i = 1$). Reducing $\Delta_0 \equiv 2^E \ell \pmod{3^g}$ preserves all $g$
tested digits.

- **(c1)–(c2):** With $C = 21$ from Clause (b1), the averaged strip bound at
  $S_0 = 3.83525$ covers all rationals ($e = 1/65536$) for $H \ge 75477$ and
  generic integers ($z < 0.71 K^2$) for $H \ge 35020$. For $H < 75477$,
  $q \ge 5$ contradicts $q^{65535} < 2^{22} u^2 < 5^{65535}$, forcing $q = 1$,
  and Clause (d1) ($z > 2^{72}$) eliminates generic $K < 2^{35}$. Exhaustive
  signed-difference certification across all `57,079` remaining cases
  (`34,985` generic dyadic intervals + `22,094` upper convergents, max
  `L = 2,684,498`, max rejection depth `135`) leaves `0` survivors, and
  likewise on the four progressive windows ($4, 3.90, 3.85, 491/128$).
- **(c3):** Because the last upper convergent $\le 2^{16,777,216}$ has
  `16,777,212` bits, $[2^{16,777,215}, 2^{16,777,216}]$ contains zero upper
  convergents ($z < 0.71 K^2$). At $S_0 = 3.836307$, the single parameter
  tuple $(R, g, t, F, l, h, E) = (22715113924, 360, 21170459, 61523925363, 22715111282, 22715114290, 33554385)$
  gives $L = 2,832,622$, and every $1 \le \ell \le L$ is rejected (`max_dep = 108`).

## Proof of Clause (d): All-alphabet $z > 2^{72}$ and binary sixfold/eightfold

1. **(d1):** Direct iteration eliminates odd $3 \le z < 2^{24}$ at
   $4214/1000 > S_*$. A two-limb `uint64` CRT join at $21/5$
   ($g = 30, t = 31, H = 72$; `52,907,904` distinct mod-$3^{30}$ residues,
   `97,755,747` joined candidates, `0` survivors) proves $z > 2^{72}$ at
   $21/5$, and exact drift check lifts the threshold to
   $S_* = 268435456 / 63701235$. The determinant-$1$ Farey bracket
   $103768467013/65470613321 < \theta < \theta + 1/(3 \cdot 2^{72}\ln 2) < 114208327604/72057431991$
   (denominator sum `137,528,045,312`) proves $S > S_*$ for
   $2 \le u < 137,528,045,312$.
2. **(d2):** A binary CRT join ($8/1, g = 29, t = 28, H = 68$; `4,891,347`
   residues, `9,351,657` joined candidates, `0` survivors) proves $z > 2^{68}$,
   and cyclic cluster-pruning mod $3^d$ ($d \le 36$) eliminates all `49`
   generic dyadic intervals (`34..82`) and all `9` eligible upper convergents
   through $2^{83}$.
3. **(d3):** Combining $C = 21$ with Clause (a2)'s admissible-entrance binary
   upper bound at $d = 64$ ($D = 2^{20}$) proves $S > 6.38722$ for
   $H \ge 7,873,878$ (overlapping the zero-gap sixfold range through
   $2^{8,388,608}$ to give zero-gap $X > 6 z$ across all
   $2 \le K \le 2^{16,777,216}$) and $S > 6.38727$ for $H \ge 14,746,735$.
