---
name: theory/g1_tower/L3211_complete_good_window_groups/_proof
desc: A one-run concentration bound controls clock jumps; prefix removal, a two-straddler bound and parity extraction give complete disjoint groups.
tags: []
sources: []
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T13:27:35Z
---

# theory/g1_tower/L3211_complete_good_window_groups/_proof

***

Use the [claim's notation](_index.md). All clocks below are relative to the
fixed first exit \(e_0\); the start of window \(i\) is \(N_i-d_i\), and its
end is \(N_{i+1}\). Complete reset windows of indices \(i\) and \(i+2\) are
disjoint, because \(c_{i+2}>e_{i+1}\).

## From exit clocks to every clock

L1452 with one selected depth gives

$$
d_{j+1}\le(p+o(1))N_{j+1}.
$$

The initial clock and bank are fixed. This is a fixed-dimensional use, with
no growing selection size. L1453 gives

$$
N_{j+1}-N_j=G_j+d_{j+1}<\frac52d_{j+1}.
$$

Therefore

$$
\liminf_{j\to\infty}\frac{N_j}{N_{j+1}}
\ge 1-\frac52p=\rho.
$$

Since \(3^5<2^8\), one has \(p<3/8\) and \(\rho>1/16\).
For \(N_j\le T<N_{j+1}\), the counted windows are exactly those at \(N_j\).
L3598 and nonnegativity therefore imply

$$
\liminf_{T\to\infty}\frac{S_\epsilon(T)}{T}
\ge
\left(\liminf_j\frac{S_\epsilon(N_j)}{N_j}\right)
\left(\liminf_j\frac{N_j}{N_{j+1}}\right)
\ge c\rho>\frac{13}{589}\frac1{40}\frac1{16}=\kappa.
$$

Thus for each fixed \(\epsilon>0\), \(S_\epsilon(T)\ge\kappa T\) at every
sufficiently large clock. The threshold may depend on \(\epsilon\) and the
one original integer. The cubic-depth formal word has last-depth fraction
tending to \(2/5>p\); it violates the arithmetic premise used here.

## Complete groups without a disjointness restriction

Fix an old clock \(U\), and put \(\eta=\min(\epsilon/2,\kappa/8)\). Choose a
later available normal clock \(T\) past the all-clock threshold, with
\(T\ge2U\) and \(U+d_0\le\kappa T/4\). Cofinality permits every finite
lower bound on \(T\).

The windows counted by \(S_\eta(T)\) have depth mass at least \(\kappa T\).
Windows ending at or before \(U\) contribute at most \(U+d_0\), because their
current deep runs are disjoint. At most two of the remaining complete windows
straddle \(U\). Each has depth at most its length, less than \(\eta T\).
Discarding both kinds leaves complete windows inside \([U,T]\) with

$$
\sum d_i\ge\frac{\kappa}{2}T\ge\frac{\kappa}{2}(T-U),
\qquad L_i<\eta T\le\epsilon(T-U).
$$

Goodness gives phase mass greater than \(\kappa(T-U)/64\).
Repeat with each fixed \(\epsilon_l\) before choosing its endpoint; the
threshold need not be uniform in \(l\).

## Disjoint windows of bounded length/depth ratio

For all completed windows by time \(T\),

$$
\sum L_i=\sum(d_i+K_i)\le2T+d_0.
$$

The \(K_i\) telescope and the current deep runs are disjoint. With
\(R=\lceil8/\kappa\rceil\), deleting windows with \(L_i>Rd_i\) loses depth
at most

$$
\frac{2T+d_0}{R}\le\frac{\kappa T}{4}+\frac{d_0}{R}.
$$

Now set \(\eta=\min(\epsilon/2,\kappa/16)\). Choose a later available \(T\)
past its mass threshold, with \(T\ge2U\) and
\(U+d_0+d_0/R\le\kappa T/8\).
The old prefix, the at-most-two straddlers, and the high-ratio windows
together remove at most \(\kappa T/2\) of depth. At least
\(\kappa T/2\) remains.

Split the remaining indices by their original parity. Windows in either
class are pairwise disjoint. One class has depth mass at least
\(\kappa T/4\), hence at least the more conservative
\(\kappa(T-U)/8\) stated on the card. Its phase mass is greater than
\(\kappa(T-U)/256\); every retained length is at most \(Rd_i\) and less
than \(\epsilon(T-U)\). Successive choices with \(\epsilon_l\to0\) give
the required groups.

## Growing support and the small logarithmic budget

Each \(d_i<L_i<\epsilon_l B_l\), so the retained depth lower bound implies
\(|I_l|>\kappa/(8\epsilon_l)\). Their current deep runs lie inside the
group and are disjoint; consequently \(\sum_{i\in I_l}d_i\le B_l\).
H1 makes their minimum depth tend to infinity. Therefore

$$
\frac1{B_l}\sum_{i\in I_l}\log_2(d_i+1)
\le
\sup_{d\ge\min_{i\in I_l}d_i}\frac{\log_2(d+1)}d
\longrightarrow0.
$$

This is a budget for a prospective loss of that form. It does not prove that
the full primitive coefficient norm has such a loss with a uniform constant.
Normal-cut cofinality comes from L3200; no density or proximity property of
those cuts has been used.
