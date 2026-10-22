# L798 statement

[cut]

Put b = 1^1 0 1^2 0 1^3 0 ... and start a binary word with
W_0 = b[0:64]. At stage m let P_m be the length already written,
L_m = ceil(P_m/2) + 1, and append C_m, the complement of the last
L_m letters already written. Append W_m, the next 2P_m unused
letters of b after those used by the earlier W blocks. In W_m one
may either make no change or flip the middle letter (the earlier
middle letter when the length is even) of the first complete 1-run
of length at least 21 wholly contained in its first P_m letters;
if no such run exists, make no change. Later C blocks copy the
actual letters, including any flip. Let AC be the set of infinite
words obtained by these choices. This construction is well-defined;
every copied tail lies wholly in the preceding W block. For
xi in AC put a_j = (-1)^(xi_j), F(X) = sum_{j>=0} a_j X^j,
r_m = floor(P_m/2), and Q_m(X) = 1 + X^(L_m). Then r_m tends to
infinity, deg Q_m <= 2r_m, ||Q_m||_infinity = 1, Q_m(1) = 2, and
[Q_m F]_j = 0 for every 2r_m+1 <= j <= 3r_m. Thus Q_m belongs to
the integer kernel Lambda_(r_m) of M_(r_m)[j,k] = a_(j-k),
j = 2r_m+1,...,3r_m and k = 0,...,2r_m, and its coordinate sum
is nonzero modulo both 5 and 23. AC is uncountable and all its
words are aperiodic. For d_(2j) = 2+xi_j, d_(2j+1) = 3-xi_j,
N_t = sum_{i<t}(d_i+1), and D_t = sum_{i<t}d_i, the collision
excess sup{N_(t+M)-D_t log_2(3): 0<=s<t, M>=1,
d[s:s+M]=d[t:t+M]} is finite. Both symbols of xi have positive
upper density, and xi has no occurrence of b[0:55] starting at
position 64 or later. Consequently its germ is outside the QP
and TW classes of the steady-drift return lead. No xi in AC is
eventually a shift of Thue-Morse, paperfolding, or their complements.


[cut]
