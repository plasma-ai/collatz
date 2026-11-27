---
name: research/g0_cycles/integer_root_arithmetic/calibration
desc: "The exact repeated-factor upper bound, its Rhin qualification, and complete one- and two-block calibration with integer tail comparisons."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T15:33:02Z
---

# research/g0_cycles/integer_root_arithmetic/calibration

The following derives known one- and two-block exclusions as a test of the
integer-root separation argument. It is not a new fixed-block frontier or
an advance to the uniform cycle exclusion. A different reconstruction of
these known cases is [[theory/g0_cycles/L1095_one_two_block_calibration/_index|L1095]].

## Exact bound and source input

Let \(w\) be a positive integer cycle word of length \(N\) and odd
count \(K\), put \(d=2^N-3^K>0\), and let an agreement of distinct
phases contain \(a\) ones. The
[integer separation lemma](roots_and_repeats.md) gives
\(3^a<x_{\max}\). The
[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_proof|numerator-window
derivation]] gives

\[
 x_{\max}<\frac{720}{\ln2}K^{133/10}(3/2)^K.
\]

It uses exactly [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
two-sided effective measure]], with its recorded published-source
qualification: Rhin's proposition is claims checked, proof unverified.
It follows that every such agreement satisfies

\[
 a\ln3<K\ln(3/2)+\ln(720/\ln2)+\frac{133}{10}\ln K.
 \tag{RF}
\]

The constants are exact. Rounded decimal coefficients with a smaller right
side are not justified replacement thresholds. RF is an upper bound; it
does not refute a complementary lower bound on repeats in nontrivial
integer cycles. Such a lower bound, strong enough to contradict RF, is open.

## Block tails and complete finite remainder

A block means a cyclic nonempty odd run followed by a nonempty even run.
Write \(m\) for the number of blocks and \(h=N-K\). For positive
integer cycles,

\[
 2^N=\prod_{o\text{ odd}}(3+1/o)\le4^K,
 \qquad N\le2K.                                  \tag{1}
\]

A longest odd run of length \(s\ge2\) gives an agreement with
\(a\ge s-1\) by comparing consecutive odd phases within that run;
the states are distinct because the positive odd branch strictly increases.
For \(s=1\), use the vacuous bound \(a\ge0\) on any distinct states.
Hence one block gives \(a\ge K-1\), and two blocks give
\(a\ge\lceil K/2\rceil-1\).

Put \(b=K-a\). To contradict RF it suffices that

\[
 2^{10K}69^{10}>72000^{10}3^{10b}K^{133},          \tag{2}
\]

since \(\ln2>69/100\). For one block, (2) holds at \((K,b)=(100,1)\).
The exact comparison \(2^{10}100^{133}>101^{133}\) and monotonicity of
\((K/(K+1))^{133}\) propagate it to every \(K\ge100\).
For two blocks, (2) holds at \((655,328)\) and \((656,329)\).
The comparison \(4^{10}655^{133}>3^{10}657^{133}\) propagates it
on each parity of \(K\). All these comparisons are checked by integer
arithmetic, with no floating-point logarithm threshold.

The remaining ranges are \(K<100\) and \(K<655\). For each, enumerate
\(\operatorname{bitlength}(3^K)\le N\le2K\) with \(h\ge m\).
The sharper numerator window and separation require

\[
 3^{a_{\min}}(2^N-3^K)<2^{N-K}(3^K-2^K),
 \quad
 a_{\min}=\begin{cases}K-1&m=1,\\
                   \lceil K/2\rceil-1&m=2.
            \end{cases}                          \tag{3}
\]

Only three one-block cells survive: \((2,1),(5,3),(8,5)\).
There are 25 two-block cells, all with \(K\le29\). In each surviving
cell enumerate all positive ordered run splits: \((K,h)\) for one block,
or \((k_1,h_1,K-k_1,h-h_1)\) for two. This covers every cyclic word
of the stated block count, possibly more than once. Compute its exact
numerator and test \(d\mid\rho\). The three one-block words have only
the hit \((N,K)=(2,1)\), start 1. The 1596 two-block words have only
the hit \((N,K)=(4,2)\), split \((1,1,1,1)\), start 1. These are
the trivial orbit and its repetition.

The [evidence contract](evidence/_index.md) retains every surviving cell,
all exact hits, the independent sparse-numerator formula, and the tail
comparisons. The analytical tail and this exhaustive remainder together
prove the calibration at author standing, subject to the stated source input.

## Controls and remaining distance

For positive \(3x-1\) cycles the repeated-factor transport is unchanged,
but the conductor is negative and the rational window uses \(|d|\).
The analogous bound follows with \(|\Lambda|\) from the two-sided
L328 input. The known cycles through 5 and 17 remain in the finite
remainder; RF alone does not distinguish the forcing sign. For \(5x+1\)
both the amplification and the logarithmic input change. A theorem about
\(\log_2 3\) cannot be used for \(\log_2 5\).

For general block count, the elementary longest-run estimate is only
\(a\ge\lceil K/m\rceil-1\). Extending that bound into another
per-\(m\) Diophantine ladder supplies no uniform mechanism. The missing
input is an integer-specific repeat lower bound or a genuinely different
arithmetic obstruction, not further fixed-block calibration.
