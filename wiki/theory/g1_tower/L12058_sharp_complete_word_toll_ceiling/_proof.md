---
name: theory/g1_tower/L12058_sharp_complete_word_toll_ceiling/_proof
desc: "The raw toll exponent (3/5)log2(3) is sharp for compatible deep pd words, even when each finite prefix must have a globally pd convergent realization."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12058_sharp_complete_word_toll_ceiling/_proof

***

This is a complete author argument. Put a=log2 3. Choose d_i=d_0+i
and, for each i, define

    q_i=floor(sqrt(d_(i+1))),
    G_i=floor((3d_(i+1)-q_i)/2),
    Q_i=3d_(i+1)-2G_i in {q_i,q_i+1},
    K_i=G_i+d_(i+1).

Start the gap with an even letter. At the next unused position t insert

    r=min(G_i-t-1, floor((Q_i+2t-1)/3))

odd letters and then an even letter, until the gap is full. Since d_0>=16,
the choices have r>=0. The first and last letters are even. At every odd
run start, 3r-2t<Q_i; farther along that run the score drops by five per
step. Even letters also have score below Q_i. These are exactly the
strict internal inequalities in L12057. Also 0<Q_i<=5d_i.

If an insertion is not the final truncated insertion, its next starting
position t' satisfies t'>=5t/3. Starting from t=1, this shows that the
number E_i of even letters in the whole gap is at most

    E_i<=2+log_(5/3) G_i.

The first even letter contributes 3^(G_i-E_i) to the raw toll. The
general raw upper bound follows either by induction through the letters
or by maximizing all internal letters:

    3^(G_i-E_i)<=A_i<=3^(G_i-2)+2^(G_i-1)<3^G_i.

As d_(i+1) tends to infinity, E_i/G_i tends to zero and
G_i/K_i tends to 3/5. The two bounds prove

    log2(A_i)/K_i -> (3/5)log2 3.

This is an exact limiting argument, independent of floating-point
experiments. The adjacent depths agree throughout the construction.
The anchor scores decrease since their successive differences are
5d_i-Q_i>=0; they tend to minus infinity because elapsed times grow
quadratically while depths grow linearly. Thus the formal infinite word
has well-defined suffix maxima. No gap point is pd, and within its
preceding odd run the pd depths are exactly those at least ceil(Q_i/5).
These minima tend to infinity.

[[theory/g1_tower/L12057_finite_pd_word_completion/_index|L12057]] applies to
each finite prefix and gives a positive convergent realization with the
same global pd anchors and depths in that prefix. Starting such a
realization at a late anchor gives an arbitrarily deep finite control.
For every beta<(3/5)log2 3, the displayed limit eventually has A_i>2^(beta K_i).
Hence that smaller exponent cannot hold universally over these actual
finite words. The source in the completion is paid and can be very large.

The distinction from an infinite positive orbit is explicit. If
2^N_j m_j=3^S_j M+T_j is the j-th prefix, its least positive odd source is

    M_j=3^(-S_j)(2^N_j-T_j) mod 2^(N_j+1),
    0<M_j<2^(N_j+1).

The residue classes are compatible. Their least positive representatives
are nondecreasing, since each extends the earlier residue by a
nonnegative multiple of its modulus. One ordinary positive source
realizes all prefixes if and only if the M_j are bounded, equivalently
eventually constant. The construction alone proves neither boundedness
nor unboundedness for this family. Its unique 2-adic source is not
silently identified with a positive integer.

The evidence replays 64 compatible prefixes, with total clocks N=7542
and S=7056, from the least source of the longest prefix. It separately
constructs symbolic convergent completions. Every tested least source
changes, but no inference about infinitely many changes is made.

A related test replaces d_(i+1)=d_i+1 by d_(i+1)=2d_i. The same word
construction satisfies the local pd inequalities and has diverging pd
minima. Its local clocks are comparable to preceding total clocks.
If f=(3^D,3^D,A) is reduced by its ternary content, A<3^G and
D=d_i+G-E_i imply log2 H(f)>=(d_i-E_i)log2 3. Thus even the primitive
target height need not be negligible relative to the previous clock
under these formal restrictions. This is a finite-word/formal control,
not a positive-integer infinite counterexample.
