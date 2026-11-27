---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport
desc: Complete original-head and rational-bank transport retain the conductor, offset and ordinary price; the cofinal H1 head supplier remains open.
tags: []
sources: []
created: 2026-10-27T16:10:00Z
updated: 2026-10-27T23:10:57Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence/_index|evidence/]]: Exact source floors, variable-clock bank states, complete companion controls, a finite-price counterexample and rational conductor-tail enclosures.

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/_index|growing_banks/]]: All matching odd-count cuts, exact prefix transport and mixed excess words isolate the unpaid head supplier on one H1 original.

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/source_cells/_index|source_cells/]]: Full source cells give a paid mixed-head contraction across three run blocks, while finite filters leave the fixed-source admission problem open.

***

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/_index|whole-source argument]]
chooses the least positive H1 original n and seeks an ordinary u<n
with a common future. The shared tail then transfers the tending-pd
property and contradicts minimality. The common-future consumer is held;
the source construction is open. The following two transports isolate
what a growing word must pay.

## Appending a head preserves its full original guard

In y=x+1 coordinates write A_w(y)=(3^s y+C_w)/2^t. If a legal
incoming head v has length L and S odd letters, let Y_old=A_v^(-1)(y)
at y=A_w(n+1). Append b to the original and b' to that head. With
B=A_b'^(-1)A_b, the exact new original is

```text
Y_new=Y_old+(2^L/3^S)(B(y)-y).
```

When B(y) is integral, the full original guard is
3^S dividing B(y)-y. The original change is then a multiple of 2^L.
More generally two integral sources with the same length-L parity prefix
are congruent modulo 2^L. Thus once 2^L>=n, retaining n's entire such
prefix cannot first produce a positive source below n. A later successful
construction must already have chosen a different original, or rewrite
early head letters. This permits arbitrary changing heads; it only
rejects the proposed frozen-prefix induction.

For a general competing word the exact price remains

```text
Y'=[2^(L-t)(3^s Y+C_w)-C_v]/3^S,
2<=Y'<Y,                         Y=n+1.
```

Terminal integrality forces all intermediate reverse guards: an illegal
power-of-three denominator cannot be removed by an earlier reverse step.
Legal inverse steps preserve y>=2. A rational real-price saving is not
an ordinary source.

## A complete bank state with its actual smaller companion

At an original run exit x_i=3^d_i m_i-1, retain an actual companion
X_i=3^(-r_i)m_i+c_i with c_i in Z[1/3]. For the complete next window
write

```text
2^K_i m_(i+1)=3^D_i m_i+A_i,
D_i=d_i+o_i,       K_i=G_i+d_(i+1),
z_i=c_i-3^(-r_i-D_i)A_i.
```

Let q_i be the odd count of the first K_i steps of the rational shadow
z_i. [[theory/g1_tower/L3901_complete_bank_shadow_transport/_index|L3901 supplies the full actual transport]]:

```text
r_(i+1)=r_i+D_i-q_i,
c_(i+1)=T^K_i(z_i),
X_(i+1)=3^(-r_(i+1))m_(i+1)+c_(i+1).
```

The smaller source u=n-1 initializes this state at the first run exit
with r_0=1-d_0 and c_0=-1, by its literal word 0 1^(d_0-1).
Its ordinary original price stays paid. What is still needed is merger:

```text
(3^d_i-3^(-r_i))*m_i=c_i+1.
```

At a good reset put sigma_i=D_i-v3(A_i). If r_i>=0 and
3^r_i c_i is integral, the exact reduced shadow-conductor exponent after
the window is max(r_i+sigma_i-q_i,0). The
[[theory/g1_tower/L3598_short_reset_phase_mass/_index|short-good-window selector supplies positive phase mass]];
it does not lower-bound the actual companion's q_i. Phase first adds to
the denominator that those odd steps must clear.

For the formal ramp d_j=j+3 with gaps one, the companion after the
second original run is the bank m_1. At depth four its shadow clears
and gives m_2+1. The next depth-five window has K=7, q=2, sigma=5,
leaving denominator 27 and offset 4/27. Through depth 22 the full
propagated exponent reaches 80 without merger. The shallow-burst control
3,1,4,1,5,1,... also retains the complete offset. Its deep-to-deep
stretch is 010, with toll 7, so these are short good windows as well.
The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence/_index|exact finite controls]]
replay the actual smaller source throughout. No infinite realization or
all-order conductor-growth theorem is inferred from them.

## Which obstruction survives

The companion clock can also advance by a chosen h<=a+K when the
incoming state is X=2^a*3^(-r)m+c, a>=0. With
z=c-2^a*3^(-r-D)A, the full next state is

```text
a'=a+K-h,    r'=r+D-q,    c'=T^h(z),
T^h(X)=2^a'*3^(-r')m'+c'.
```

Here q is the literal shadow odd count, and L3901 proves the identity
and the same guarded denominator formula. At h=a+K the next shadow
parity is opposite to the actual one. Retiming the same companion stores
or uses binary precision; it creates no parity freedom. The complete
companion-orbit checks leave other heads and later endpoints open.

[[theory/g1_tower/L3900_odd_capped_run_source_minimum/_index|The sharp one-run minimum]]
requires a smaller original reaching a depth-d exit to use more than d
odd letters. This local cap cannot be substituted for the whole prefix
odd count and charged independently at every window. In particular it
does not exclude a growing head using the earlier history or new ternary
source digits.

Clock price alone is also insufficient for numerical descent:
T^28(108)=167=T(111), and the source slope is
129140163/134217728<1 although 111>108. Conversely, the exactly checked
pair T^10(615)=T^5(519) has words 1110111100 and 11101 and the paid
source relation u=(27n+3)/32. There are actual capped different-clock
contractions; their original congruences and prices must be retained.

For a word with k more odd steps than the original prefix, the low
ternary guard is determined by that prefix and the remaining guard is
one source class modulo 3^k. CRT prevents a fixed binary cylinder from
forcing that single class. It does not exclude an adaptive collection
of classes covering the actual source, or a statement using its entire
H1 tail. Changing finite realizers is not such a construction.

The multiwindow attempt therefore stops at an exact open input: choose
legal changing heads at later original endpoints, obtain sufficient
companion odd supply to pay the conductor, and satisfy the surviving
offset and strict original-price condition. The identities retain these
obligations; neither the positive good-window mass nor the finite ramp
failure discharges or refutes the full supplier.
